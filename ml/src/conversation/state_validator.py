"""Deterministic, side-effect-free state & handoff validator for Shakti ML Phase 4.1."""

from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone
from enum import Enum
from typing import Any, Mapping, TypeVar

from ml.src.conversation.schemas import (
    CANONICAL_SLOT_KEYS,
    SUPPORTED_SCHEMA_VERSION,
    ClarificationReason,
    ClarificationStatus,
    ConversationRetrievalContext,
    ConversationState,
    HandoffStatus,
    OwnerType,
    PendingClarification,
    Phase5Handoff,
    SessionPolicyConfig,
    SessionStatus,
    SlotProvenance,
    SlotStatus,
    SlotValue,
    StateTransitionSummary,
    TurnAction,
)
from ml.src.intent.constants import CANONICAL_INTENTS, LABEL_TO_ID

_URL_SAFE_ID_RE = re.compile(r"^[a-zA-Z0-9_-]{8,64}$")
_TOPIC_SLUG_RE = re.compile(r"^[a-z0-9_]{1,64}$")
_SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
_CANONICAL_SLOT_SET = set(CANONICAL_SLOT_KEYS)

_E = TypeVar("_E", bound=Enum)


class StateValidationError(ValueError):
    """Raised when a conversation state or Phase 5 handoff violates schema invariants."""


class UnsupportedSchemaVersionError(StateValidationError):
    """Raised when schema_version is malformed SemVer or unsupported."""


