"""Focused deterministic unit tests for Shakti ML Phase 4.2 (follow-up & correction resolvers)."""

from __future__ import annotations

from copy import deepcopy

import pytest

from ml.src.conversation import (
    ConversationState,
    SlotProvenance,
    SlotStatus,
    StateValidationError,
    TurnAction,
    apply_additional_information,
    apply_correction,
    classify_turn,
    resolve_entity_target_slot,
    validate_conversation_state,
)


def _active_travel_state(*, awaiting_clarification: bool = False) -> ConversationState:
    raw = {
        "conversation_id": "conv_darjeeling_001",
        "session_id": "sess_user42_01",
        "owner_type": "AUTHENTICATED_USER",
        "owner_id": "usr_42",
        "session_status": "AWAITING_CLARIFICATION" if awaiting_clarification else "ACTIVE",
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
            "duration": {
                "value": {"value": 4, "unit": "DAYS"},
                "status": "CONFIRMED",
                "provenance": "USER_EXPLICIT",
                "source_turn_id": "turn_0001",
                "updated_at": "2027-01-01T10:00:00+00:00",
                "candidates": [],
            },
        },
        "resolved_fields": ["destination", "duration"],
        "unresolved_fields": ["travel_dates"] if awaiting_clarification else [],
        "pending_clarification": (
            {
                "clarification_id": "clr_0001",
                "field": "travel_dates",
                "reason": "MISSING_MANDATORY",
                "candidates": [],
                "status": "PENDING",
                "asked_at": "2027-01-01T10:01:00+00:00",
                "attempts": 1,
            }
            if awaiting_clarification
            else None
        ),
        "retrieval_context": {
            "country_code": "IN",
            "region": "WB",
            "requires_jurisdiction_specific_guidance": False,
        },
        "last_idempotency_key": "req_0002",
        "last_turn_id": "turn_0002",
        "created_at": "2027-01-01T10:00:00+00:00",
        "updated_at": "2027-01-01T10:01:00+00:00",
        "last_active_at": "2027-01-01T10:01:00+00:00",
        "expires_at": "2027-01-01T10:31:00+00:00",
        "schema_version": "1.0.0",
    }
    return validate_conversation_state(raw)


def _ent(
    entity_type: str,
    normalized_value,
    *,
    semantic_role: str = "WEATHER_QUERY_LOCATION",
    surface_text: str = "",
    resolution_status: str = "RESOLVED",
    source_rule: str = "dict_match",
    confidence_type: str = "RULE_MATCH",
) -> dict:
    return {
        "entity_type": entity_type,
        "normalized_value": normalized_value,
        "semantic_role": semantic_role,
        "surface_text": surface_text or str(normalized_value),
        "resolution_status": resolution_status,
        "requires_clarification": False,
        "source_rule": source_rule,
        "confidence_type": confidence_type,
    }


def _pred(intent_id: str, label: str, *, uncertain: bool = False) -> dict:
    return {
        "predicted_intent_id": intent_id,
        "predicted_intent_label": label,
        "is_uncertain": uncertain,
    }


# A. All seven TurnAction values reachable across EN, HI, and HINGLISH
def test_all_seven_turn_actions_multilingual() -> None:
    active = _active_travel_state()
    awaiting = _active_travel_state(awaiting_clarification=True)

    # 1. CANCEL_OR_RESET (EN, HI, HINGLISH)
    for phrase in ("start over", "नया शुरू करो", "cancel karo"):
        res = classify_turn(phrase, state=awaiting)
        assert res.action == TurnAction.CANCEL_OR_RESET

    # 2. CORRECTION (EN, HI, HINGLISH)
    for phrase in ("Actually, I meant Shimla", "मेरा मतलब शिमला था", "Shimla badal do"):
        res = classify_turn(phrase, state=active)
        assert res.action == TurnAction.CORRECTION

    # 3. CLARIFICATION_RESPONSE
    res_clr = classify_turn(
        "Next weekend",
        entity_result={"entities": [_ent("E02", "2027-01-09")]},
        state=awaiting,
    )
    assert res_clr.action == TurnAction.CLARIFICATION_RESPONSE

    # 4. NEW_TOPIC (initial & out-of-scope)
    assert classify_turn("What is the weather in Kolkata?", intent_prediction=_pred("I01", "CURRENT_WEATHER")).action == TurnAction.NEW_TOPIC
    assert classify_turn("Explain how machine learning works", intent_prediction=_pred("I11", "OUT_OF_SCOPE"), state=active).action == TurnAction.NEW_TOPIC

    # 5. FOLLOW_UP (EN, HI, HINGLISH)
    for phrase in ("What about tomorrow?", "वहाँ कल कैसा मौसम रहेगा?", "wahan kal kya scene hai?"):
        res_fu = classify_turn(phrase, intent_prediction=_pred("I09", "FOLLOW_UP"), state=active)
        assert res_fu.action == TurnAction.FOLLOW_UP

    # 6. ADDITIONAL_INFORMATION
    res_add = classify_turn(
        "My budget is ₹10,000",
        entity_result={"entities": [_ent("E09", {"amount": 10000, "currency": "INR"})]},
        state=active,
    )
    assert res_add.action == TurnAction.ADDITIONAL_INFORMATION

    # 7. AMBIGUOUS
    assert classify_turn("asdfghjkl", intent_prediction=_pred("I12", "UNKNOWN", uncertain=True)).action == TurnAction.AMBIGUOUS


