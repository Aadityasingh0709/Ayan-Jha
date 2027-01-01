"""Focused deterministic unit tests for Shakti ML Phase 4.1 (schemas & state validation)."""

from __future__ import annotations

import json
from copy import deepcopy
from datetime import datetime, timedelta, timezone

import pytest

from ml.src.conversation import (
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
    StateValidationError,
    TurnAction,
    UnsupportedSchemaVersionError,
    compute_expected_expires_at,
    validate_conversation_state,
    validate_phase5_handoff,
)


def _example_state_dict() -> dict:
    """Canonical example state aligned with PHASE4_CONVERSATION_STATE_SCHEMA.md & ADR-0019."""
    return {
        "conversation_id": "conv_darjeeling_001",
        "session_id": "sess_user42_01",
        "owner_type": "AUTHENTICATED_USER",
        "owner_id": "usr_42",
        "session_status": "AWAITING_CLARIFICATION",
        "version": 2,
        "current_intent": "TRAVEL_WEATHER",
        "current_intent_id": "I04",
        "previous_intent": None,
        "current_topic": "trip_to_darjeeling",
        "slots": {
            "destination": {
                "value": "Darjeeling",
                "status": "CONFIRMED",
                "provenance": "USER_EXPLICIT",
                "source_turn_id": "turn_0001",
                "updated_at": "2027-01-01T10:00:00+00:00",
                "candidates": [],
            },
            "travel_dates": {
                "value": None,
                "status": "MISSING",
                "provenance": None,
                "source_turn_id": None,
                "updated_at": "2027-01-01T10:00:00+00:00",
                "candidates": [],
            },
            "budget": {
                "value": {"amount": 10000, "currency": "INR"},
                "status": "CONFIRMED",
                "provenance": "USER_EXPLICIT",
                "source_turn_id": "turn_0002",
                "updated_at": "2027-01-01T10:01:10+00:00",
                "candidates": [],
            },
        },
        "resolved_fields": ["destination", "budget"],
        "unresolved_fields": ["travel_dates"],
        "pending_clarification": {
            "clarification_id": "clr_0001",
            "field": "travel_dates",
            "reason": "MISSING_MANDATORY",
            "candidates": [],
            "status": "PENDING",
            "asked_at": "2027-01-01T10:01:10+00:00",
            "attempts": 1,
        },
        "retrieval_context": {
            "country_code": "IN",
            "region": "WB",
            "requires_jurisdiction_specific_guidance": False,
        },
        "last_idempotency_key": "req_0002",
        "last_turn_id": "turn_0002",
        "created_at": "2027-01-01T10:00:00+00:00",
        "updated_at": "2027-01-01T10:01:10+00:00",
        "last_active_at": "2027-01-01T10:01:10+00:00",
        "expires_at": "2027-01-01T10:31:10+00:00",
        "schema_version": "1.0.0",
    }


def _example_handoff_dict() -> dict:
    return {
        "schema_version": "1.0.0",
        "conversation_id": "conv_darjeeling_001",
        "turn_id": "turn_0003",
        "message_classification": "CLARIFICATION_RESPONSE",
        "handoff_status": "READY_FOR_PROCESSING",
        "current_intent_id": "I04",
        "current_intent_label": "TRAVEL_WEATHER",
        "resolved_entities": {"destination": "Darjeeling", "travel_dates": "2027-01-09"},
        "missing_fields": [],
        "pending_clarification": None,
        "retrieval_context": {
            "country_code": "IN",
            "region": "WB",
            "requires_jurisdiction_specific_guidance": False,
        },
        "state_transition_summary": {
            "previous_version": 2,
            "new_version": 3,
            "updated_slots": ["travel_dates"],
            "cleared_slots": [],
        },
        "error": None,
    }


def test_full_conversation_state_roundtrip_and_json_clean() -> None:
    raw = _example_state_dict()
    state = validate_conversation_state(raw)
    serialized = state.to_dict()
    # Must be strictly JSON-compatible (no Enum/datetime/dataclass leakage)
    dumped = json.dumps(serialized)
    reloaded = json.loads(dumped)
    assert reloaded == raw
    revalidated = validate_conversation_state(reloaded)
    assert revalidated.to_dict() == raw


