"""Validation tests for the human annotation working environment."""

from __future__ import annotations

import csv
import json
from pathlib import Path

from openpyxl import load_workbook

from ml.src.retrieval.human_annotation import (
    BATCH_DIR,
    OUTPUT_DIR,
    PROGRESS_PATH,
    SOURCE_CSV,
    VALIDATION_REPORT_PATH,
)


def test_human_annotation_batches_cover_all_static_pairs() -> None:
    with SOURCE_CSV.open(encoding="utf-8-sig", newline="") as handle:
        source_rows = list(csv.DictReader(handle))
    batch_rows = []
    batch_files = sorted(BATCH_DIR.glob("BATCH-*_annotation.csv"))
    assert len(batch_files) == 22
    for path in batch_files:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            batch_rows.extend(csv.DictReader(handle))

    assert len(source_rows) == 1156
    assert len(batch_rows) == 1156
    assert {(row["query_id"], row["chunk_id"]) for row in source_rows} == {
        (row["query_id"], row["chunk_id"]) for row in batch_rows
    }
    assert all(row["relevance_grade"] == "" for row in batch_rows)
    assert all(row["review_status"] == "PENDING" for row in batch_rows)
    assert all(row["reviewer"] == "" for row in batch_rows)
    assert all(row["reviewed_at"] == "" for row in batch_rows)


def test_human_annotation_workbooks_and_progress_are_present() -> None:
    progress = json.loads(PROGRESS_PATH.read_text(encoding="utf-8"))
    assert progress["status"] == "NOT_STARTED"
    assert progress["static_query_count"] == 87
    assert progress["pending_pair_count"] == 1156
    assert len(progress["batches"]) == 22
    assert all(batch["status"] == "PENDING" for batch in progress["batches"])

    workbook = load_workbook(
        BATCH_DIR / "BATCH-01_annotation.xlsx",
        read_only=True,
    )
    assert "Annotation" in workbook.sheetnames
    assert "Instructions" in workbook.sheetnames
    assert workbook["Annotation"].max_row > 1


def test_first_batch_csv_and_xlsx_have_matching_rows() -> None:
    csv_path = BATCH_DIR / "BATCH-01_annotation.csv"
    xlsx_path = BATCH_DIR / "BATCH-01_annotation.xlsx"
    with csv_path.open(encoding="utf-8-sig", newline="") as handle:
        csv_rows = list(csv.DictReader(handle))
    workbook = load_workbook(xlsx_path, read_only=True)
    sheet = workbook["Annotation"]
    headers = [cell.value for cell in next(sheet.iter_rows(min_row=1, max_row=1))]
    xlsx_rows = [
        dict(zip(headers, values))
        for values in sheet.iter_rows(min_row=2, values_only=True)
    ]
    assert len(csv_rows) == len(xlsx_rows) == 59
    assert csv_rows[0]["query_id"] == xlsx_rows[0]["query_id"]
    assert csv_rows[-1]["chunk_id"] == xlsx_rows[-1]["chunk_id"]


def test_human_annotation_validation_passes() -> None:
    report = json.loads(VALIDATION_REPORT_PATH.read_text(encoding="utf-8"))
    assert report["passed"] is True
    assert report["source_csv_hash_valid"] is True
    assert report["source_xlsx_hash_valid"] is True
    assert report["batch_count"] == 22
    assert report["duplicate_pair_count"] == 0
    assert report["all_rows_pending"] is True