# B. Precedence conflicts & I12/uncertain never promoted to NEW_TOPIC
def test_precedence_conflicts_and_unknown_never_out_of_scope() -> None:
    awaiting = _active_travel_state(awaiting_clarification=True)
    # Reset beats correction cue
    assert classify_turn("Actually, cancel and start over", state=awaiting).action == TurnAction.CANCEL_OR_RESET
    # Explicit correction cue beats pending clarification
    assert classify_turn("Actually, I meant Shimla", state=awaiting).action == TurnAction.CORRECTION
    # Pending clarification ignores non-matching slot entity (budget when travel_dates is pending)
    non_match = classify_turn(
        "My budget is 10000",
        entity_result={"entities": [_ent("E09", {"amount": 10000, "currency": "INR"})]},
        state=awaiting,
    )
    assert non_match.action != TurnAction.CLARIFICATION_RESPONSE
    # I12 / UNKNOWN or uncertain prediction never becomes NEW_TOPIC
    assert classify_turn("hello??", intent_prediction=_pred("I12", "UNKNOWN", uncertain=True)).action == TurnAction.AMBIGUOUS
    assert classify_turn("Darjeeling", intent_prediction=_pred("I11", "OUT_OF_SCOPE", uncertain=True)).action == TurnAction.AMBIGUOUS


# C. Follow-up requires active context anchor; bare pronoun without anchor -> AMBIGUOUS
def test_bare_reference_pronouns_require_location_anchor() -> None:
    for bare in ("there", "wahan", "वहाँ"):
        assert classify_turn(bare, intent_prediction=_pred("I09", "FOLLOW_UP"), state=None).action == TurnAction.AMBIGUOUS


# D. Additional information preserves confirmed slots and blocks silent conflict overwrite
def test_additional_information_adds_compatible_and_blocks_conflict() -> None:
    active = _active_travel_state()
    ts = "2027-01-01T10:02:00+00:00"

    # Compatible addition
    cls_add = classify_turn(
        "My budget is 10000",
        entity_result={"entities": [_ent("E09", {"amount": 10000, "currency": "INR"})]},
        state=active,
    )
    res_add = apply_additional_information(
        active,
        cls_add,
        {"entities": [_ent("E09", {"amount": 10000, "currency": "INR"})]},
        turn_id="turn_0003",
        updated_at=ts,
    )
    assert res_add.applied is True
    assert res_add.updated_slots == ["budget"]
    assert res_add.updated_state.slots["destination"].value == "Darjeeling"
    assert res_add.updated_state.slots["budget"].status == SlotStatus.CONFIRMED

    # Conflicting value without correction cue -> blocked
    conflict_ent = {"entities": [_ent("E01", "Shimla", semantic_role="DESTINATION")]}
    cls_conf = classify_turn("Shimla", entity_result=conflict_ent, state=active)
    assert cls_conf.action == TurnAction.AMBIGUOUS
    res_conf = apply_additional_information(
        active,
        cls_add,
        conflict_ent,
        turn_id="turn_0003",
        updated_at=ts,
    )
    assert res_conf.applied is False
    assert res_conf.conflicting_slots == ["destination"]
    assert res_conf.updated_state.slots["destination"].value == "Darjeeling"


# E, H. Correction replaces only targeted slot, preserves unrelated slots, returns SUPERSEDED record
def test_correction_replaces_only_target_and_captures_superseded() -> None:
    active = _active_travel_state()
    ts = "2027-01-01T10:03:00+00:00"
    # Explicit fixture entity (since Phase 2 dictionary does not cover all cities like Gangtok)
    gangtok_ent = {"entities": [_ent("E01", "Gangtok", semantic_role="DESTINATION", surface_text="Gangtok")]}
    cls_corr = classify_turn("Actually, I meant Gangtok", entity_result=gangtok_ent, state=active)
    assert cls_corr.action == TurnAction.CORRECTION

    res = apply_correction(
        active,
        cls_corr,
        gangtok_ent,
        turn_id="turn_0003",
        updated_at=ts,
        text="Actually, I meant Gangtok",
    )
    assert res.applied is True
    assert res.updated_slots == ["destination"]
    assert res.updated_state.slots["destination"].value == "Gangtok"
    assert res.updated_state.slots["destination"].status == SlotStatus.CONFIRMED
    assert res.updated_state.slots["destination"].provenance == SlotProvenance.USER_EXPLICIT
    # Unrelated duration slot preserved
    assert res.updated_state.slots["duration"].value == {"value": 4, "unit": "DAYS"}
    # Previous value captured as SUPERSEDED / SUPERSEDED_BY_CORRECTION
    assert len(res.superseded_slots) == 1
    assert res.superseded_slots[0].slot_name == "destination"
    assert res.superseded_slots[0].previous_slot.value == "Darjeeling"
    assert res.superseded_slots[0].previous_slot.status == SlotStatus.SUPERSEDED
    assert res.superseded_slots[0].previous_slot.provenance == SlotProvenance.SUPERSEDED_BY_CORRECTION