def _is_strict_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _require_non_empty_str(value: Any, field_name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise StateValidationError(f"{field_name} must be a non-empty string")
    return value


def _require_enum(value: Any, enum_cls: type[_E], field_name: str) -> _E:
    if isinstance(value, enum_cls):
        return value
    if not isinstance(value, str):
        raise StateValidationError(f"{field_name} must be a valid {enum_cls.__name__} string")
    try:
        return enum_cls(value)
    except ValueError as exc:
        raise StateValidationError(f"Invalid {enum_cls.__name__} value for {field_name}: {value!r}") from exc


def validate_schema_version(schema_version: Any) -> str:
    if not isinstance(schema_version, str) or not _SEMVER_RE.fullmatch(schema_version):
        raise UnsupportedSchemaVersionError(f"Malformed schema_version SemVer: {schema_version!r}")
    if schema_version != SUPPORTED_SCHEMA_VERSION:
        raise UnsupportedSchemaVersionError(
            f"Unsupported schema_version {schema_version!r}; supported version is {SUPPORTED_SCHEMA_VERSION!r}"
        )
    return schema_version


def parse_utc_timestamp(value: Any, field_name: str) -> datetime:
    """Parse ISO-8601 timestamp, requiring explicit timezone awareness, and normalize to UTC."""
    if not isinstance(value, str) or not value.strip():
        raise StateValidationError(f"{field_name} must be a non-empty ISO-8601 UTC timestamp string")
    raw = value.strip()
    if raw.endswith("Z"):
        raw = raw[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(raw)
    except ValueError as exc:
        raise StateValidationError(f"Invalid ISO-8601 timestamp for {field_name}: {value!r}") from exc
    if dt.tzinfo is None or dt.utcoffset() is None:
        raise StateValidationError(f"{field_name} must include an explicit UTC/timezone offset (naive timestamps rejected)")
    return dt.astimezone(timezone.utc)


def validate_policy_config(policy: SessionPolicyConfig) -> SessionPolicyConfig:
    if not isinstance(policy, SessionPolicyConfig):
        raise StateValidationError("policy must be a SessionPolicyConfig instance")
    if not _is_strict_int(policy.sliding_ttl_seconds) or policy.sliding_ttl_seconds <= 0:
        raise StateValidationError("sliding_ttl_seconds must be a positive integer")
    if not _is_strict_int(policy.max_session_lifetime_seconds) or policy.max_session_lifetime_seconds <= 0:
        raise StateValidationError("max_session_lifetime_seconds must be a positive integer")
    if policy.max_session_lifetime_seconds < policy.sliding_ttl_seconds:
        raise StateValidationError("max_session_lifetime_seconds must be >= sliding_ttl_seconds")
    if not _is_strict_int(policy.max_clarification_attempts) or policy.max_clarification_attempts < 1:
        raise StateValidationError("max_clarification_attempts must be an integer >= 1")
    return policy


def compute_expected_expires_at(
    created_at: datetime,
    last_active_at: datetime,
    policy: SessionPolicyConfig,
) -> datetime:
    """ADR-0019 expiry formula: min(last_active_at + sliding_ttl_seconds, created_at + max_session_lifetime_seconds)."""
    sliding_deadline = last_active_at + timedelta(seconds=policy.sliding_ttl_seconds)
    absolute_deadline = created_at + timedelta(seconds=policy.max_session_lifetime_seconds)
    return min(sliding_deadline, absolute_deadline)


def _validate_intent_pair(intent_id: Any, intent_label: Any, *, id_field: str, label_field: str) -> None:
    if intent_id is not None:
        if not isinstance(intent_id, str) or intent_id not in CANONICAL_INTENTS:
            raise StateValidationError(f"Invalid {id_field}: {intent_id!r}")
    if intent_label is not None:
        if not isinstance(intent_label, str) or intent_label not in LABEL_TO_ID:
            raise StateValidationError(f"Invalid {label_field}: {intent_label!r}")
    if intent_id is not None and intent_label is not None:
        if CANONICAL_INTENTS[intent_id] != intent_label:
            raise StateValidationError(
                f"Mismatched {id_field} ({intent_id!r}) and {label_field} ({intent_label!r})"
            )


def _validate_slot_value(slot_key: str, slot: SlotValue) -> SlotStatus:
    if not isinstance(slot, SlotValue):
        raise StateValidationError(f"Slot {slot_key!r} must be a SlotValue")
    status = _require_enum(slot.status, SlotStatus, f"slots.{slot_key}.status")
    provenance = (
        None
        if slot.provenance is None
        else _require_enum(slot.provenance, SlotProvenance, f"slots.{slot_key}.provenance")
    )
    if not isinstance(slot.candidates, list):
        raise StateValidationError(f"slots.{slot_key}.candidates must be a list")
    if slot.source_turn_id is not None:
        _require_non_empty_str(slot.source_turn_id, f"slots.{slot_key}.source_turn_id")
    if slot.updated_at is not None:
        parse_utc_timestamp(slot.updated_at, f"slots.{slot_key}.updated_at")

    if status == SlotStatus.MISSING:
        if slot.value is not None or provenance is not None or slot.source_turn_id is not None:
            raise StateValidationError(
                f"MISSING slot {slot_key!r} must have value=None, provenance=None, and source_turn_id=None"
            )
    elif status == SlotStatus.AMBIGUOUS:
        if len(slot.candidates) < 1:
            raise StateValidationError(f"AMBIGUOUS slot {slot_key!r} must provide at least one candidate")
        if provenance == SlotProvenance.USER_EXPLICIT:
            raise StateValidationError(f"AMBIGUOUS slot {slot_key!r} cannot have USER_EXPLICIT provenance")
    elif status == SlotStatus.SUPERSEDED:
        if provenance != SlotProvenance.SUPERSEDED_BY_CORRECTION:
            raise StateValidationError(
                f"SUPERSEDED slot {slot_key!r} must use SUPERSEDED_BY_CORRECTION provenance"
            )
    elif status == SlotStatus.CONFIRMED:
        if slot.value is None:
            raise StateValidationError(f"CONFIRMED slot {slot_key!r} cannot have value=None")
        if provenance not in {
            SlotProvenance.USER_EXPLICIT,
            SlotProvenance.CLARIFICATION_CONFIRMED,
            SlotProvenance.STATE_INHERITED,
        }:
            raise StateValidationError(
                f"CONFIRMED slot {slot_key!r} cannot use provenance {provenance!r}"
            )
    elif status == SlotStatus.INFERRED:
        if slot.value is None:
            raise StateValidationError(f"INFERRED slot {slot_key!r} cannot have value=None")
        if provenance == SlotProvenance.USER_EXPLICIT:
            raise StateValidationError(f"INFERRED slot {slot_key!r} cannot claim USER_EXPLICIT provenance")

    if provenance == SlotProvenance.DETERMINISTIC_INFERRED and status == SlotStatus.CONFIRMED:
        raise StateValidationError(
            f"Slot {slot_key!r} with DETERMINISTIC_INFERRED provenance cannot have CONFIRMED status"
        )
    if provenance == SlotProvenance.CLARIFICATION_CONFIRMED and status != SlotStatus.CONFIRMED:
        raise StateValidationError(
            f"Slot {slot_key!r} with CLARIFICATION_CONFIRMED provenance must have CONFIRMED status"
        )
    if provenance == SlotProvenance.SUPERSEDED_BY_CORRECTION and status != SlotStatus.SUPERSEDED:
        raise StateValidationError(
            f"Slot {slot_key!r} with SUPERSEDED_BY_CORRECTION provenance must have SUPERSEDED status"
        )
    return status


def _validate_pending_clarification(
    pending: PendingClarification,
    *,
    policy: SessionPolicyConfig,
    slots: dict[str, SlotValue],
) -> None:
    if not isinstance(pending, PendingClarification):
        raise StateValidationError("pending_clarification must be a PendingClarification instance")
    _require_non_empty_str(pending.clarification_id, "pending_clarification.clarification_id")
    if not isinstance(pending.field, str) or pending.field not in _CANONICAL_SLOT_SET:
        raise StateValidationError(f"pending_clarification.field must be a canonical slot key: {pending.field!r}")
    reason = _require_enum(pending.reason, ClarificationReason, "pending_clarification.reason")
    status = _require_enum(pending.status, ClarificationStatus, "pending_clarification.status")
    if not isinstance(pending.candidates, list):
        raise StateValidationError("pending_clarification.candidates must be a list")
    if reason == ClarificationReason.AMBIGUOUS_ENTITY and len(pending.candidates) < 1:
        raise StateValidationError("AMBIGUOUS_ENTITY clarification must provide non-empty candidates")
    parse_utc_timestamp(pending.asked_at, "pending_clarification.asked_at")
    if not _is_strict_int(pending.attempts) or pending.attempts < 1 or pending.attempts > policy.max_clarification_attempts:
        raise StateValidationError(
            f"pending_clarification.attempts must be an integer in [1, {policy.max_clarification_attempts}], got {pending.attempts!r}"
        )
    if status == ClarificationStatus.PENDING and pending.field in slots:
        slot_status = _require_enum(slots[pending.field].status, SlotStatus, f"slots.{pending.field}.status")
        if slot_status == SlotStatus.CONFIRMED:
            raise StateValidationError(
                f"Cannot have PENDING clarification for already-CONFIRMED slot {pending.field!r}"
            )


def _validate_retrieval_context(ctx: ConversationRetrievalContext) -> None:
    if not isinstance(ctx, ConversationRetrievalContext):
        raise StateValidationError("retrieval_context must be a ConversationRetrievalContext")
    if ctx.country_code is not None and (not isinstance(ctx.country_code, str) or not ctx.country_code.strip()):
        raise StateValidationError("retrieval_context.country_code must be a non-empty string or None")
    if ctx.region is not None and (not isinstance(ctx.region, str) or not ctx.region.strip()):
        raise StateValidationError("retrieval_context.region must be a non-empty string or None")
    if not isinstance(ctx.requires_jurisdiction_specific_guidance, bool):
        raise StateValidationError("retrieval_context.requires_jurisdiction_specific_guidance must be a bool")


def validate_conversation_state(
    state_or_mapping: ConversationState | Mapping[str, Any],
    *,
    policy: SessionPolicyConfig | None = None,
) -> ConversationState:
    """Validate a ConversationState or raw serialized mapping deterministically without side effects."""
    active_policy = validate_policy_config(policy or SessionPolicyConfig())

    if isinstance(state_or_mapping, ConversationState):
        state = state_or_mapping
    elif isinstance(state_or_mapping, Mapping):
        if "schema_version" in state_or_mapping:
            validate_schema_version(state_or_mapping["schema_version"])
        try:
            state = ConversationState.from_dict(state_or_mapping)
        except (ValueError, TypeError) as exc:
            raise StateValidationError(str(exc)) from exc
    else:
        raise StateValidationError("Input must be a ConversationState or mapping")

    validate_schema_version(state.schema_version)

    for id_field, val in (("conversation_id", state.conversation_id), ("session_id", state.session_id)):
        if not isinstance(val, str) or not _URL_SAFE_ID_RE.fullmatch(val):
            raise StateValidationError(f"{id_field} must match URL-safe pattern ^[a-zA-Z0-9_-]{{8,64}}$: {val!r}")

    _require_enum(state.owner_type, OwnerType, "owner_type")
    _require_non_empty_str(state.owner_id, "owner_id")
    session_status = _require_enum(state.session_status, SessionStatus, "session_status")

    if not _is_strict_int(state.version) or state.version < 1:
        raise StateValidationError(f"version must be an integer >= 1 (bool rejected), got {state.version!r}")

    _validate_intent_pair(
        state.current_intent_id,
        state.current_intent,
        id_field="current_intent_id",
        label_field="current_intent",
    )
    if state.previous_intent is not None:
        if not isinstance(state.previous_intent, str) or state.previous_intent not in LABEL_TO_ID:
            raise StateValidationError(f"Invalid previous_intent: {state.previous_intent!r}")
    if state.current_topic is not None:
        if not isinstance(state.current_topic, str) or not _TOPIC_SLUG_RE.fullmatch(state.current_topic):
            raise StateValidationError(f"current_topic must match ^[a-z0-9_]{{1,64}}$: {state.current_topic!r}")

    if state.last_idempotency_key is not None:
        if not isinstance(state.last_idempotency_key, str) or not state.last_idempotency_key.strip() or len(state.last_idempotency_key) > 128:
            raise StateValidationError("last_idempotency_key must be a non-empty string <= 128 chars or None")
    if state.last_turn_id is not None:
        _require_non_empty_str(state.last_turn_id, "last_turn_id")

    if not isinstance(state.slots, dict):
        raise StateValidationError("slots must be a dict")
    slot_statuses: dict[str, SlotStatus] = {}
    for key, slot in state.slots.items():
        if key not in _CANONICAL_SLOT_SET:
            raise StateValidationError(f"Unknown slot key {key!r}; must be in {sorted(_CANONICAL_SLOT_SET)}")
        slot_statuses[key] = _validate_slot_value(key, slot)

    if not isinstance(state.resolved_fields, list) or not isinstance(state.unresolved_fields, list):
        raise StateValidationError("resolved_fields and unresolved_fields must be lists")
    if len(set(state.resolved_fields)) != len(state.resolved_fields):
        raise StateValidationError("resolved_fields must not contain duplicates")
    if len(set(state.unresolved_fields)) != len(state.unresolved_fields):
        raise StateValidationError("unresolved_fields must not contain duplicates")

    overlap = set(state.resolved_fields) & set(state.unresolved_fields)
    if overlap:
        raise StateValidationError(f"resolved_fields and unresolved_fields overlap on: {sorted(overlap)}")

    for k in state.resolved_fields:
        if not isinstance(k, str) or k not in _CANONICAL_SLOT_SET:
            raise StateValidationError(f"Invalid slot key in resolved_fields: {k!r}")
        if slot_statuses.get(k) != SlotStatus.CONFIRMED:
            raise StateValidationError(f"resolved_fields entry {k!r} must have SlotStatus.CONFIRMED in slots")
    for k in state.unresolved_fields:
        if not isinstance(k, str) or k not in _CANONICAL_SLOT_SET:
            raise StateValidationError(f"Invalid slot key in unresolved_fields: {k!r}")
        if k in slot_statuses and slot_statuses[k] not in {SlotStatus.MISSING, SlotStatus.AMBIGUOUS}:
            raise StateValidationError(f"unresolved_fields entry {k!r} cannot have status {slot_statuses[k].value!r}")

    if session_status == SessionStatus.AWAITING_CLARIFICATION:
        if state.pending_clarification is None:
            raise StateValidationError("AWAITING_CLARIFICATION requires a non-null pending_clarification")
        _validate_pending_clarification(state.pending_clarification, policy=active_policy, slots=state.slots)
        p_status = _require_enum(
            state.pending_clarification.status, ClarificationStatus, "pending_clarification.status"
        )
        if p_status != ClarificationStatus.PENDING:
            raise StateValidationError("AWAITING_CLARIFICATION requires pending_clarification.status == PENDING")
    else:
        if state.pending_clarification is not None:
            raise StateValidationError(
                f"Session status {session_status.value!r} must not carry an active pending_clarification"
            )

    _validate_retrieval_context(state.retrieval_context)

    created_dt = parse_utc_timestamp(state.created_at, "created_at")
    updated_dt = parse_utc_timestamp(state.updated_at, "updated_at")
    last_active_dt = parse_utc_timestamp(state.last_active_at, "last_active_at")
    expires_dt = parse_utc_timestamp(state.expires_at, "expires_at")

    if updated_dt < created_dt:
        raise StateValidationError("updated_at must be >= created_at")
    if last_active_dt < created_dt:
        raise StateValidationError("last_active_at must be >= created_at")
    if expires_dt <= last_active_dt:
        raise StateValidationError("expires_at must be > last_active_at")

    expected_expires = compute_expected_expires_at(created_dt, last_active_dt, active_policy)
    if expires_dt != expected_expires:
        raise StateValidationError(
            f"expires_at ({expires_dt.isoformat()}) does not match ADR-0019 formula ({expected_expires.isoformat()})"
        )

    return state


def validate_phase5_handoff(
    handoff_or_mapping: Phase5Handoff | Mapping[str, Any],
    *,
    policy: SessionPolicyConfig | None = None,
) -> Phase5Handoff:
    """Validate Phase5Handoff contract deterministically without side effects."""
    active_policy = validate_policy_config(policy or SessionPolicyConfig())

    if isinstance(handoff_or_mapping, Phase5Handoff):
        handoff = handoff_or_mapping
    elif isinstance(handoff_or_mapping, Mapping):
        if "schema_version" in handoff_or_mapping:
            validate_schema_version(handoff_or_mapping["schema_version"])
        try:
            handoff = Phase5Handoff.from_dict(handoff_or_mapping)
        except (ValueError, TypeError) as exc:
            raise StateValidationError(str(exc)) from exc
    else:
        raise StateValidationError("Input must be a Phase5Handoff or mapping")

    validate_schema_version(handoff.schema_version)
    if not isinstance(handoff.conversation_id, str) or not _URL_SAFE_ID_RE.fullmatch(handoff.conversation_id):
        raise StateValidationError(f"Invalid conversation_id in Phase5Handoff: {handoff.conversation_id!r}")
    _require_non_empty_str(handoff.turn_id, "Phase5Handoff.turn_id")
    _require_enum(handoff.message_classification, TurnAction, "Phase5Handoff.message_classification")
    h_status = _require_enum(handoff.handoff_status, HandoffStatus, "Phase5Handoff.handoff_status")

    _validate_intent_pair(
        handoff.current_intent_id,
        handoff.current_intent_label,
        id_field="current_intent_id",
        label_field="current_intent_label",
    )

    if not isinstance(handoff.resolved_entities, dict):
        raise StateValidationError("Phase5Handoff.resolved_entities must be a dict")
    for k in handoff.resolved_entities:
        if k not in _CANONICAL_SLOT_SET:
            raise StateValidationError(f"Unknown slot key in resolved_entities: {k!r}")

    if not isinstance(handoff.missing_fields, list):
        raise StateValidationError("Phase5Handoff.missing_fields must be a list")
    for k in handoff.missing_fields:
        if not isinstance(k, str) or k not in _CANONICAL_SLOT_SET:
            raise StateValidationError(f"Unknown slot key in missing_fields: {k!r}")

    if h_status == HandoffStatus.AWAITING_CLARIFICATION:
        if handoff.pending_clarification is None:
            raise StateValidationError("AWAITING_CLARIFICATION handoff requires pending_clarification")
        _validate_pending_clarification(handoff.pending_clarification, policy=active_policy, slots={})
        p_status = _require_enum(
            handoff.pending_clarification.status, ClarificationStatus, "pending_clarification.status"
        )
        if p_status != ClarificationStatus.PENDING:
            raise StateValidationError("AWAITING_CLARIFICATION handoff requires PENDING clarification status")
    elif handoff.pending_clarification is not None:
        raise StateValidationError(
            f"Handoff status {h_status.value!r} must not carry an active pending_clarification"
        )

    _validate_retrieval_context(handoff.retrieval_context)

    summary = handoff.state_transition_summary
    if not isinstance(summary, StateTransitionSummary):
        raise StateValidationError("state_transition_summary must be a StateTransitionSummary")
    if not _is_strict_int(summary.previous_version) or summary.previous_version < 0:
        raise StateValidationError("state_transition_summary.previous_version must be an int >= 0")
    if not _is_strict_int(summary.new_version) or summary.new_version < 1:
        raise StateValidationError("state_transition_summary.new_version must be an int >= 1")
    if summary.new_version < summary.previous_version:
        raise StateValidationError("state_transition_summary.new_version must be >= previous_version")

    return handoff