def test_nested_contracts_roundtrip() -> None:
    slot = SlotValue(
        value="Darjeeling",
        status=SlotStatus.CONFIRMED,
        provenance=SlotProvenance.CLARIFICATION_CONFIRMED,
        source_turn_id="turn_0003",
        updated_at="2027-01-01T10:02:00+00:00",
    )
    assert SlotValue.from_dict(slot.to_dict()).to_dict() == slot.to_dict()

    pending = PendingClarification(
        clarification_id="clr_0002",
        field="query_location",
        reason=ClarificationReason.AMBIGUOUS_ENTITY,
        candidates=["Kolkata", "Delhi"],
        status=ClarificationStatus.PENDING,
        asked_at="2027-01-01T10:02:00+00:00",
        attempts=2,
    )
    assert PendingClarification.from_dict(pending.to_dict()).to_dict() == pending.to_dict()

    ret_ctx = ConversationRetrievalContext(country_code="US", region=None, requires_jurisdiction_specific_guidance=True)
    assert ConversationRetrievalContext.from_dict(ret_ctx.to_dict()).to_dict() == ret_ctx.to_dict()

    handoff_raw = _example_handoff_dict()
    handoff = validate_phase5_handoff(handoff_raw)
    assert json.loads(json.dumps(handoff.to_dict())) == handoff_raw


def test_all_enums_accept_declared_and_reject_invalid() -> None:
    assert [a.value for a in TurnAction] == [
        "NEW_TOPIC",
        "FOLLOW_UP",
        "CORRECTION",
        "CLARIFICATION_RESPONSE",
        "ADDITIONAL_INFORMATION",
        "CANCEL_OR_RESET",
        "AMBIGUOUS",
    ]
    assert {s.value for s in SessionStatus} == {"ACTIVE", "AWAITING_CLARIFICATION", "EXPIRED", "RESET", "CLOSED"}
    assert {o.value for o in OwnerType} == {"AUTHENTICATED_USER", "ANONYMOUS_SESSION"}
    assert {s.value for s in SlotStatus} == {"CONFIRMED", "INFERRED", "AMBIGUOUS", "MISSING", "SUPERSEDED"}
    assert {p.value for p in SlotProvenance} == {
        "USER_EXPLICIT",
        "CLARIFICATION_CONFIRMED",
        "STATE_INHERITED",
        "DETERMINISTIC_INFERRED",
        "SUPERSEDED_BY_CORRECTION",
    }
    assert {r.value for r in ClarificationReason} == {"MISSING_MANDATORY", "AMBIGUOUS_ENTITY", "UNRESOLVED_REFERENCE"}
    assert {c.value for c in ClarificationStatus} == {"PENDING", "ANSWERED", "CANCELLED", "TIMED_OUT"}
    assert {h.value for h in HandoffStatus} == {
        "READY_FOR_PROCESSING",
        "AWAITING_CLARIFICATION",
        "NEW_TOPIC_OUT_OF_SCOPE",
        "CANCELLED_OR_RESET",
        "AMBIGUOUS_REQUEST",
    }

    bad_owner = _example_state_dict()
    bad_owner["owner_type"] = "GUEST"
    with pytest.raises(StateValidationError):
        validate_conversation_state(bad_owner)

    bad_status = _example_state_dict()
    bad_status["session_status"] = "PAUSED"
    with pytest.raises(StateValidationError):
        validate_conversation_state(bad_status)


@pytest.mark.parametrize("bad_ver", ["2.0.0", "1.0", "v1.0.0", "", 100])
def test_unsupported_and_malformed_schema_versions_rejected(bad_ver) -> None:
    raw = _example_state_dict()
    raw["schema_version"] = bad_ver
    with pytest.raises(UnsupportedSchemaVersionError):
        validate_conversation_state(raw)

    h_raw = _example_handoff_dict()
    h_raw["schema_version"] = bad_ver
    with pytest.raises(UnsupportedSchemaVersionError):
        validate_phase5_handoff(h_raw)


def test_required_fields_unknown_keys_ids_and_slot_keys_rejected() -> None:
    # Missing required field
    missing = _example_state_dict()
    del missing["owner_id"]
    with pytest.raises(StateValidationError):
        validate_conversation_state(missing)

    # Unknown key rejected strictly
    extra = _example_state_dict()
    extra["raw_chat_history"] = ["secret"]
    with pytest.raises(StateValidationError, match="Unknown key"):
        validate_conversation_state(extra)

    # Invalid URL-safe ID
    bad_id = _example_state_dict()
    bad_id["conversation_id"] = "bad id!"
    with pytest.raises(StateValidationError):
        validate_conversation_state(bad_id)

    # Unknown slot key
    bad_slot = _example_state_dict()
    bad_slot["slots"]["health_condition"] = {
        "value": "asthma",
        "status": "CONFIRMED",
        "provenance": "USER_EXPLICIT",
    }
    with pytest.raises(StateValidationError, match="Unknown slot key"):
        validate_conversation_state(bad_slot)


