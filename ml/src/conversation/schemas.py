"""Typed conversation-state, policy, and Phase 5 handoff contracts for Shakti ML Phase 4.1.

Strict deserialization policy:
- Unknown keys in serialized mappings are rejected explicitly via `ValueError`
  (caught and wrapped as `StateValidationError` by `state_validator.py`), never
  silently discarded.
- No database, backend, or runtime session-management logic belongs in this module.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Mapping

SUPPORTED_SCHEMA_VERSION = "1.0.0"

CANONICAL_SLOT_KEYS: tuple[str, ...] = (
    "query_location",
    "origin",
    "destination",
    "travel_dates",
    "duration",
    "weather_condition",
    "temperature",
    "travel_mode",
    "activity",
    "group_size",
    "budget",
)


class TurnAction(str, Enum):
    NEW_TOPIC = "NEW_TOPIC"
    FOLLOW_UP = "FOLLOW_UP"
    CORRECTION = "CORRECTION"
    CLARIFICATION_RESPONSE = "CLARIFICATION_RESPONSE"
    ADDITIONAL_INFORMATION = "ADDITIONAL_INFORMATION"
    CANCEL_OR_RESET = "CANCEL_OR_RESET"
    AMBIGUOUS = "AMBIGUOUS"


class SessionStatus(str, Enum):
    ACTIVE = "ACTIVE"
    AWAITING_CLARIFICATION = "AWAITING_CLARIFICATION"
    EXPIRED = "EXPIRED"
    RESET = "RESET"
    CLOSED = "CLOSED"


class OwnerType(str, Enum):
    AUTHENTICATED_USER = "AUTHENTICATED_USER"
    ANONYMOUS_SESSION = "ANONYMOUS_SESSION"


class SlotStatus(str, Enum):
    CONFIRMED = "CONFIRMED"
    INFERRED = "INFERRED"
    AMBIGUOUS = "AMBIGUOUS"
    MISSING = "MISSING"
    SUPERSEDED = "SUPERSEDED"


class SlotProvenance(str, Enum):
    USER_EXPLICIT = "USER_EXPLICIT"
    CLARIFICATION_CONFIRMED = "CLARIFICATION_CONFIRMED"
    STATE_INHERITED = "STATE_INHERITED"
    DETERMINISTIC_INFERRED = "DETERMINISTIC_INFERRED"
    SUPERSEDED_BY_CORRECTION = "SUPERSEDED_BY_CORRECTION"


class ClarificationReason(str, Enum):
    MISSING_MANDATORY = "MISSING_MANDATORY"
    AMBIGUOUS_ENTITY = "AMBIGUOUS_ENTITY"
    UNRESOLVED_REFERENCE = "UNRESOLVED_REFERENCE"


class ClarificationStatus(str, Enum):
    PENDING = "PENDING"
    ANSWERED = "ANSWERED"
    CANCELLED = "CANCELLED"
    TIMED_OUT = "TIMED_OUT"


class HandoffStatus(str, Enum):
    READY_FOR_PROCESSING = "READY_FOR_PROCESSING"
    AWAITING_CLARIFICATION = "AWAITING_CLARIFICATION"
    NEW_TOPIC_OUT_OF_SCOPE = "NEW_TOPIC_OUT_OF_SCOPE"
    CANCELLED_OR_RESET = "CANCELLED_OR_RESET"
    AMBIGUOUS_REQUEST = "AMBIGUOUS_REQUEST"


def _reject_unknown_keys(data: Mapping[str, Any], allowed: set[str], context: str) -> None:
    unknown = sorted(set(data.keys()) - allowed)
    if unknown:
        raise ValueError(f"Unknown key(s) in {context}: {', '.join(unknown)}")


def _ensure_json_primitive(value: Any, path: str) -> Any:
    if value is None or isinstance(value, (str, bool, int, float)):
        return value
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, list):
        return [_ensure_json_primitive(v, f"{path}[]") for v in value]
    if isinstance(value, dict):
        return {str(k): _ensure_json_primitive(v, f"{path}.{k}") for k, v in value.items()}
    raise TypeError(f"Non-JSON-serializable type {type(value).__name__} at {path}")


@dataclass(frozen=True)
class SessionPolicyConfig:
    """Configurable ADR-0019 session TTL and clarification retry defaults."""

    sliding_ttl_seconds: int = 1800
    max_session_lifetime_seconds: int = 86400
    max_clarification_attempts: int = 2

    def to_dict(self) -> dict[str, Any]:
        return {
            "sliding_ttl_seconds": self.sliding_ttl_seconds,
            "max_session_lifetime_seconds": self.max_session_lifetime_seconds,
            "max_clarification_attempts": self.max_clarification_attempts,
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> SessionPolicyConfig:
        if not isinstance(data, Mapping):
            raise TypeError("SessionPolicyConfig must be a mapping")
        allowed = {"sliding_ttl_seconds", "max_session_lifetime_seconds", "max_clarification_attempts"}
        _reject_unknown_keys(data, allowed, "SessionPolicyConfig")
        return cls(
            sliding_ttl_seconds=data.get("sliding_ttl_seconds", 1800),
            max_session_lifetime_seconds=data.get("max_session_lifetime_seconds", 86400),
            max_clarification_attempts=data.get("max_clarification_attempts", 2),
        )


@dataclass
class ConversationRetrievalContext:
    """Decoupled retrieval-context subset carried in ConversationState & Phase5Handoff."""

    country_code: str | None = None
    region: str | None = None
    requires_jurisdiction_specific_guidance: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "country_code": self.country_code,
            "region": self.region,
            "requires_jurisdiction_specific_guidance": self.requires_jurisdiction_specific_guidance,
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> ConversationRetrievalContext:
        if not isinstance(data, Mapping):
            raise TypeError("ConversationRetrievalContext must be a mapping")
        allowed = {"country_code", "region", "requires_jurisdiction_specific_guidance"}
        _reject_unknown_keys(data, allowed, "ConversationRetrievalContext")
        return cls(
            country_code=data.get("country_code"),
            region=data.get("region"),
            requires_jurisdiction_specific_guidance=data.get("requires_jurisdiction_specific_guidance", False),
        )


@dataclass
class SlotValue:
    value: Any = None
    status: SlotStatus | str = SlotStatus.MISSING
    provenance: SlotProvenance | str | None = None
    source_turn_id: str | None = None
    updated_at: str | None = None
    candidates: list[Any] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        status_val = self.status.value if isinstance(self.status, Enum) else self.status
        prov_val = self.provenance.value if isinstance(self.provenance, Enum) else self.provenance
        return {
            "value": _ensure_json_primitive(self.value, "SlotValue.value"),
            "status": status_val,
            "provenance": prov_val,
            "source_turn_id": self.source_turn_id,
            "updated_at": self.updated_at,
            "candidates": _ensure_json_primitive(list(self.candidates), "SlotValue.candidates"),
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> SlotValue:
        if not isinstance(data, Mapping):
            raise TypeError("SlotValue must be a mapping")
        allowed = {"value", "status", "provenance", "source_turn_id", "updated_at", "candidates"}
        _reject_unknown_keys(data, allowed, "SlotValue")
        missing = [k for k in ("value", "status") if k not in data]
        if missing:
            raise ValueError(f"Missing required SlotValue field(s): {', '.join(missing)}")
        candidates = data.get("candidates", [])
        if not isinstance(candidates, list):
            raise TypeError("SlotValue.candidates must be a list")
        return cls(
            value=data["value"],
            status=data["status"],
            provenance=data.get("provenance"),
            source_turn_id=data.get("source_turn_id"),
            updated_at=data.get("updated_at"),
            candidates=list(candidates),
        )


@dataclass
class PendingClarification:
    clarification_id: str
    field: str
    reason: ClarificationReason | str
    candidates: list[Any] = field(default_factory=list)
    status: ClarificationStatus | str = ClarificationStatus.PENDING
    asked_at: str = ""
    attempts: int = 1

    def to_dict(self) -> dict[str, Any]:
        reason_val = self.reason.value if isinstance(self.reason, Enum) else self.reason
        status_val = self.status.value if isinstance(self.status, Enum) else self.status
        return {
            "clarification_id": self.clarification_id,
            "field": self.field,
            "reason": reason_val,
            "candidates": _ensure_json_primitive(list(self.candidates), "PendingClarification.candidates"),
            "status": status_val,
            "asked_at": self.asked_at,
            "attempts": self.attempts,
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> PendingClarification:
        if not isinstance(data, Mapping):
            raise TypeError("PendingClarification must be a mapping")
        allowed = {"clarification_id", "field", "reason", "candidates", "status", "asked_at", "attempts"}
        _reject_unknown_keys(data, allowed, "PendingClarification")
        required = ("clarification_id", "field", "reason", "status", "asked_at", "attempts")
        missing = [k for k in required if k not in data]
        if missing:
            raise ValueError(f"Missing required PendingClarification field(s): {', '.join(missing)}")
        candidates = data.get("candidates", [])
        if not isinstance(candidates, list):
            raise TypeError("PendingClarification.candidates must be a list")
        return cls(
            clarification_id=data["clarification_id"],
            field=data["field"],
            reason=data["reason"],
            candidates=list(candidates),
            status=data["status"],
            asked_at=data["asked_at"],
            attempts=data["attempts"],
        )


@dataclass
class ConversationState:
    conversation_id: str
    session_id: str
    owner_type: OwnerType | str
    owner_id: str
    session_status: SessionStatus | str
    version: int
    current_intent: str | None = None
    current_intent_id: str | None = None
    previous_intent: str | None = None
    current_topic: str | None = None
    slots: dict[str, SlotValue] = field(default_factory=dict)
    resolved_fields: list[str] = field(default_factory=list)
    unresolved_fields: list[str] = field(default_factory=list)
    pending_clarification: PendingClarification | None = None
    retrieval_context: ConversationRetrievalContext = field(default_factory=ConversationRetrievalContext)
    last_idempotency_key: str | None = None
    last_turn_id: str | None = None
    created_at: str = ""
    updated_at: str = ""
    last_active_at: str = ""
    expires_at: str = ""
    schema_version: str = SUPPORTED_SCHEMA_VERSION

    def to_dict(self) -> dict[str, Any]:
        owner_val = self.owner_type.value if isinstance(self.owner_type, Enum) else self.owner_type
        status_val = self.session_status.value if isinstance(self.session_status, Enum) else self.session_status
        return {
            "conversation_id": self.conversation_id,
            "session_id": self.session_id,
            "owner_type": owner_val,
            "owner_id": self.owner_id,
            "session_status": status_val,
            "version": self.version,
            "current_intent": self.current_intent,
            "current_intent_id": self.current_intent_id,
            "previous_intent": self.previous_intent,
            "current_topic": self.current_topic,
            "slots": {k: v.to_dict() for k, v in self.slots.items()},
            "resolved_fields": list(self.resolved_fields),
            "unresolved_fields": list(self.unresolved_fields),
            "pending_clarification": (
                self.pending_clarification.to_dict() if self.pending_clarification is not None else None
            ),
            "retrieval_context": self.retrieval_context.to_dict(),
            "last_idempotency_key": self.last_idempotency_key,
            "last_turn_id": self.last_turn_id,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "last_active_at": self.last_active_at,
            "expires_at": self.expires_at,
            "schema_version": self.schema_version,
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> ConversationState:
        if not isinstance(data, Mapping):
            raise TypeError("ConversationState must be a mapping")
        allowed = {
            "conversation_id",
            "session_id",
            "owner_type",
            "owner_id",
            "session_status",
            "version",
            "current_intent",
            "current_intent_id",
            "previous_intent",
            "current_topic",
            "slots",
            "resolved_fields",
            "unresolved_fields",
            "pending_clarification",
            "retrieval_context",
            "last_idempotency_key",
            "last_turn_id",
            "created_at",
            "updated_at",
            "last_active_at",
            "expires_at",
            "schema_version",
        }
        _reject_unknown_keys(data, allowed, "ConversationState")
        required = (
            "conversation_id",
            "session_id",
            "owner_type",
            "owner_id",
            "session_status",
            "version",
            "slots",
            "resolved_fields",
            "unresolved_fields",
            "retrieval_context",
            "created_at",
            "updated_at",
            "last_active_at",
            "expires_at",
            "schema_version",
        )
        missing = [k for k in required if k not in data]
        if missing:
            raise ValueError(f"Missing required ConversationState field(s): {', '.join(missing)}")

        raw_slots = data["slots"]
        if not isinstance(raw_slots, Mapping):
            raise TypeError("ConversationState.slots must be a mapping")
        slots = {
            k: (v if isinstance(v, SlotValue) else SlotValue.from_dict(v))
            for k, v in raw_slots.items()
        }

        raw_pending = data.get("pending_clarification")
        pending = (
            None
            if raw_pending is None
            else (raw_pending if isinstance(raw_pending, PendingClarification) else PendingClarification.from_dict(raw_pending))
        )

        raw_ret_ctx = data["retrieval_context"]
        ret_ctx = (
            raw_ret_ctx
            if isinstance(raw_ret_ctx, ConversationRetrievalContext)
            else ConversationRetrievalContext.from_dict(raw_ret_ctx)
        )

        return cls(
            conversation_id=data["conversation_id"],
            session_id=data["session_id"],
            owner_type=data["owner_type"],
            owner_id=data["owner_id"],
            session_status=data["session_status"],
            version=data["version"],
            current_intent=data.get("current_intent"),
            current_intent_id=data.get("current_intent_id"),
            previous_intent=data.get("previous_intent"),
            current_topic=data.get("current_topic"),
            slots=slots,
            resolved_fields=data["resolved_fields"],
            unresolved_fields=data["unresolved_fields"],
            pending_clarification=pending,
            retrieval_context=ret_ctx,
            last_idempotency_key=data.get("last_idempotency_key"),
            last_turn_id=data.get("last_turn_id"),
            created_at=data["created_at"],
            updated_at=data["updated_at"],
            last_active_at=data["last_active_at"],
            expires_at=data["expires_at"],
            schema_version=data["schema_version"],
        )


@dataclass
class StateTransitionSummary:
    previous_version: int
    new_version: int
    updated_slots: list[str] = field(default_factory=list)
    cleared_slots: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "previous_version": self.previous_version,
            "new_version": self.new_version,
            "updated_slots": list(self.updated_slots),
            "cleared_slots": list(self.cleared_slots),
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> StateTransitionSummary:
        if not isinstance(data, Mapping):
            raise TypeError("StateTransitionSummary must be a mapping")
        allowed = {"previous_version", "new_version", "updated_slots", "cleared_slots"}
        _reject_unknown_keys(data, allowed, "StateTransitionSummary")
        for req in ("previous_version", "new_version"):
            if req not in data:
                raise ValueError(f"Missing required StateTransitionSummary field: {req}")
        return cls(
            previous_version=data["previous_version"],
            new_version=data["new_version"],
            updated_slots=list(data.get("updated_slots", [])),
            cleared_slots=list(data.get("cleared_slots", [])),
        )


@dataclass
class Phase5Handoff:
    schema_version: str
    conversation_id: str
    turn_id: str
    message_classification: TurnAction | str
    handoff_status: HandoffStatus | str
    current_intent_id: str | None
    current_intent_label: str | None
    resolved_entities: dict[str, Any] = field(default_factory=dict)
    missing_fields: list[str] = field(default_factory=list)
    pending_clarification: PendingClarification | None = None
    retrieval_context: ConversationRetrievalContext = field(default_factory=ConversationRetrievalContext)
    state_transition_summary: StateTransitionSummary = field(
        default_factory=lambda: StateTransitionSummary(previous_version=0, new_version=1)
    )
    error: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        cls_val = (
            self.message_classification.value
            if isinstance(self.message_classification, Enum)
            else self.message_classification
        )
        status_val = self.handoff_status.value if isinstance(self.handoff_status, Enum) else self.handoff_status
        return {
            "schema_version": self.schema_version,
            "conversation_id": self.conversation_id,
            "turn_id": self.turn_id,
            "message_classification": cls_val,
            "handoff_status": status_val,
            "current_intent_id": self.current_intent_id,
            "current_intent_label": self.current_intent_label,
            "resolved_entities": _ensure_json_primitive(dict(self.resolved_entities), "Phase5Handoff.resolved_entities"),
            "missing_fields": list(self.missing_fields),
            "pending_clarification": (
                self.pending_clarification.to_dict() if self.pending_clarification is not None else None
            ),
            "retrieval_context": self.retrieval_context.to_dict(),
            "state_transition_summary": self.state_transition_summary.to_dict(),
            "error": _ensure_json_primitive(self.error, "Phase5Handoff.error"),
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> Phase5Handoff:
        if not isinstance(data, Mapping):
            raise TypeError("Phase5Handoff must be a mapping")
        allowed = {
            "schema_version",
            "conversation_id",
            "turn_id",
            "message_classification",
            "handoff_status",
            "current_intent_id",
            "current_intent_label",
            "resolved_entities",
            "missing_fields",
            "pending_clarification",
            "retrieval_context",
            "state_transition_summary",
            "error",
        }
        _reject_unknown_keys(data, allowed, "Phase5Handoff")
        required = (
            "schema_version",
            "conversation_id",
            "turn_id",
            "message_classification",
            "handoff_status",
            "resolved_entities",
            "missing_fields",
            "retrieval_context",
            "state_transition_summary",
        )
        missing = [k for k in required if k not in data]
        if missing:
            raise ValueError(f"Missing required Phase5Handoff field(s): {', '.join(missing)}")

        raw_pending = data.get("pending_clarification")
        pending = (
            None
            if raw_pending is None
            else (raw_pending if isinstance(raw_pending, PendingClarification) else PendingClarification.from_dict(raw_pending))
        )
        raw_ret = data["retrieval_context"]
        ret_ctx = (
            raw_ret
            if isinstance(raw_ret, ConversationRetrievalContext)
            else ConversationRetrievalContext.from_dict(raw_ret)
        )
        raw_summary = data["state_transition_summary"]
        summary = (
            raw_summary
            if isinstance(raw_summary, StateTransitionSummary)
            else StateTransitionSummary.from_dict(raw_summary)
        )
        return cls(
            schema_version=data["schema_version"],
            conversation_id=data["conversation_id"],
            turn_id=data["turn_id"],
            message_classification=data["message_classification"],
            handoff_status=data["handoff_status"],
            current_intent_id=data.get("current_intent_id"),
            current_intent_label=data.get("current_intent_label"),
            resolved_entities=data["resolved_entities"],
            missing_fields=data["missing_fields"],
            pending_clarification=pending,
            retrieval_context=ret_ctx,
            state_transition_summary=summary,
            error=data.get("error"),
        )
