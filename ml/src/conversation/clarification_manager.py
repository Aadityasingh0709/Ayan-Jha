"""Deterministic clarification selection and response processor for Shakti ML Phase 4.3.

Pure & side-effect free with respect to input ConversationState:
- Validates input/output states via `validate_conversation_state`.
- Reuses `resolve_entity_target_slot` from `followup_resolver.py` for E01 consistency.
- Enforces ADR-0019 `max_clarification_attempts` (default 2) via `SessionPolicyConfig`.
- Never calls `datetime.now()`, generates UUIDs, invokes LLMs, or touches databases.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Mapping

from ml.src.conversation.followup_resolver import TurnClassification, resolve_entity_target_slot
from ml.src.conversation.schemas import (
    ClarificationReason,
    ClarificationStatus,
    ConversationState,
    PendingClarification,
    SessionPolicyConfig,
    SessionStatus,
    SlotProvenance,
    SlotStatus,
    SlotValue,
    TurnAction,
)
from ml.src.conversation.state_validator import (
    parse_utc_timestamp,
    validate_conversation_state,
    validate_policy_config,
)

MANDATORY_SLOTS_BY_INTENT: dict[str, tuple[str, ...]] = {
    "I01": ("query_location",),
    "I02": ("query_location", "travel_dates"),
    "I03": ("query_location",),
    "I04": ("destination", "travel_dates"),
    "I05": ("destination",),
    "I07": (),
    "I09": (),
    "I10": (),
    "I11": (),
    "I12": (),
}


class ClarificationSelectionStatus(str, Enum):
    CLARIFICATION_REQUIRED = "CLARIFICATION_REQUIRED"
    ALREADY_PENDING = "ALREADY_PENDING"
    NO_CLARIFICATION_REQUIRED = "NO_CLARIFICATION_REQUIRED"


class ClarificationResponseStatus(str, Enum):
    NO_PENDING_CLARIFICATION = "NO_PENDING_CLARIFICATION"
    RESOLVED = "RESOLVED"
    RETRY_CLARIFICATION = "RETRY_CLARIFICATION"
    MAX_ATTEMPTS_REACHED = "MAX_ATTEMPTS_REACHED"
    ABANDONED_FOR_RESET = "ABANDONED_FOR_RESET"
    ABANDONED_FOR_NEW_TOPIC = "ABANDONED_FOR_NEW_TOPIC"
    DEFERRED_TO_CORRECTION = "DEFERRED_TO_CORRECTION"


@dataclass(frozen=True)
class ClarificationSelectionResult:
    status: ClarificationSelectionStatus
    updated_state: ConversationState
    pending_clarification: PendingClarification | None = None
    missing_fields: list[str] = field(default_factory=list)
    reason: str = ""


@dataclass(frozen=True)
class ClarificationResponseResult:
    status: ClarificationResponseStatus
    updated_state: ConversationState
    resolved_field: str | None = None
    unresolved_field: str | None = None
    reason: str = ""


def _clone_state(state: ConversationState) -> ConversationState:
    return ConversationState.from_dict(deepcopy(state.to_dict()))


def _slot_status_value(slot: SlotValue | None) -> str | None:
    if slot is None:
        return None
    return slot.status.value if isinstance(slot.status, Enum) else str(slot.status)


def _has_active_pending_clarification(state: ConversationState) -> bool:
    if state.pending_clarification is None:
        return False
    s_status = state.session_status.value if isinstance(state.session_status, Enum) else state.session_status
    p_status = (
        state.pending_clarification.status.value
        if isinstance(state.pending_clarification.status, Enum)
        else state.pending_clarification.status
    )
    return s_status == SessionStatus.AWAITING_CLARIFICATION.value and p_status == ClarificationStatus.PENDING.value


def _mandatory_fields_for_state(state: ConversationState) -> list[str]:
    intent_id = state.current_intent_id
    if not intent_id:
        return []
    if intent_id == "I06":
        q_loc = _slot_status_value(state.slots.get("query_location"))
        dest = _slot_status_value(state.slots.get("destination"))
        if q_loc == SlotStatus.CONFIRMED.value or dest == SlotStatus.CONFIRMED.value:
            return []
        if dest in {SlotStatus.AMBIGUOUS.value, SlotStatus.INFERRED.value} and q_loc is None:
            return ["destination"]
        return ["query_location"]
    if intent_id == "I08":
        if state.retrieval_context.requires_jurisdiction_specific_guidance:
            return ["query_location"]
        return []
    return list(MANDATORY_SLOTS_BY_INTENT.get(intent_id, ()))


def _clarification_reason_and_candidates(
    slot: SlotValue | None,
) -> tuple[ClarificationReason, list[Any]] | None:
    status = _slot_status_value(slot)
    if status == SlotStatus.CONFIRMED.value:
        return None
    if status == SlotStatus.AMBIGUOUS.value and slot is not None:
        return ClarificationReason.AMBIGUOUS_ENTITY, list(slot.candidates)
    if status == SlotStatus.INFERRED.value and slot is not None:
        cands = [deepcopy(slot.value)] if slot.value is not None else []
        return ClarificationReason.UNRESOLVED_REFERENCE, cands
    return ClarificationReason.MISSING_MANDATORY, []


def select_clarification(
    state: ConversationState,
    *,
    clarification_id: str,
    asked_at: str,
    policy: SessionPolicyConfig | None = None,
) -> ClarificationSelectionResult:
    """Deterministically select at most one focused clarification for the active intent."""
    active_policy = validate_policy_config(policy or SessionPolicyConfig())
    validate_conversation_state(state, policy=active_policy)
    if not isinstance(clarification_id, str) or not clarification_id.strip():
        raise ValueError("clarification_id must be a non-empty string")
    parse_utc_timestamp(asked_at, "asked_at")

    cloned = _clone_state(state)
    if _has_active_pending_clarification(cloned):
        return ClarificationSelectionResult(
            status=ClarificationSelectionStatus.ALREADY_PENDING,
            updated_state=cloned,
            pending_clarification=cloned.pending_clarification,
            missing_fields=list(cloned.unresolved_fields),
            reason="An active PENDING clarification already exists.",
        )

    mandatory_fields = _mandatory_fields_for_state(cloned)
    needed: list[tuple[str, ClarificationReason, list[Any]]] = []
    for field_name in mandatory_fields:
        check = _clarification_reason_and_candidates(cloned.slots.get(field_name))
        if check is not None:
            needed.append((field_name, check[0], check[1]))

    if not needed:
        return ClarificationSelectionResult(
            status=ClarificationSelectionStatus.NO_CLARIFICATION_REQUIRED,
            updated_state=cloned,
            pending_clarification=None,
            missing_fields=[],
            reason="All mandatory slots for the active intent are satisfied.",
        )

    target_field, reason, candidates = needed[0]
    pending = PendingClarification(
        clarification_id=clarification_id,
        field=target_field,
        reason=reason,
        candidates=candidates,
        status=ClarificationStatus.PENDING,
        asked_at=asked_at,
        attempts=1,
    )
    cloned.pending_clarification = pending
    cloned.session_status = SessionStatus.AWAITING_CLARIFICATION
    cloned.updated_at = asked_at

    slot_status = _slot_status_value(cloned.slots.get(target_field))
    if slot_status in {None, SlotStatus.MISSING.value, SlotStatus.AMBIGUOUS.value}:
        if target_field not in cloned.unresolved_fields:
            cloned.unresolved_fields.append(target_field)

    validated = validate_conversation_state(cloned, policy=active_policy)
    return ClarificationSelectionResult(
        status=ClarificationSelectionStatus.CLARIFICATION_REQUIRED,
        updated_state=validated,
        pending_clarification=validated.pending_clarification,
        missing_fields=[item[0] for item in needed],
        reason=f"Selected single focused clarification for {target_field!r} ({reason.value}).",
    )


def _match_pending_field_entity(
    pending_field: str,
    entity_result: Mapping[str, Any] | None,
    text: str,
) -> tuple[bool, Any]:
    """Return `(matched, normalized_value)` only when a single unambiguous RESOLVED entity matches `pending_field`."""
    if not isinstance(entity_result, Mapping):
        return False, None
    raw_entities = entity_result.get("entities")
    if not isinstance(raw_entities, list):
        return False, None

    matched_values: list[Any] = []
    for ent in raw_entities:
        if not isinstance(ent, Mapping):
            continue
        res_status = str(ent.get("resolution_status") or "").strip().upper()
        norm_val = ent.get("normalized_value")
        if res_status != "RESOLVED" or norm_val is None or str(norm_val).strip() == "":
            continue

        target_slot, err = resolve_entity_target_slot(ent, text)
        if err is not None or target_slot is None:
            continue

        is_match = target_slot == pending_field or (
            str(ent.get("entity_type") or "").strip().upper() == "E01"
            and target_slot == "query_location"
            and pending_field in {"destination", "origin"}
        )
        if is_match:
            matched_values.append(norm_val)

    if not matched_values:
        return False, None
    first = matched_values[0]
    if any(val != first for val in matched_values[1:]):
        return False, None
    return True, first


def process_clarification_response(
    state: ConversationState,
    classification: TurnClassification,
    entity_result: Mapping[str, Any] | None,
    *,
    turn_id: str,
    updated_at: str,
    text: str = "",
    policy: SessionPolicyConfig | None = None,
) -> ClarificationResponseResult:
    """Process a user turn against an active PENDING clarification with ADR-0019 2-attempt cap."""
    active_policy = validate_policy_config(policy or SessionPolicyConfig())
    validate_conversation_state(state, policy=active_policy)
    if not isinstance(turn_id, str) or not turn_id.strip():
        raise ValueError("turn_id must be a non-empty string")
    parse_utc_timestamp(updated_at, "updated_at")

    cloned = _clone_state(state)
    if not _has_active_pending_clarification(cloned):
        return ClarificationResponseResult(
            status=ClarificationResponseStatus.NO_PENDING_CLARIFICATION,
            updated_state=cloned,
            reason="No active PENDING clarification in ConversationState.",
        )

    assert cloned.pending_clarification is not None
    pending_field = cloned.pending_clarification.field

    if classification.action == TurnAction.CANCEL_OR_RESET:
        cloned.pending_clarification = None
        cloned.session_status = SessionStatus.RESET
        cloned.updated_at = updated_at
        cloned.last_turn_id = turn_id
        validated = validate_conversation_state(cloned, policy=active_policy)
        return ClarificationResponseResult(
            status=ClarificationResponseStatus.ABANDONED_FOR_RESET,
            updated_state=validated,
            unresolved_field=pending_field,
            reason="Pending clarification abandoned due to CANCEL_OR_RESET.",
        )

    if classification.action == TurnAction.NEW_TOPIC:
        cloned.pending_clarification = None
        cloned.session_status = SessionStatus.ACTIVE
        cloned.updated_at = updated_at
        cloned.last_turn_id = turn_id
        validated = validate_conversation_state(cloned, policy=active_policy)
        return ClarificationResponseResult(
            status=ClarificationResponseStatus.ABANDONED_FOR_NEW_TOPIC,
            updated_state=validated,
            unresolved_field=pending_field,
            reason="Pending clarification abandoned due to NEW_TOPIC.",
        )

    if classification.action == TurnAction.CORRECTION:
        return ClarificationResponseResult(
            status=ClarificationResponseStatus.DEFERRED_TO_CORRECTION,
            updated_state=cloned,
            unresolved_field=pending_field,
            reason="Turn classified as CORRECTION; pending clarification preserved without consuming attempts.",
        )

    matched, norm_val = _match_pending_field_entity(pending_field, entity_result, text)
    if matched:
        cloned.slots[pending_field] = SlotValue(
            value=norm_val,
            status=SlotStatus.CONFIRMED,
            provenance=SlotProvenance.CLARIFICATION_CONFIRMED,
            source_turn_id=turn_id,
            updated_at=updated_at,
            candidates=[],
        )
        if pending_field not in cloned.resolved_fields:
            cloned.resolved_fields.append(pending_field)
        if pending_field in cloned.unresolved_fields:
            cloned.unresolved_fields.remove(pending_field)
        cloned.pending_clarification = None
        cloned.session_status = SessionStatus.ACTIVE
        cloned.updated_at = updated_at
        cloned.last_turn_id = turn_id
        validated = validate_conversation_state(cloned, policy=active_policy)
        return ClarificationResponseResult(
            status=ClarificationResponseStatus.RESOLVED,
            updated_state=validated,
            resolved_field=pending_field,
            reason=f"Pending clarification field {pending_field!r} resolved with CLARIFICATION_CONFIRMED.",
        )

    # Unsuccessful user response for the pending field
    current_attempts = cloned.pending_clarification.attempts
    if current_attempts < active_policy.max_clarification_attempts:
        cloned.pending_clarification.attempts = current_attempts + 1
        cloned.pending_clarification.asked_at = updated_at
        cloned.updated_at = updated_at
        cloned.last_turn_id = turn_id
        validated = validate_conversation_state(cloned, policy=active_policy)
        return ClarificationResponseResult(
            status=ClarificationResponseStatus.RETRY_CLARIFICATION,
            updated_state=validated,
            unresolved_field=pending_field,
            reason=(
                f"Unsuccessful clarification response (attempt {current_attempts} of "
                f"{active_policy.max_clarification_attempts}); retrying {pending_field!r}."
            ),
        )

    cloned.pending_clarification = None
    cloned.session_status = SessionStatus.ACTIVE
    slot_status = _slot_status_value(cloned.slots.get(pending_field))
    if slot_status in {None, SlotStatus.MISSING.value, SlotStatus.AMBIGUOUS.value}:
        if pending_field not in cloned.unresolved_fields:
            cloned.unresolved_fields.append(pending_field)
    cloned.updated_at = updated_at
    cloned.last_turn_id = turn_id
    validated = validate_conversation_state(cloned, policy=active_policy)
    return ClarificationResponseResult(
        status=ClarificationResponseStatus.MAX_ATTEMPTS_REACHED,
        updated_state=validated,
        unresolved_field=pending_field,
        reason=(
            f"Reached max_clarification_attempts ({active_policy.max_clarification_attempts}) "
            f"for {pending_field!r}; returning bounded unresolved outcome."
        ),
    )
