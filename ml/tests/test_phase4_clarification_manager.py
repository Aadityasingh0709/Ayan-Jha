"""Focused deterministic unit tests for Shakti ML Phase 4.3 (clarification manager)."""

from __future__ import annotations

from copy import deepcopy

import pytest

from ml.src.conversation import (
    ClarificationReason,
    ClarificationResponseStatus,
    ClarificationSelectionStatus,
    ConversationState,
    SessionPolicyConfig,
    SessionStatus,
    SlotProvenance,
    SlotStatus,
    StateValidationError,
    TurnAction,
    classify_turn,
    process_clarification_response,
    select_clarification,
    validate_conversation_state,
)

ASKED_AT = "2027-01-01T10:01:00+00:00"
TURN_1_AT = "2027-01-01T10:02:00+00:00"
TURN_2_AT = "2027-01-01T10:03:00+00:00"


def _base_state(
    intent_id: str | None = "I04",
    intent_label: str | None = "TRAVEL_WEATHER",
    *,
    slots: dict | None = None,
    resolved_fields: list[str] | None = None,
    unresolved_fields: list[str] | None = None,
    requires_jurisdiction: bool = False,
) -> ConversationState:
    raw = {
        "conversation_id": "conv_clarify_001",
        "session_id": "sess_user42_01",
        "owner_type": "AUTHENTICATED_USER",
        "owner_id": "usr_42",
        "session_status": "ACTIVE",
        "version": 2,
        "current_intent": intent_label,
        "current_intent_id": intent_id,
        "previous_intent": None,
        "current_topic": "trip_planning",
        "slots": slots or {},
        "resolved_fields": resolved_fields or [],
        "unresolved_fields": unresolved_fields or [],
        "pending_clarification": None,
        "retrieval_context": {
            "country_code": "IN",
            "region": None,
            "requires_jurisdiction_specific_guidance": requires_jurisdiction,
        },
        "last_idempotency_key": "req_0002",
        "last_turn_id": "turn_0002",
        "created_at": "2027-01-01T10:00:00+00:00",
        "updated_at": "2027-01-01T10:00:30+00:00",
        "last_active_at": "2027-01-01T10:00:30+00:00",
        "expires_at": "2027-01-01T10:30:30+00:00",
        "schema_version": "1.0.0",
    }
    return validate_conversation_state(raw)


def _confirmed(val, ts: str = "2027-01-01T10:00:00+00:00") -> dict:
    return {
        "value": val,
        "status": "CONFIRMED",
        "provenance": "USER_EXPLICIT",
        "source_turn_id": "turn_0001",
        "updated_at": ts,
        "candidates": [],
    }


def _ent(
    entity_type: str,
    normalized_value,
    *,
    semantic_role: str = "WEATHER_QUERY_LOCATION",
    surface_text: str = "",
    resolution_status: str = "RESOLVED",
) -> dict:
    return {
        "entity_type": entity_type,
        "normalized_value": normalized_value,
        "semantic_role": semantic_role,
        "surface_text": surface_text or str(normalized_value),
        "resolution_status": resolution_status,
        "requires_clarification": False,
        "source_rule": "dict_match",
        "confidence_type": "RULE_MATCH",
    }


