"""Tests for the repaired Phase 3 query dataset."""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from ml.src.intent.constants import CANONICAL_INTENTS

PHASE3_DIR = Path(__file__).resolve().parents[1] / "datasets" / "phase3"
ORIGINAL = PHASE3_DIR / "candidate_queries.jsonl"
CORRECTED = PHASE3_DIR / "candidate_queries_corrected.jsonl"
AUDIT = PHASE3_DIR / "query_dataset_repair_audit.json"
REVIEW = PHASE3_DIR / "relevance_review_corrected"


def _load(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_corrected_query_dataset_is_balanced_distinct_and_aligned() -> None:
    rows = _load(CORRECTED)
    assert len(rows) == 120
    assert Counter(row["language"] for row in rows) == {"EN": 40, "HI": 40, "HINGLISH": 40}
    assert len({row["query_id"] for row in rows}) == 120
    assert len({row["text_original"] for row in rows}) == 120
    assert len({row["scenario_id"] for row in rows}) == 40
    assert set(row["intent_id"] for row in rows) == set(CANONICAL_INTENTS)
    for scenario_id in {row["scenario_id"] for row in rows}:
        assert {row["language"] for row in rows if row["scenario_id"] == scenario_id} == {"EN", "HI", "HINGLISH"}
    normalized = next(row for row in rows if row["query_id"] == "P3Q-CORR-004-HI")
    assert normalized["text_original"] == "साहसिक यात्रा से पहले सामान्य सुरक्षा कदम क्या हैं?"
    assert not normalized["text_original"].startswith((" ", "\t"))


def test_static_and_live_queries_are_explicit() -> None:
    rows = _load(CORRECTED)
    assert Counter(row["query_type"] for row in rows) == {"STATIC": 90, "LIVE": 30}
    assert all(row["source_type"] == "LLM_GENERATED_UNREVIEWED" for row in rows)
    assert all(row["review_status"] == "UNREVIEWED" for row in rows)


def test_original_and_prior_frozen_artifacts_remain_unchanged() -> None:
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    assert audit["source_hash"] == "f6603ded8142b1789a79dc4897bb9eac4201788ec56bc0c709544a4548ce6a8d"
    assert audit["row_count"] == 120
    assert audit["exact_duplicate_group_count"] == 18
    assert audit["corrected_row_count"] == 120
    frozen = json.loads((REVIEW / "frozen_evaluation_input_manifest.json").read_text(encoding="utf-8"))
    assert frozen["query_dataset_hash"] == audit["corrected_dataset_hash"]
    assert frozen["benchmark_allowed"] is False


def test_corrected_annotation_pool_is_pending_and_unique() -> None:
    with (REVIEW / "qrels_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 1620
    assert len({(row["query_id"], row["chunk_id"]) for row in rows}) == 1620
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)
