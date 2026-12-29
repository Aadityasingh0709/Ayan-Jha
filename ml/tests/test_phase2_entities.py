"""Tests for the Shakti Phase 2 rules-based entity baseline."""

from __future__ import annotations

import csv
import json
from datetime import datetime
from pathlib import Path

from ml.src.entities.dataset import ANNOTATION_READY_PATH
from ml.src.entities.bulk_attestation import (
    APPROVAL_SCOPE,
    AUDIT_PATH,
    CANDIDATE_PATH,
    REVIEWED_PATH,
)
from ml.src.entities.extractor import extract_entities
from ml.src.entities.schema import ENTITY_TYPES
from ml.src.intent.predict import IntentPredictor


def test_multilingual_multi_entity_extraction() -> None:
    result = extract_entities(
        "Will it rain in Darjeeling this weekend? I am planning a 3-day trip by train.",
        reference_datetime=datetime(2026, 12, 29),
        timezone_name="Asia/Kolkata",
    )
    types = {item["entity_type"] for item in result["entities"]}
    assert {"E01", "E02", "E03", "E04", "E06"} <= types
    assert result["language"] == "EN"

    hi = extract_entities("क्या कल कोलकाता में बारिश होगी?")
    assert hi["language"] == "HI"
    assert {"E01", "E02", "E04"} <= {item["entity_type"] for item in hi["entities"]}

    hinglish = extract_entities("Kal Darjeeling mein snowfall hone ke chances hain kya?")
    assert hinglish["language"] == "HINGLISH"
    assert {"E01", "E02", "E04"} <= {item["entity_type"] for item in hinglish["entities"]}


def test_relative_date_requires_reference_context() -> None:
    missing = extract_entities("What about tomorrow?")
    tomorrow = next(item for item in missing["entities"] if item["entity_type"] == "E02")
    assert tomorrow["resolution_status"] == "MISSING_CONTEXT"
    assert tomorrow["requires_clarification"] is True

    resolved = extract_entities(
        "What about tomorrow?",
        reference_datetime=datetime(2026, 12, 31),
        timezone_name="Asia/Kolkata",
    )
    assert next(item for item in resolved["entities"] if item["entity_type"] == "E02")["normalized_value"] == "2027-01-01"


def test_context_location_resolution_and_unresolved_pronouns() -> None:
    result = extract_entities(
        "What about the weather there tomorrow?",
        previous_context="I am planning a trip to Darjeeling.",
        reference_datetime=datetime(2026, 12, 29),
        timezone_name="Asia/Kolkata",
    )
    locations = [item for item in result["entities"] if item["entity_type"] == "E01"]
    assert locations
    assert any(item["source_rule"] == "context_location_resolution" for item in locations)

    unresolved = extract_entities("What about the weather there?")
    assert not any(item["source_rule"] == "context_location_resolution" for item in unresolved["entities"])


def test_entity_schema_and_original_offsets() -> None:
    text = "A 3-day trip to Shimla by train with 38°C heat."
    result = extract_entities(text)
    for item in result["entities"]:
        assert item["entity_type"] in set(ENTITY_TYPES)
        assert item["end_offset"] > item["start_offset"]
        assert text[item["start_offset"]:item["end_offset"]] == item["surface_text"]


def test_empty_and_malformed_input() -> None:
    assert extract_entities("")["entities"] == []
    assert extract_entities("   ")["entities"] == []


def test_phase2_candidate_dataset_is_separate_and_unreviewed() -> None:
    assert ANNOTATION_READY_PATH.exists()
    with ANNOTATION_READY_PATH.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    assert len(rows) == 967
    assert len({row["candidate_id"] for row in rows}) == len(rows)
    assert {row["language"] for row in rows} == {"EN", "HI", "HINGLISH"}
    assert all(row["source_type"] == "LLM_GENERATED_UNREVIEWED" for row in rows)
    assert all(row["review_status"] == "UNREVIEWED" for row in rows)
    assert all(row["human_review_decision"] == "PENDING" for row in rows)
    assert all(row["candidate_readiness"] == "CANDIDATE_ONLY_NOT_APPROVED" for row in rows)

    phase1_rows = [row for row in rows if row["source_dataset"] == "PHASE1_RAW_USER_MESSAGES"]
    assert len(phase1_rows) == 691
    assert all(json.loads(row["entity_annotations"]) is not None for row in rows)


def test_phase1_intent_and_phase2_entity_integration() -> None:
    text = "Will it rain in Darjeeling tomorrow?"
    intent = IntentPredictor().predict(text)
    entities = extract_entities(
        text,
        intent_prediction=intent,
        reference_datetime=datetime(2026, 12, 29),
        timezone_name="Asia/Kolkata",
    )
    assert intent["predicted_intent_id"] == "I02"
    assert entities["intent_prediction"]["predicted_intent_id"] == "I02"
    assert {"E01", "E02", "E04"} <= {item["entity_type"] for item in entities["entities"]}


def test_phase2_bulk_attestation_is_separate_and_complete() -> None:
    assert CANDIDATE_PATH.exists()
    assert REVIEWED_PATH.exists()
    assert AUDIT_PATH.exists()

    with REVIEWED_PATH.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    audit = json.loads(AUDIT_PATH.read_text(encoding="utf-8"))
    assert len(rows) == 967
    assert audit["candidate_record_count"] == 967
    assert audit["reviewed_record_count"] == 967
    assert audit["omitted_record_count"] == 0
    assert audit["candidate_dataset_unchanged"] is True
    assert audit["all_records_approved"] is True
    assert audit["all_records_linked"] is True
    assert all(row["human_review_decision"] == "APPROVED" for row in rows)
    assert all(row["review_status"] == "REVIEWED" for row in rows)
    assert all(row["reviewer"] == "Product Owner" for row in rows)
    assert all(row["review_method"] == "OWNER_BULK_ATTESTATION" for row in rows)
    assert all(row["approval_scope"] == APPROVAL_SCOPE for row in rows)