# 1, 2, 3, 4, 5, 6. Mandatory slot matrix for I01-I12
def test_mandatory_slot_matrix_and_single_selection_priority() -> None:
    # I01 missing query_location
    s1 = _base_state("I01", "CURRENT_WEATHER")
    r1 = select_clarification(s1, clarification_id="clr_01", asked_at=ASKED_AT)
    assert r1.status == ClarificationSelectionStatus.CLARIFICATION_REQUIRED
    assert r1.pending_clarification is not None
    assert r1.pending_clarification.field == "query_location"

    # I02 missing both query_location and travel_dates -> selects query_location first, then travel_dates
    s2 = _base_state("I02", "WEATHER_FORECAST")
    r2_first = select_clarification(s2, clarification_id="clr_02a", asked_at=ASKED_AT)
    assert r2_first.status == ClarificationSelectionStatus.CLARIFICATION_REQUIRED
    assert r2_first.pending_clarification.field == "query_location"
    assert r2_first.missing_fields == ["query_location", "travel_dates"]

    # Resolve query_location -> next selection picks travel_dates
    cls_loc = classify_turn("Kolkata", entity_result={"entities": [_ent("E01", "Kolkata")]}, state=r2_first.updated_state)
    res_loc = process_clarification_response(
        r2_first.updated_state,
        cls_loc,
        {"entities": [_ent("E01", "Kolkata")]},
        turn_id="turn_0003",
        updated_at=TURN_1_AT,
    )
    assert res_loc.status == ClarificationResponseStatus.RESOLVED
    r2_second = select_clarification(res_loc.updated_state, clarification_id="clr_02b", asked_at=TURN_2_AT)
    assert r2_second.status == ClarificationSelectionStatus.CLARIFICATION_REQUIRED
    assert r2_second.pending_clarification.field == "travel_dates"

    # I03, I04, I05
    assert select_clarification(_base_state("I03", "HEAT_RISK"), clarification_id="c3", asked_at=ASKED_AT).pending_clarification.field == "query_location"
    assert select_clarification(_base_state("I04", "TRAVEL_WEATHER"), clarification_id="c4", asked_at=ASKED_AT).pending_clarification.field == "destination"
    assert select_clarification(_base_state("I05", "PACKING_ADVICE"), clarification_id="c5", asked_at=ASKED_AT).pending_clarification.field == "destination"

    # I06 query_location OR destination: either one suffices; neither -> ask only query_location
    s6_none = _base_state("I06", "ACTIVITY_SUGGESTION")
    assert select_clarification(s6_none, clarification_id="c6a", asked_at=ASKED_AT).pending_clarification.field == "query_location"
    s6_dest = _base_state("I06", "ACTIVITY_SUGGESTION", slots={"destination": _confirmed("Darjeeling")}, resolved_fields=["destination"])
    assert select_clarification(s6_dest, clarification_id="c6b", asked_at=ASKED_AT).status == ClarificationSelectionStatus.NO_CLARIFICATION_REQUIRED

    # I07 does not invent mandatory preference slots
    s7 = _base_state("I07", "DESTINATION_DISCOVERY")
    assert select_clarification(s7, clarification_id="c7", asked_at=ASKED_AT).status == ClarificationSelectionStatus.NO_CLARIFICATION_REQUIRED

    # I08 general vs jurisdiction-specific
    s8_gen = _base_state("I08", "SAFETY_INFORMATION", requires_jurisdiction=False)
    assert select_clarification(s8_gen, clarification_id="c8a", asked_at=ASKED_AT).status == ClarificationSelectionStatus.NO_CLARIFICATION_REQUIRED
    s8_jur = _base_state("I08", "SAFETY_INFORMATION", requires_jurisdiction=True)
    assert select_clarification(s8_jur, clarification_id="c8b", asked_at=ASKED_AT).pending_clarification.field == "query_location"

    # I09-I12 do not trigger domain-slot clarification
    for iid, ilab in (("I09", "FOLLOW_UP"), ("I10", "CLARIFICATION"), ("I11", "OUT_OF_SCOPE"), ("I12", "UNKNOWN")):
        assert select_clarification(_base_state(iid, ilab), clarification_id=f"c_{iid}", asked_at=ASKED_AT).status == ClarificationSelectionStatus.NO_CLARIFICATION_REQUIRED


# 7, 8, 9. Already pending preserved; AMBIGUOUS_ENTITY vs MISSING_MANDATORY
def test_already_pending_preserved_and_ambiguous_vs_missing_reasons() -> None:
    s_amb = _base_state(
        "I01",
        "CURRENT_WEATHER",
        slots={
            "query_location": {
                "value": None,
                "status": "AMBIGUOUS",
                "provenance": "DETERMINISTIC_INFERRED",
                "candidates": ["Kolkata", "Delhi"],
            }
        },
        unresolved_fields=["query_location"],
    )
    first = select_clarification(s_amb, clarification_id="clr_amb_1", asked_at=ASKED_AT)
    assert first.status == ClarificationSelectionStatus.CLARIFICATION_REQUIRED
    assert first.pending_clarification.reason == ClarificationReason.AMBIGUOUS_ENTITY
    assert first.pending_clarification.candidates == ["Kolkata", "Delhi"]

    # Calling select_clarification again preserves the existing pending item without creating a second
    second = select_clarification(first.updated_state, clarification_id="clr_amb_2", asked_at=TURN_1_AT)
    assert second.status == ClarificationSelectionStatus.ALREADY_PENDING
    assert second.pending_clarification.clarification_id == "clr_amb_1"