# F. Conservative E01 location mapping
def test_e01_location_mapping_conservative_and_ambiguous_cues() -> None:
    assert resolve_entity_target_slot(_ent("E01", "Kolkata", semantic_role="WEATHER_QUERY_LOCATION"), "weather in Kolkata") == ("query_location", None)
    assert resolve_entity_target_slot(_ent("E01", "Kolkata", semantic_role="WEATHER_QUERY_LOCATION", surface_text="Kolkata"), "from Kolkata") == ("origin", None)
    assert resolve_entity_target_slot(_ent("E01", "Shimla", semantic_role="WEATHER_QUERY_LOCATION", surface_text="Shimla"), "travel to Shimla") == ("destination", None)
    slot, err = resolve_entity_target_slot(
        _ent("E01", "Kolkata", semantic_role="WEATHER_QUERY_LOCATION", surface_text="Kolkata"),
        "from Kolkata to Kolkata",
    )
    assert slot is None and err is not None


# G. Non-RESOLVED entities do not overwrite confirmed slots
@pytest.mark.parametrize("bad_status", ["AMBIGUOUS", "PARTIALLY_RESOLVED", "UNRESOLVED", "MISSING_CONTEXT"])
def test_non_resolved_entities_do_not_overwrite(bad_status: str) -> None:
    active = _active_travel_state()
    ent = {"entities": [_ent("E01", "Shimla", semantic_role="DESTINATION", resolution_status=bad_status)]}
    cls_corr = classify_turn("Actually, I meant Shimla", entity_result=ent, state=active)
    res = apply_correction(active, cls_corr, ent, turn_id="turn_0003", updated_at="2027-01-01T10:03:00+00:00")
    assert res.applied is False
    assert res.updated_state.slots["destination"].value == "Darjeeling"


# I. Context-derived entity values are INFERRED / DETERMINISTIC_INFERRED, never USER_EXPLICIT
def test_context_derived_entity_uses_inferred_provenance() -> None:
    active = _active_travel_state()
    ctx_ent = {
        "entities": [
            _ent(
                "E01",
                "Kolkata",
                semantic_role="WEATHER_QUERY_LOCATION",
                surface_text="there",
                source_rule="context_location_resolution",
                confidence_type="RULE_MATCH_WITH_CONTEXT",
            )
        ]
    }
    cls_fu = classify_turn("What about there?", intent_prediction=_pred("I09", "FOLLOW_UP"), entity_result=ctx_ent, state=active)
    res = apply_additional_information(active, cls_fu, ctx_ent, turn_id="turn_0003", updated_at="2027-01-01T10:03:00+00:00")
    assert res.applied is True
    assert res.updated_state.slots["query_location"].status == SlotStatus.INFERRED
    assert res.updated_state.slots["query_location"].provenance == SlotProvenance.DETERMINISTIC_INFERRED


# J. Pending clarification target is not cleared or resolved by Phase 4.2
def test_pending_clarification_target_protected_from_phase4_2_mutation() -> None:
    awaiting = _active_travel_state(awaiting_clarification=True)
    date_ent = {"entities": [_ent("E02", "2027-01-09")]}
    cls_corr = classify_turn("Actually, 2027-01-09", entity_result=date_ent, state=awaiting)
    res = apply_correction(awaiting, cls_corr, date_ent, turn_id="turn_0003", updated_at="2027-01-01T10:03:00+00:00")
    assert res.applied is False
    assert res.updated_state.pending_clarification is not None
    assert res.updated_state.pending_clarification.field == "travel_dates"


# K, L, M, N. Immutability, malformed inputs, caller-controlled timestamps, no version/TTL mutation
def test_immutability_malformed_inputs_timestamps_and_no_lifecycle_mutation() -> None:
    active = _active_travel_state()
    snapshot = deepcopy(active.to_dict())

    # Malformed / empty inputs fail safely
    assert classify_turn(None, state=active).action == TurnAction.AMBIGUOUS
    assert classify_turn("", state=active).action == TurnAction.AMBIGUOUS

    # Naive timestamp rejected
    cls_corr = classify_turn("Actually, Shimla", state=active)
    with pytest.raises(StateValidationError):
        apply_correction(
            active,
            cls_corr,
            {"entities": [_ent("E01", "Shimla", semantic_role="DESTINATION")]},
            turn_id="turn_0003",
            updated_at="2027-01-01T10:03:00",
        )

    # Valid correction preserves version, last_active_at, expires_at and does not mutate input state
    res = apply_correction(
        active,
        cls_corr,
        {"entities": [_ent("E01", "Shimla", semantic_role="DESTINATION")]},
        turn_id="turn_0003",
        updated_at="2027-01-01T10:03:00+00:00",
    )
    assert active.to_dict() == snapshot
    assert res.updated_state.version == active.version
    assert res.updated_state.last_active_at == active.last_active_at
    assert res.updated_state.expires_at == active.expires_at