@pytest.mark.parametrize("bad_version", [0, -1, 1.5, "1", True, False])
def test_version_rejects_invalid_and_boolean_values(bad_version) -> None:
    raw = _example_state_dict()
    raw["version"] = bad_version
    with pytest.raises(StateValidationError):
        validate_conversation_state(raw)


def test_slot_value_provenance_and_status_invariants() -> None:
    base = _example_state_dict()
    base["session_status"] = "ACTIVE"
    base["pending_clarification"] = None

    # MISSING with value != None -> rejected
    s1 = deepcopy(base)
    s1["slots"]["travel_dates"]["value"] = "2027-01-05"
    with pytest.raises(StateValidationError):
        validate_conversation_state(s1)

    # DETERMINISTIC_INFERRED cannot be CONFIRMED
    s2 = deepcopy(base)
    s2["slots"]["origin"] = {
        "value": "Kolkata",
        "status": "CONFIRMED",
        "provenance": "DETERMINISTIC_INFERRED",
        "source_turn_id": "turn_0002",
    }
    with pytest.raises(StateValidationError):
        validate_conversation_state(s2)

    # CLARIFICATION_CONFIRMED is provenance, not status ("CLARIFIED" rejected)
    s3 = deepcopy(base)
    s3["slots"]["destination"]["status"] = "CLARIFIED"
    with pytest.raises(StateValidationError):
        validate_conversation_state(s3)

    # Valid CLARIFICATION_CONFIRMED with CONFIRMED status passes
    s4 = deepcopy(base)
    s4["slots"]["destination"]["provenance"] = "CLARIFICATION_CONFIRMED"
    assert validate_conversation_state(s4).slots["destination"].provenance == "CLARIFICATION_CONFIRMED"

    # AMBIGUOUS requires candidates & cannot be USER_EXPLICIT
    s5 = deepcopy(base)
    s5["slots"]["query_location"] = {
        "value": None,
        "status": "AMBIGUOUS",
        "provenance": "DETERMINISTIC_INFERRED",
        "candidates": [],
    }
    with pytest.raises(StateValidationError):
        validate_conversation_state(s5)

    # SUPERSEDED must use SUPERSEDED_BY_CORRECTION
    s6 = deepcopy(base)
    s6["slots"]["origin"] = {
        "value": "Darjeeling",
        "status": "SUPERSEDED",
        "provenance": "USER_EXPLICIT",
    }
    with pytest.raises(StateValidationError):
        validate_conversation_state(s6)


def test_resolved_and_unresolved_fields_consistency() -> None:
    # Overlap rejected
    overlap = _example_state_dict()
    overlap["unresolved_fields"] = ["destination", "travel_dates"]
    with pytest.raises(StateValidationError, match="overlap"):
        validate_conversation_state(overlap)

    # Non-CONFIRMED in resolved_fields rejected
    bad_res = _example_state_dict()
    bad_res["resolved_fields"] = ["destination", "travel_dates"]
    with pytest.raises(StateValidationError):
        validate_conversation_state(bad_res)


def test_pending_clarification_consistency_and_attempts() -> None:
    # ACTIVE with non-null pending_clarification rejected
    active_with_pending = _example_state_dict()
    active_with_pending["session_status"] = "ACTIVE"
    with pytest.raises(StateValidationError):
        validate_conversation_state(active_with_pending)

    # AWAITING_CLARIFICATION without pending_clarification rejected
    awaiting_no_pending = _example_state_dict()
    awaiting_no_pending["pending_clarification"] = None
    with pytest.raises(StateValidationError):
        validate_conversation_state(awaiting_no_pending)

    # Attempts = 1 and 2 pass; attempts = 3 rejected against default policy (max=2)
    for ok_attempts in (1, 2):
        raw = _example_state_dict()
        raw["pending_clarification"]["attempts"] = ok_attempts
        assert validate_conversation_state(raw).pending_clarification.attempts == ok_attempts

    too_many = _example_state_dict()
    too_many["pending_clarification"]["attempts"] = 3
    with pytest.raises(StateValidationError, match="attempts"):
        validate_conversation_state(too_many)

    # AMBIGUOUS_ENTITY requires candidates
    amb_clr = _example_state_dict()
    amb_clr["pending_clarification"]["reason"] = "AMBIGUOUS_ENTITY"
    amb_clr["pending_clarification"]["candidates"] = []
    with pytest.raises(StateValidationError):
        validate_conversation_state(amb_clr)