# 10, 11, 12, 22. Successful matching, non-RESOLVED rejection, unrelated/ambiguous rejection, EN/HI/Hinglish
@pytest.mark.parametrize(
    ("text", "ent_val"),
    [
        ("Darjeeling", "Darjeeling"),
        ("दार्जिलिंग", "Darjeeling"),
        ("Darjeeling jana hai", "Darjeeling"),
    ],
)
def test_successful_clarification_resolution_multilingual_fixtures(text: str, ent_val: str) -> None:
    s = _base_state("I05", "PACKING_ADVICE")
    sel = select_clarification(s, clarification_id="clr_dest", asked_at=ASKED_AT)
    ent_res = {"entities": [_ent("E01", ent_val, surface_text=text)]}
    cls = classify_turn(text, entity_result=ent_res, state=sel.updated_state)
    res = process_clarification_response(
        sel.updated_state,
        cls,
        ent_res,
        turn_id="turn_0003",
        updated_at=TURN_1_AT,
        text=text,
    )
    assert res.status == ClarificationResponseStatus.RESOLVED
    assert res.resolved_field == "destination"
    assert res.updated_state.session_status == SessionStatus.ACTIVE
    assert res.updated_state.pending_clarification is None
    assert res.updated_state.slots["destination"].status == SlotStatus.CONFIRMED
    assert res.updated_state.slots["destination"].provenance == SlotProvenance.CLARIFICATION_CONFIRMED
    assert "destination" in res.updated_state.resolved_fields
    assert "destination" not in res.updated_state.unresolved_fields


def test_non_resolved_and_unrelated_entities_do_not_resolve() -> None:
    s = _base_state("I04", "TRAVEL_WEATHER", slots={"destination": _confirmed("Darjeeling")}, resolved_fields=["destination"])
    sel = select_clarification(s, clarification_id="clr_dates", asked_at=ASKED_AT)

    # Non-RESOLVED entity -> RETRY_CLARIFICATION (attempts becomes 2)
    non_res = {"entities": [_ent("E02", "2027-01-09", resolution_status="AMBIGUOUS")]}
    cls_1 = classify_turn("maybe next week", entity_result=non_res, state=sel.updated_state)
    r1 = process_clarification_response(sel.updated_state, cls_1, non_res, turn_id="turn_0003", updated_at=TURN_1_AT)
    assert r1.status == ClarificationResponseStatus.RETRY_CLARIFICATION
    assert r1.updated_state.pending_clarification.attempts == 2

    # Unrelated entity (budget when travel_dates is pending) -> second failure -> MAX_ATTEMPTS_REACHED
    unrelated = {"entities": [_ent("E09", {"amount": 10000, "currency": "INR"})]}
    cls_2 = classify_turn("budget 10000", entity_result=unrelated, state=r1.updated_state)
    r2 = process_clarification_response(r1.updated_state, cls_2, unrelated, turn_id="turn_0004", updated_at=TURN_2_AT)
    assert r2.status == ClarificationResponseStatus.MAX_ATTEMPTS_REACHED
    assert r2.unresolved_field == "travel_dates"
    assert r2.updated_state.pending_clarification is None
    assert r2.updated_state.session_status == SessionStatus.ACTIVE
    assert "travel_dates" in r2.updated_state.unresolved_fields


