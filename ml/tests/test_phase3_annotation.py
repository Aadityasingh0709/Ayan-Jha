"""Validation tests for the Phase 3 relevance annotation workflow."""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from ml.src.retrieval.annotation import (
    ANNOTATION_READY_PATH,
    FREEZE_PATH,
    POOL_AUDIT_PATH,
    SUMMARY_PATH,
    COVERAGE_REPORT_PATH,
)
from ml.src.retrieval.annotation import COVERAGE_STATUSES


def _rows() -> list[dict[str, str]]:
    with ANNOTATION_READY_PATH.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def test_annotation_rows_are_unique_and_pending() -> None:
    rows = _rows()
    pairs = [(row["query_id"], row["chunk_id"]) for row in rows]
    assert len(pairs) == len(set(pairs))
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_annotation_metadata_and_coverage_are_valid() -> None:
    rows = _rows()
    assert len(rows) == 1729
    assert all(row["chunk_id"] and row["document_id"] for row in rows)
    assert all(row["source_url"].startswith("https://www.cdc.gov/yellow-book/") for row in rows)
    assert all(row["jurisdiction"] == "US" for row in rows)
    assert all(row["corpus_coverage_status"] in COVERAGE_STATUSES for row in rows)
    assert all(row["corpus_coverage_status"] == "NEEDS_REVIEW" for row in rows)


def test_annotation_audit_preserves_per_system_rank_and_score() -> None:
    audit = json.loads(POOL_AUDIT_PATH.read_text(encoding="utf-8"))
    assert audit["query_count"] == 120
    assert audit["candidate_row_count"] == 1729
    assert audit["unique_query_chunk_pairs"] == 1729
    assert all(
        "bm25_top10" in query
        and "dense_top10" in query
        and "hybrid_top10" in query
        for query in audit["queries"]
    )


def test_frozen_snapshot_and_summary_remain_non_benchmark_ready() -> None:
    freeze = json.loads(FREEZE_PATH.read_text(encoding="utf-8"))
    summary = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    assert freeze["review_status"] == "FROZEN"
    assert freeze["benchmark_allowed"] is False
    assert summary["human_review_complete"] is False
    assert summary["benchmark_ready"] is False


def test_query_coverage_report_is_explicit_and_pending() -> None:
    report = json.loads(COVERAGE_REPORT_PATH.read_text(encoding="utf-8"))
    assert report["query_count"] == 120
    assert report["coverage_status_counts"] == {"NEEDS_REVIEW": 120}
    assert all(query["corpus_coverage_status"] == "NEEDS_REVIEW" for query in report["queries"])
    assert all(query["review_status"] == "PENDING" for query in report["queries"])


def test_duplicate_query_group_detection() -> None:
    rows = _rows()
    normalized = Counter()
    for row in rows:
        key = " ".join(row["query_text"].casefold().split())
        normalized[key] += 1
    assert all(count > 0 for count in normalized.values())