def test_timestamps_reject_naive_malformed_and_chronology_violations() -> None:
    naive = _example_state_dict()
    naive["created_at"] = "2027-01-01T10:00:00"
    with pytest.raises(StateValidationError, match="naive"):
        validate_conversation_state(naive)

    malformed = _example_state_dict()
    malformed["updated_at"] = "not-a-timestamp"
    with pytest.raises(StateValidationError):
        validate_conversation_state(malformed)

    bad_chrono = _example_state_dict()
    bad_chrono["updated_at"] = "2027-01-01T09:59:00+00:00"
    with pytest.raises(StateValidationError):
        validate_conversation_state(bad_chrono)


def test_expiry_formula_sliding_vs_absolute_and_custom_policy() -> None:
    policy = SessionPolicyConfig()
    assert policy.to_dict() == {
        "sliding_ttl_seconds": 1800,
        "max_session_lifetime_seconds": 86400,
        "max_clarification_attempts": 2,
    }

    # Case 1: sliding deadline wins (created_at=10:00, last_active_at=10:05 -> expires=10:35)
    c1 = datetime(2027, 1, 1, 10, 0, 0, tzinfo=timezone.utc)
    a1 = datetime(2027, 1, 1, 10, 5, 0, tzinfo=timezone.utc)
    assert compute_expected_expires_at(c1, a1, policy) == a1 + timedelta(seconds=1800)

    # Case 2: absolute max lifetime wins (last_active_at=23:50 same day -> capped at created_at + 24h)
    a2 = c1 + timedelta(hours=23, minutes=50)
    expected_abs = c1 + timedelta(seconds=86400)
    assert compute_expected_expires_at(c1, a2, policy) == expected_abs

    raw_abs = _example_state_dict()
    raw_abs["updated_at"] = a2.isoformat()
    raw_abs["last_active_at"] = a2.isoformat()
    raw_abs["expires_at"] = expected_abs.isoformat()
    assert validate_conversation_state(raw_abs).expires_at == expected_abs.isoformat()

    # Case 3: custom policy (sliding=300s, max=3600s)
    custom = SessionPolicyConfig(sliding_ttl_seconds=300, max_session_lifetime_seconds=3600, max_clarification_attempts=3)
    raw_custom = _example_state_dict()
    raw_custom["expires_at"] = (datetime(2027, 1, 1, 10, 1, 10, tzinfo=timezone.utc) + timedelta(seconds=300)).isoformat()
    raw_custom["pending_clarification"]["attempts"] = 3
    assert validate_conversation_state(raw_custom, policy=custom).pending_clarification.attempts == 3


def test_phase5_handoff_validation_and_awaiting_clarification() -> None:
    awaiting = _example_handoff_dict()
    awaiting["handoff_status"] = "AWAITING_CLARIFICATION"
    with pytest.raises(StateValidationError):
        validate_phase5_handoff(awaiting)

    awaiting["pending_clarification"] = _example_state_dict()["pending_clarification"]
    validated = validate_phase5_handoff(awaiting)
    assert validated.handoff_status == "AWAITING_CLARIFICATION"

    bad_summary = _example_handoff_dict()
    bad_summary["state_transition_summary"]["new_version"] = 1
    bad_summary["state_transition_summary"]["previous_version"] = 2
    with pytest.raises(StateValidationError):
        validate_phase5_handoff(bad_summary)


def test_validation_is_side_effect_free_and_clock_independent() -> None:
    # A historical 2020 state must still validate cleanly without calling system clock
    raw = _example_state_dict()
    raw["created_at"] = "2020-05-01T10:00:00+00:00"
    raw["updated_at"] = "2020-05-01T10:01:00+00:00"
    raw["last_active_at"] = "2020-05-01T10:01:00+00:00"
    raw["expires_at"] = "2020-05-01T10:31:00+00:00"
    raw["slots"]["destination"]["updated_at"] = "2020-05-01T10:00:00+00:00"
    raw["slots"]["travel_dates"]["updated_at"] = "2020-05-01T10:00:00+00:00"
    raw["slots"]["budget"]["updated_at"] = "2020-05-01T10:01:00+00:00"
    raw["pending_clarification"]["asked_at"] = "2020-05-01T10:01:00+00:00"
    snapshot = deepcopy(raw)
    res = validate_conversation_state(raw)
    assert raw == snapshot
    assert res.to_dict() == snapshot