# 13, 14, 15, 16. ADR-0019 exact 2-attempt semantics & fresh counter for new distinct field
def test_adr_0019_two_unsuccessful_responses_and_fresh_counter_for_new_field() -> None:
    s = _base_state("I02", "WEATHER_FORECAST")
    sel_1 = select_clarification(s, clarification_id="clr_loc", asked_at=ASKED_AT)
    assert sel_1.pending_clarification.attempts == 1

    # Ambiguous E01 cue ("from Kolkata to Kolkata") -> unsuccessful response #1 -> RETRY_CLARIFICATION (attempts=2)
    amb_loc = {"entities": [_ent("E01", "Kolkata", surface_text="Kolkata")]}
    cls_amb = classify_turn("from Kolkata to Kolkata", entity_result=amb_loc, state=sel_1.updated_state)
    r_retry = process_clarification_response(
        sel_1.updated_state,
        cls_amb,
        amb_loc,
        turn_id="turn_0003",
        updated_at=TURN_1_AT,
        text="from Kolkata to Kolkata",
    )
    assert r_retry.status == ClarificationResponseStatus.RETRY_CLARIFICATION
    assert r_retry.updated_state.pending_clarification.attempts == 2

    # Unsuccessful response #2 -> MAX_ATTEMPTS_REACHED (no 3rd prompt)
    r_max = process_clarification_response(
        r_retry.updated_state,
        classify_turn("not sure", state=r_retry.updated_state),
        None,
        turn_id="turn_0004",
        updated_at=TURN_2_AT,
    )
    assert r_max.status == ClarificationResponseStatus.MAX_ATTEMPTS_REACHED
    assert r_max.updated_state.pending_clarification is None

    # A new distinct field (travel_dates on I04) starts fresh at attempts=1
    s_new = _base_state("I04", "TRAVEL_WEATHER", slots={"destination": _confirmed("Darjeeling")}, resolved_fields=["destination"])
    sel_new = select_clarification(s_new, clarification_id="clr_new", asked_at=ASKED_AT)
    assert sel_new.pending_clarification.field == "travel_dates"
    assert sel_new.pending_clarification.attempts == 1


# 17, 18. CANCEL_OR_RESET, NEW_TOPIC, and CORRECTION precedence
def test_cancel_new_topic_and_correction_precedence() -> None:
    s = _base_state("I04", "TRAVEL_WEATHER", slots={"destination": _confirmed("Darjeeling")}, resolved_fields=["destination"])
    sel = select_clarification(s, clarification_id="clr_dates", asked_at=ASKED_AT)

    # CORRECTION does not consume attempts and preserves pending clarification
    cls_corr = classify_turn("Actually, I meant Shimla", state=sel.updated_state)
    assert cls_corr.action == TurnAction.CORRECTION
    res_corr = process_clarification_response(sel.updated_state, cls_corr, None, turn_id="turn_0003", updated_at=TURN_1_AT)
    assert res_corr.status == ClarificationResponseStatus.DEFERRED_TO_CORRECTION
    assert res_corr.updated_state.pending_clarification.attempts == 1
    assert res_corr.updated_state.session_status == SessionStatus.AWAITING_CLARIFICATION

    # CANCEL_OR_RESET abandons pending clarification
    cls_rst = classify_turn("start over", state=sel.updated_state)
    res_rst = process_clarification_response(sel.updated_state, cls_rst, None, turn_id="turn_0003", updated_at=TURN_1_AT)
    assert res_rst.status == ClarificationResponseStatus.ABANDONED_FOR_RESET
    assert res_rst.updated_state.pending_clarification is None
    assert res_rst.updated_state.session_status == SessionStatus.RESET

    # NEW_TOPIC abandons pending clarification
    cls_nt = classify_turn("Explain ML", intent_prediction={"predicted_intent_id": "I11", "predicted_intent_label": "OUT_OF_SCOPE", "is_uncertain": False}, state=sel.updated_state)
    res_nt = process_clarification_response(sel.updated_state, cls_nt, None, turn_id="turn_0003", updated_at=TURN_1_AT)
    assert res_nt.status == ClarificationResponseStatus.ABANDONED_FOR_NEW_TOPIC
    assert res_nt.updated_state.pending_clarification is None
    assert res_nt.updated_state.session_status == SessionStatus.ACTIVE


