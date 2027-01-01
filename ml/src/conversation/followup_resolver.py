"""Deterministic turn-action classification for Shakti ML Phase 4.2.

Classifies an incoming user turn into exactly one TurnAction without calling
any LLM, loading Phase 1/2 models, mutating ConversationState, or generating
natural-language responses.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Mapping

from ml.src.conversation.schemas import (
    ClarificationStatus,
    ConversationState,
    SessionStatus,
    SlotStatus,
    TurnAction,
)

ENTITY_TYPE_TO_SLOT: dict[str, str] = {
    "E02": "travel_dates",
    "E03": "duration",
    "E04": "weather_condition",
    "E05": "temperature",
    "E06": "travel_mode",
    "E07": "activity",
    "E08": "group_size",
    "E09": "budget",
}

_RESET_PATTERN = re.compile(
    r"(?:^|\b)(?:reset|cancel|start\s+over|new\s+chat|cancel\s+karo|reset\s+karo|band\s+karo)(?:\b|$)"
    r"|(?:नया\s*शुरू\s*करो|शुरू\s*से|रीसेट|कैंसल)",
    re.I | re.UNICODE,
)

_CORRECTION_PATTERN = re.compile(
    r"(?:^|\b)(?:actually|i\s+meant|change\s+to|instead|badal\s+do|nahi\s+mera\s+matlab)(?:\b|$)"
    r"|(?:मेरा\s*मतलब|बदल\s*दो|नहीं[,\s]+(?:मुझे|मैं))",
    re.I | re.UNICODE,
)

_REFERENCE_PRONOUN_PATTERN = re.compile(
    r"(?:^|\b)(?:there|wahan)(?:\b|$)|वहाँ|वहां",
    re.I | re.UNICODE,
)

_FOLLOWUP_CUE_PATTERN = re.compile(
    r"(?:^|\b)(?:what\s+about|how\s+about|and\s+tomorrow|aur\s+kal|kal\s+ka\s+kya)(?:\b|$)"
    r"|(?:और\s*कल|कल\s*का\s*क्या)",
    re.I | re.UNICODE,
)

_TRAVEL_FAMILY_INTENTS = {"I04", "I05", "I06", "I07"}
_WEATHER_FAMILY_INTENTS = {"I01", "I02", "I03"}
_DOMAIN_INTENTS = _TRAVEL_FAMILY_INTENTS | _WEATHER_FAMILY_INTENTS | {"I08"}


@dataclass(frozen=True)
class TurnClassification:
    action: TurnAction
    reason: str
    confidence_rule: str


def resolve_entity_target_slot(
    entity: Mapping[str, Any],
    text: str = "",
) -> tuple[str | None, str | None]:
    """Conservatively map a Phase 2 entity record to a canonical slot key.

    Returns `(slot_key, ambiguity_or_error_reason)`.
    """
    etype = str(entity.get("entity_type") or "").strip().upper()
    if etype in ENTITY_TYPE_TO_SLOT:
        return ENTITY_TYPE_TO_SLOT[etype], None

    if etype != "E01":
        return None, f"Unsupported entity_type: {etype or 'EMPTY'}"

    role = str(entity.get("semantic_role") or "").strip().upper()
    if role == "ORIGIN":
        return "origin", None
    if role == "DESTINATION":
        return "destination", None

    # Current Phase 2 extractor defaults E01 to WEATHER_QUERY_LOCATION.
    # Only promote to origin/destination when surrounding text has a single unambiguous cue.
    surface = str(entity.get("surface_text") or entity.get("normalized_value") or "").strip()
    if text and surface:
        escaped = re.escape(surface)
        has_from = bool(re.search(rf"(?:\bfrom\b|\borigin\b|से)\s+{escaped}", text, re.I | re.UNICODE))
        has_to = bool(
            re.search(
                rf"(?:\bto\b|\bfor\b|\bvisit\b|\bvisiting\b|जाना|के\s*लिए)\s+{escaped}",
                text,
                re.I | re.UNICODE,
            )
        )
        if has_from and has_to:
            return None, f"Ambiguous E01 location cues (both origin and destination) for {surface!r}"
        if has_from:
            return "origin", None
        if has_to:
            return "destination", None

    if role in {"", "WEATHER_QUERY_LOCATION"}:
        return "query_location", None

    return None, f"Unrecognized E01 semantic_role: {role!r}"


def _usable_resolved_entities(entity_result: Mapping[str, Any] | None) -> list[Mapping[str, Any]]:
    if not isinstance(entity_result, Mapping):
        return []
    raw = entity_result.get("entities")
    if not isinstance(raw, list):
        return []
    out: list[Mapping[str, Any]] = []
    for item in raw:
        if not isinstance(item, Mapping):
            continue
        status = str(item.get("resolution_status") or "").strip().upper()
        val = item.get("normalized_value")
        if status == "RESOLVED" and val is not None and str(val).strip() != "":
            out.append(item)
    return out


def _has_active_task(state: ConversationState | None) -> bool:
    if state is None:
        return False
    if state.current_intent_id is not None or state.current_intent is not None:
        return True
    return any(
        slot.status in {SlotStatus.CONFIRMED, SlotStatus.INFERRED, "CONFIRMED", "INFERRED"}
        for slot in state.slots.values()
    )


def _has_location_anchor(state: ConversationState | None) -> bool:
    if state is None:
        return False
    for key in ("query_location", "destination", "origin"):
        slot = state.slots.get(key)
        if slot is not None and slot.status in {SlotStatus.CONFIRMED, SlotStatus.INFERRED, "CONFIRMED", "INFERRED"} and slot.value:
            return True
    return False


def _has_pending_clarification(state: ConversationState | None) -> bool:
    if state is None or state.pending_clarification is None:
        return False
    s_status = state.session_status.value if hasattr(state.session_status, "value") else state.session_status
    p_status = (
        state.pending_clarification.status.value
        if hasattr(state.pending_clarification.status, "value")
        else state.pending_clarification.status
    )
    return s_status == SessionStatus.AWAITING_CLARIFICATION.value and p_status == ClarificationStatus.PENDING.value


def _intent_family_compatible(active_id: str | None, new_id: str | None) -> bool:
    if not active_id or not new_id or active_id == new_id:
        return True
    if active_id in _TRAVEL_FAMILY_INTENTS and new_id in _TRAVEL_FAMILY_INTENTS:
        return True
    if active_id in _WEATHER_FAMILY_INTENTS and new_id in _WEATHER_FAMILY_INTENTS:
        return True
    return False


def classify_turn(
    text: str | None,
    *,
    intent_prediction: Mapping[str, Any] | None = None,
    entity_result: Mapping[str, Any] | None = None,
    state: ConversationState | None = None,
) -> TurnClassification:
    """Classify an incoming turn deterministically into one TurnAction.

    Ordered precedence:
    1. Empty/missing text -> AMBIGUOUS
    2. Explicit CANCEL_OR_RESET cues -> CANCEL_OR_RESET
    3. Explicit CORRECTION cues or I10 CLARIFICATION (with active task) -> CORRECTION
    4. Unambiguous I11 OUT_OF_SCOPE -> NEW_TOPIC
    5. Pending CLARIFICATION_RESPONSE matching exact pending field -> CLARIFICATION_RESPONSE
    6. Unanchored reference pronoun ("there"/"wahan"/"वहाँ") -> AMBIGUOUS
    7. Initial domain intent or incompatible domain shift -> NEW_TOPIC
    8. Anchored FOLLOW_UP (I09, anchored pronoun, or follow-up cue with active task) -> FOLLOW_UP
    9. Compatible ADDITIONAL_INFORMATION (without conflicting confirmed slot) -> ADDITIONAL_INFORMATION
    10. Fallback -> AMBIGUOUS
    """
    cleaned = str(text or "").strip()
    if not cleaned:
        return TurnClassification(
            action=TurnAction.AMBIGUOUS,
            reason="Empty or missing user text cannot be classified reliably.",
            confidence_rule="empty_input_ambiguous",
        )

    pred = intent_prediction if isinstance(intent_prediction, Mapping) else {}
    intent_id = str(pred.get("predicted_intent_id") or "").strip().upper() or None
    is_uncertain = bool(pred.get("is_uncertain", False))
    resolved_entities = _usable_resolved_entities(entity_result)
    active_task = _has_active_task(state)

    # 2. CANCEL_OR_RESET
    if _RESET_PATTERN.search(cleaned):
        return TurnClassification(
            action=TurnAction.CANCEL_OR_RESET,
            reason="Matched explicit reset/cancel command cue.",
            confidence_rule="explicit_cancel_or_reset_cue",
        )

    # 3. CORRECTION (takes precedence over pending clarification when explicit cue is present)
    if _CORRECTION_PATTERN.search(cleaned) or (intent_id == "I10" and not is_uncertain and active_task):
        if active_task:
            return TurnClassification(
                action=TurnAction.CORRECTION,
                reason="Matched explicit correction cue or Phase 1 I10 CLARIFICATION with active state.",
                confidence_rule="explicit_correction_cue",
            )
        return TurnClassification(
            action=TurnAction.AMBIGUOUS,
            reason="Correction cue received without an active conversation task.",
            confidence_rule="correction_without_active_task",
        )

    # 4. Unambiguous OUT_OF_SCOPE -> NEW_TOPIC (never promote I12/UNKNOWN or uncertain)
    if intent_id == "I11" and not is_uncertain:
        return TurnClassification(
            action=TurnAction.NEW_TOPIC,
            reason="Phase 1 predicted unambiguous I11 OUT_OF_SCOPE.",
            confidence_rule="out_of_scope_new_topic",
        )

    # 5. CLARIFICATION_RESPONSE (exact pending field match only)
    if _has_pending_clarification(state):
        assert state is not None and state.pending_clarification is not None
        pending_field = state.pending_clarification.field
        for ent in resolved_entities:
            target_slot, _ = resolve_entity_target_slot(ent, cleaned)
            # If pending field is destination/origin and E01 defaulted to query_location without role cue,
            # allow exact location-slot match when only that location clarification is pending.
            if target_slot == pending_field or (
                ent.get("entity_type") == "E01"
                and target_slot == "query_location"
                and pending_field in {"destination", "origin"}
            ):
                return TurnClassification(
                    action=TurnAction.CLARIFICATION_RESPONSE,
                    reason=f"Resolved entity maps to pending clarification field {pending_field!r}.",
                    confidence_rule="pending_clarification_entity_match",
                )

    # 6. Reference pronouns ("there", "wahan", "वहाँ") require an active location anchor
    if _REFERENCE_PRONOUN_PATTERN.search(cleaned) and not _has_location_anchor(state):
        return TurnClassification(
            action=TurnAction.AMBIGUOUS,
            reason="Reference pronoun used without an active location anchor in conversation state.",
            confidence_rule="unanchored_reference_pronoun",
        )

    # 7. Initial domain intent or clear incompatible domain shift -> NEW_TOPIC
    if not active_task:
        if intent_id in _DOMAIN_INTENTS and not is_uncertain:
            return TurnClassification(
                action=TurnAction.NEW_TOPIC,
                reason=f"Initial domain intent {intent_id} without prior active task.",
                confidence_rule="initial_domain_intent",
            )
        return TurnClassification(
            action=TurnAction.AMBIGUOUS,
            reason="No active task and Phase 1 prediction is uncertain, unknown, or absent.",
            confidence_rule="no_active_task_uncertain",
        )

    assert state is not None
    has_ref_or_followup_cue = bool(_REFERENCE_PRONOUN_PATTERN.search(cleaned) or _FOLLOWUP_CUE_PATTERN.search(cleaned))
    if (
        intent_id in _DOMAIN_INTENTS
        and not is_uncertain
        and not has_ref_or_followup_cue
        and not _intent_family_compatible(state.current_intent_id, intent_id)
    ):
        return TurnClassification(
            action=TurnAction.NEW_TOPIC,
            reason=f"Unambiguous domain shift from {state.current_intent_id} to {intent_id}.",
            confidence_rule="incompatible_domain_shift",
        )

    # 8. FOLLOW_UP (I09 with active task, anchored pronoun, or follow-up cue with active task)
    if _REFERENCE_PRONOUN_PATTERN.search(cleaned) and _has_location_anchor(state):
        return TurnClassification(
            action=TurnAction.FOLLOW_UP,
            reason="Anchored location reference pronoun continues active task.",
            confidence_rule="anchored_reference_followup",
        )
    if (intent_id == "I09" and not is_uncertain) or _FOLLOWUP_CUE_PATTERN.search(cleaned):
        return TurnClassification(
            action=TurnAction.FOLLOW_UP,
            reason="Follow-up intent or cue continues active conversation task.",
            confidence_rule="explicit_followup_signal",
        )

    # 9. ADDITIONAL_INFORMATION (compatible resolved entities extending active task)
    if resolved_entities:
        has_conflict = False
        has_compatible_addition = False
        for ent in resolved_entities:
            target_slot, amb_reason = resolve_entity_target_slot(ent, cleaned)
            if amb_reason or target_slot is None:
                return TurnClassification(
                    action=TurnAction.AMBIGUOUS,
                    reason=amb_reason or "Entity target slot could not be resolved unambiguously.",
                    confidence_rule="ambiguous_entity_target",
                )
            existing = state.slots.get(target_slot)
            if (
                existing is not None
                and existing.status in {SlotStatus.CONFIRMED, "CONFIRMED"}
                and existing.value != ent.get("normalized_value")
            ):
                has_conflict = True
            else:
                has_compatible_addition = True

        if has_conflict and not has_compatible_addition:
            return TurnClassification(
                action=TurnAction.AMBIGUOUS,
                reason="Incoming entity conflicts with an already-confirmed slot without a correction cue.",
                confidence_rule="conflicting_value_without_correction_cue",
            )
        if has_compatible_addition:
            return TurnClassification(
                action=TurnAction.ADDITIONAL_INFORMATION,
                reason="Compatible resolved entity extends active conversation task.",
                confidence_rule="compatible_additional_information",
            )

    # 10. Fallback -> AMBIGUOUS
    return TurnClassification(
        action=TurnAction.AMBIGUOUS,
        reason="Turn could not be deterministically classified as a safe follow-up, addition, correction, or new topic.",
        confidence_rule="fallback_ambiguous",
    )
