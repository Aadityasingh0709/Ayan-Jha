"""Deterministic slot correction and additional-information merger for Shakti ML Phase 4.2.

Pure & side-effect free:
- Validates input and output ConversationState via `validate_conversation_state`.
- Never mutates the input ConversationState.
- Never modifies `version`, `last_active_at`, `expires_at`, `pending_clarification`,
  or calls `datetime.now()`.
- Superseded values are returned in `SlotUpdateResult.superseded_slots` only; the
  Phase 4.1 `ConversationState` schema (`1.0.0`) is preserved unchanged.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass, field
from typing import Any, Mapping

from ml.src.conversation.followup_resolver import TurnClassification, resolve_entity_target_slot
from ml.src.conversation.schemas import (
    ClarificationStatus,
    ConversationState,
    SessionPolicyConfig,
    SessionStatus,
    SlotProvenance,
    SlotStatus,
    SlotValue,
    StateTransitionSummary,
    TurnAction,
)
from ml.src.conversation.state_validator import parse_utc_timestamp, validate_conversation_state


@dataclass(frozen=True)
class SupersededSlotRecord:
    slot_name: str
    previous_slot: SlotValue


@dataclass(frozen=True)
class SlotUpdateResult:
    updated_state: ConversationState
    applied: bool
    updated_slots: list[str] = field(default_factory=list)
    superseded_slots: list[SupersededSlotRecord] = field(default_factory=list)
    unresolved_reasons: list[str] = field(default_factory=list)
    conflicting_slots: list[str] = field(default_factory=list)
    transition_summary: StateTransitionSummary = field(
        default_factory=lambda: StateTransitionSummary(previous_version=1, new_version=1)
    )


def _clone_state(state: ConversationState) -> ConversationState:
    return ConversationState.from_dict(deepcopy(state.to_dict()))


def _is_context_derived(entity: Mapping[str, Any]) -> bool:
    return (
        str(entity.get("source_rule") or "").strip() == "context_location_resolution"
        or str(entity.get("confidence_type") or "").strip().upper() == "RULE_MATCH_WITH_CONTEXT"
    )


def _pending_field_if_active(state: ConversationState) -> str | None:
    if state.pending_clarification is None:
        return None
    s_status = state.session_status.value if hasattr(state.session_status, "value") else state.session_status
    p_status = (
        state.pending_clarification.status.value
        if hasattr(state.pending_clarification.status, "value")
        else state.pending_clarification.status
    )
    if s_status == SessionStatus.AWAITING_CLARIFICATION.value and p_status == ClarificationStatus.PENDING.value:
        return state.pending_clarification.field
    return None


def _extract_candidate_updates(
    entity_result: Mapping[str, Any] | None,
    text: str,
) -> tuple[list[tuple[str, Any, bool]], list[str]]:
    """Return `(resolved_candidates, unresolved_reasons)` where each candidate is `(slot_key, norm_val, is_inferred)`."""
    if entity_result is None:
        return [], ["No entity extraction result supplied."]
    if not isinstance(entity_result, Mapping):
        return [], ["Malformed entity_result: expected mapping."]
    raw_entities = entity_result.get("entities")
    if not isinstance(raw_entities, list) or not raw_entities:
        return [], ["No entities available in entity_result."]

    candidates: list[tuple[str, Any, bool]] = []
    unresolved: list[str] = []
    seen_targets: dict[str, Any] = {}

    for ent in raw_entities:
        if not isinstance(ent, Mapping):
            unresolved.append("Malformed entity record skipped.")
            continue
        res_status = str(ent.get("resolution_status") or "").strip().upper()
        norm_val = ent.get("normalized_value")
        if res_status != "RESOLVED" or norm_val is None or str(norm_val).strip() == "":
            unresolved.append(
                f"Entity {ent.get('entity_type') or 'UNKNOWN'} has non-applicable status {res_status or 'MISSING'}."
            )
            continue

        target_slot, reason = resolve_entity_target_slot(ent, text)
        if reason or target_slot is None:
            unresolved.append(reason or "Unresolvable entity target slot.")
            continue

        if target_slot in seen_targets and seen_targets[target_slot] != norm_val:
            unresolved.append(f"Multiple conflicting candidate values for slot {target_slot!r}.")
            candidates = [c for c in candidates if c[0] != target_slot]
            continue

        seen_targets[target_slot] = norm_val
        candidates.append((target_slot, norm_val, _is_context_derived(ent)))

    # Deduplicate identical (slot, value) candidates while preserving order
    deduped: list[tuple[str, Any, bool]] = []
    seen_pairs: set[str] = set()
    for slot_key, val, inferred in candidates:
        if slot_key not in seen_pairs:
            seen_pairs.add(slot_key)
            deduped.append((slot_key, val, inferred))

    return deduped, unresolved


def _sync_field_lists_for_slot(state: ConversationState, slot_key: str, new_status: SlotStatus) -> None:
    if new_status == SlotStatus.CONFIRMED:
        if slot_key not in state.resolved_fields:
            state.resolved_fields.append(slot_key)
        if slot_key in state.unresolved_fields:
            state.unresolved_fields.remove(slot_key)
    elif new_status == SlotStatus.INFERRED:
        if slot_key in state.resolved_fields:
            state.resolved_fields.remove(slot_key)


def apply_correction(
    state: ConversationState,
    classification: TurnClassification,
    entity_result: Mapping[str, Any] | None,
    *,
    turn_id: str,
    updated_at: str,
    text: str = "",
    policy: SessionPolicyConfig | None = None,
) -> SlotUpdateResult:
    """Apply a deterministic correction to a uniquely identified target slot without altering unrelated slots."""
    validate_conversation_state(state, policy=policy)
    if not isinstance(turn_id, str) or not turn_id.strip():
        raise ValueError("turn_id must be a non-empty string")
    parse_utc_timestamp(updated_at, "updated_at")

    cloned = _clone_state(state)
    summary = StateTransitionSummary(previous_version=cloned.version, new_version=cloned.version)

    if classification.action != TurnAction.CORRECTION:
        return SlotUpdateResult(
            updated_state=cloned,
            applied=False,
            unresolved_reasons=[f"apply_correction requires TurnAction.CORRECTION, got {classification.action.value}."],
            transition_summary=summary,
        )

    candidates, unresolved = _extract_candidate_updates(entity_result, text)
    if len(candidates) != 1:
        reason = (
            "Correction requires a uniquely determined target slot."
            if len(candidates) > 1
            else (unresolved[0] if unresolved else "No uniquely determined resolved entity for correction.")
        )
        return SlotUpdateResult(
            updated_state=cloned,
            applied=False,
            unresolved_reasons=unresolved if unresolved else [reason],
            transition_summary=summary,
        )

    target_slot, norm_val, is_inferred = candidates[0]
    pending_field = _pending_field_if_active(cloned)
    if pending_field is not None and target_slot == pending_field:
        return SlotUpdateResult(
            updated_state=cloned,
            applied=False,
            unresolved_reasons=[f"Pending clarification on slot {target_slot!r} is owned by Phase 4.3."],
            transition_summary=summary,
        )

    superseded: list[SupersededSlotRecord] = []
    prior = cloned.slots.get(target_slot)
    if prior is not None and prior.value is not None:
        superseded.append(
            SupersededSlotRecord(
                slot_name=target_slot,
                previous_slot=SlotValue(
                    value=deepcopy(prior.value),
                    status=SlotStatus.SUPERSEDED,
                    provenance=SlotProvenance.SUPERSEDED_BY_CORRECTION,
                    source_turn_id=prior.source_turn_id,
                    updated_at=updated_at,
                    candidates=list(prior.candidates),
                ),
            )
        )

    new_status = SlotStatus.INFERRED if is_inferred else SlotStatus.CONFIRMED
    new_prov = SlotProvenance.DETERMINISTIC_INFERRED if is_inferred else SlotProvenance.USER_EXPLICIT
    cloned.slots[target_slot] = SlotValue(
        value=norm_val,
        status=new_status,
        provenance=new_prov,
        source_turn_id=turn_id,
        updated_at=updated_at,
        candidates=[],
    )
    _sync_field_lists_for_slot(cloned, target_slot, new_status)
    cloned.updated_at = updated_at
    cloned.last_turn_id = turn_id

    validated = validate_conversation_state(cloned, policy=policy)
    return SlotUpdateResult(
        updated_state=validated,
        applied=True,
        updated_slots=[target_slot],
        superseded_slots=superseded,
        unresolved_reasons=unresolved,
        transition_summary=StateTransitionSummary(
            previous_version=validated.version,
            new_version=validated.version,
            updated_slots=[target_slot],
            cleared_slots=[],
        ),
    )


def apply_additional_information(
    state: ConversationState,
    classification: TurnClassification,
    entity_result: Mapping[str, Any] | None,
    *,
    turn_id: str,
    updated_at: str,
    text: str = "",
    policy: SessionPolicyConfig | None = None,
) -> SlotUpdateResult:
    """Merge compatible newly supplied resolved slots without overwriting confirmed conflicting values."""
    validate_conversation_state(state, policy=policy)
    if not isinstance(turn_id, str) or not turn_id.strip():
        raise ValueError("turn_id must be a non-empty string")
    parse_utc_timestamp(updated_at, "updated_at")

    cloned = _clone_state(state)
    summary = StateTransitionSummary(previous_version=cloned.version, new_version=cloned.version)

    if classification.action not in {TurnAction.ADDITIONAL_INFORMATION, TurnAction.FOLLOW_UP}:
        return SlotUpdateResult(
            updated_state=cloned,
            applied=False,
            unresolved_reasons=[
                f"apply_additional_information requires ADDITIONAL_INFORMATION or FOLLOW_UP, got {classification.action.value}."
            ],
            transition_summary=summary,
        )

    candidates, unresolved = _extract_candidate_updates(entity_result, text)
    if not candidates:
        return SlotUpdateResult(
            updated_state=cloned,
            applied=False,
            unresolved_reasons=unresolved,
            transition_summary=summary,
        )

    pending_field = _pending_field_if_active(cloned)
    updated_slots: list[str] = []
    conflicting_slots: list[str] = []

    for slot_key, norm_val, is_inferred in candidates:
        if pending_field is not None and slot_key == pending_field:
            unresolved.append(f"Pending clarification on slot {slot_key!r} is owned by Phase 4.3.")
            continue

        existing = cloned.slots.get(slot_key)
        if existing is not None and existing.status in {SlotStatus.CONFIRMED, "CONFIRMED"}:
            if existing.value != norm_val:
                conflicting_slots.append(slot_key)
                unresolved.append(
                    f"Slot {slot_key!r} already has CONFIRMED value; use CORRECTION to overwrite."
                )
            continue

        new_status = SlotStatus.INFERRED if is_inferred else SlotStatus.CONFIRMED
        new_prov = SlotProvenance.DETERMINISTIC_INFERRED if is_inferred else SlotProvenance.USER_EXPLICIT
        cloned.slots[slot_key] = SlotValue(
            value=norm_val,
            status=new_status,
            provenance=new_prov,
            source_turn_id=turn_id,
            updated_at=updated_at,
            candidates=[],
        )
        _sync_field_lists_for_slot(cloned, slot_key, new_status)
        updated_slots.append(slot_key)

    if not updated_slots:
        return SlotUpdateResult(
            updated_state=cloned,
            applied=False,
            unresolved_reasons=unresolved,
            conflicting_slots=conflicting_slots,
            transition_summary=summary,
        )

    cloned.updated_at = updated_at
    cloned.last_turn_id = turn_id
    validated = validate_conversation_state(cloned, policy=policy)
    return SlotUpdateResult(
        updated_state=validated,
        applied=True,
        updated_slots=updated_slots,
        superseded_slots=[],
        unresolved_reasons=unresolved,
        conflicting_slots=conflicting_slots,
        transition_summary=StateTransitionSummary(
            previous_version=validated.version,
            new_version=validated.version,
            updated_slots=updated_slots,
            cleared_slots=[],
        ),
    )