# 19, 20, 21, 23. Immutability, lifecycle fields preserved, naive timestamps rejected
def test_immutability_lifecycle_preservation_and_timestamp_validation() -> None:
    s = _base_state("I01", "CURRENT_WEATHER")
    snapshot = deepcopy(s.to_dict())

    with pytest.raises(StateValidationError):
        select_clarification(s, clarification_id="clr_bad", asked_at="2027-01-01T10:01:00")

    sel = select_clarification(s, clarification_id="clr_ok", asked_at=ASKED_AT)
    assert s.to_dict() == snapshot
    assert sel.updated_state.version == s.version
    assert sel.updated_state.last_active_at == s.last_active_at
    assert sel.updated_state.expires_at == s.expires_at
    assert sel.updated_state.created_at == s.created_at
    assert sel.updated_state.owner_id == s.owner_id
    assert sel.updated_state.last_idempotency_key == s.last_idempotency_key

    # NO_PENDING_CLARIFICATION on ACTIVE state
    res_none = process_clarification_response(
        s,
        classify_turn("Kolkata", state=s),
        None,
        turn_id="turn_0003",
        updated_at=TURN_1_AT,
    )
    assert res_none.status == ClarificationResponseStatus.NO_PENDING_CLARIFICATION

    # Custom policy (max_clarification_attempts=1)
    custom = SessionPolicyConfig(max_clarification_attempts=1)
    res_custom = process_clarification_response(
        sel.updated_state,
        classify_turn("not sure", state=sel.updated_state),
        None,
        turn_id="turn_0003",
        updated_at=TURN_1_AT,
        policy=custom,
    )
    assert res_custom.status == ClarificationResponseStatus.MAX_ATTEMPTS_REACHED


# A. INFERRED slot / UNRESOLVED_REFERENCE & two-failure path under schema 1.0.0
def test_inferred_slot_unresolved_reference_and_two_failures() -> None:
    s = _base_state(
        "I01",
        "CURRENT_WEATHER",
        slots={
            "query_location": {
                "value": "Kolkata",
                "status": "INFERRED",
                "provenance": "DETERMINISTIC_INFERRED",
                "source_turn_id": "turn_0001",
                "updated_at": "2027-01-01T10:00:00+00:00",
                "candidates": [],
            }
        },
    )
    snapshot = deepcopy(s.to_dict())

    sel = select_clarification(s, clarification_id="clr_inf", asked_at=ASKED_AT)
    assert s.to_dict() == snapshot
    assert sel.status == ClarificationSelectionStatus.CLARIFICATION_REQUIRED
    assert sel.pending_clarification is not None
    assert sel.pending_clarification.field == "query_location"
    assert sel.pending_clarification.reason == ClarificationReason.UNRESOLVED_REFERENCE
    assert sel.pending_clarification.candidates == ["Kolkata"]
    assert sel.updated_state.slots["query_location"].status == SlotStatus.INFERRED
    assert sel.updated_state.slots["query_location"].provenance == SlotProvenance.DETERMINISTIC_INFERRED
    # Schema 1.0.0 forbids INFERRED slots in unresolved_fields
    assert "query_location" not in sel.updated_state.unresolved_fields
    validate_conversation_state(sel.updated_state)

    # First unsuccessful response -> RETRY_CLARIFICATION, attempts == 2
    r1 = process_clarification_response(
        sel.updated_state,
        classify_turn("not sure", state=sel.updated_state),
        None,
        turn_id="turn_0003",
        updated_at=TURN_1_AT,
    )
    assert r1.status == ClarificationResponseStatus.RETRY_CLARIFICATION
    assert r1.updated_state.pending_clarification is not None
    assert r1.updated_state.pending_clarification.attempts == 2
    validate_conversation_state(r1.updated_state)

    # Second unsuccessful response -> MAX_ATTEMPTS_REACHED, slot remains INFERRED (not promoted or deleted)
    r2 = process_clarification_response(
        r1.updated_state,
        classify_turn("still unsure", state=r1.updated_state),
        None,
        turn_id="turn_0004",
        updated_at=TURN_2_AT,
    )
    assert r2.status == ClarificationResponseStatus.MAX_ATTEMPTS_REACHED
    assert r2.unresolved_field == "query_location"
    assert r2.updated_state.pending_clarification is None
    assert r2.updated_state.session_status == SessionStatus.ACTIVE
    assert r2.updated_state.slots["query_location"].status == SlotStatus.INFERRED
    assert r2.updated_state.slots["query_location"].provenance == SlotProvenance.DETERMINISTIC_INFERRED
    assert r2.updated_state.slots["query_location"].value == "Kolkata"
    assert "query_location" not in r2.updated_state.unresolved_fields
    validate_conversation_state(r2.updated_state)


# B. I06 alternative-location rule: confirmed query_location, ambiguous/inferred destination
def test_i06_alternative_location_ambiguous_and_inferred_destination() -> None:
    s_ql = _base_state("I06", "ACTIVITY_SUGGESTION", slots={"query_location": _confirmed("Kolkata")}, resolved_fields=["query_location"])
    assert select_clarification(s_ql, clarification_id="c6_ql", asked_at=ASKED_AT).status == ClarificationSelectionStatus.NO_CLARIFICATION_REQUIRED

    s_amb_dest = _base_state(
        "I06",
        "ACTIVITY_SUGGESTION",
        slots={
            "destination": {
                "value": None,
                "status": "AMBIGUOUS",
                "provenance": "DETERMINISTIC_INFERRED",
                "candidates": ["Darjeeling", "Shimla"],
            }
        },
        unresolved_fields=["destination"],
    )
    r_amb = select_clarification(s_amb_dest, clarification_id="c6_amb", asked_at=ASKED_AT)
    assert r_amb.status == ClarificationSelectionStatus.CLARIFICATION_REQUIRED
    assert r_amb.pending_clarification.field == "destination"
    assert r_amb.pending_clarification.reason == ClarificationReason.AMBIGUOUS_ENTITY
    assert r_amb.pending_clarification.candidates == ["Darjeeling", "Shimla"]

    s_inf_dest = _base_state(
        "I06",
        "ACTIVITY_SUGGESTION",
        slots={
            "destination": {
                "value": "Darjeeling",
                "status": "INFERRED",
                "provenance": "DETERMINISTIC_INFERRED",
                "candidates": [],
            }
        },
    )
    r_inf = select_clarification(s_inf_dest, clarification_id="c6_inf", asked_at=ASKED_AT)
    assert r_inf.status == ClarificationSelectionStatus.CLARIFICATION_REQUIRED
    assert r_inf.pending_clarification.field == "destination"
    assert r_inf.pending_clarification.reason == ClarificationReason.UNRESOLVED_REFERENCE
    assert r_inf.pending_clarification.candidates == ["Darjeeling"]


# C. Multiple RESOLVED entities mapping to the same pending field with different values
def test_multiple_conflicting_matching_entities_do_not_resolve() -> None:
    s = _base_state("I04", "TRAVEL_WEATHER", slots={"destination": _confirmed("Darjeeling")}, resolved_fields=["destination"])
    sel = select_clarification(s, clarification_id="clr_conflict", asked_at=ASKED_AT)
    conflicting = {
        "entities": [
            _ent("E02", "2027-01-09"),
            _ent("E02", "2027-01-16"),
        ]
    }
    cls = classify_turn("Jan 9 or Jan 16", entity_result=conflicting, state=sel.updated_state)
    res = process_clarification_response(
        sel.updated_state,
        cls,
        conflicting,
        turn_id="turn_0003",
        updated_at=TURN_1_AT,
        text="Jan 9 or Jan 16",
    )
    assert res.status == ClarificationResponseStatus.RETRY_CLARIFICATION
    assert res.unresolved_field == "travel_dates"
    assert res.updated_state.pending_clarification is not None
    assert res.updated_state.pending_clarification.attempts == 2
    assert "travel_dates" not in res.updated_state.slots
    validate_conversation_state(res.updated_state)
