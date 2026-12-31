"""Create human annotation batches from the locked static annotation pool."""

from __future__ import annotations

import csv
import json
from collections import OrderedDict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

PHASE3_DIR = Path(__file__).resolve().parents[2] / "datasets" / "phase3"
SOURCE_CSV = PHASE3_DIR / "pre_annotation" / "qrels_static_annotation_ready.csv"
OUTPUT_DIR = PHASE3_DIR / "human_annotation"
BATCH_DIR = OUTPUT_DIR / "batches"
PROGRESS_PATH = OUTPUT_DIR / "annotation_progress.json"
VALIDATION_REPORT_PATH = OUTPUT_DIR / "annotation_validation_report.json"
ARTIFACT_MANIFEST_PATH = OUTPUT_DIR / "annotation_artifact_manifest.json"
SOURCE_CSV_SHA256 = "617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60"
SOURCE_XLSX_SHA256 = "fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900"


def load_static_rows() -> list[dict[str, str]]:
    with SOURCE_CSV.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def build_batches(batch_size: int = 4) -> dict[str, Any]:
    rows = load_static_rows()
    query_ids = list(OrderedDict.fromkeys(row["query_id"] for row in rows))
    batches = []
    BATCH_DIR.mkdir(parents=True, exist_ok=True)
    for batch_index, offset in enumerate(range(0, len(query_ids), batch_size), start=1):
        batch_query_ids = query_ids[offset:offset + batch_size]
        batch_rows = [row for row in rows if row["query_id"] in batch_query_ids]
        batch_id = f"BATCH-{batch_index:02d}"
        csv_path = BATCH_DIR / f"{batch_id}_annotation.csv"
        xlsx_path = BATCH_DIR / f"{batch_id}_annotation.xlsx"

        fields = list(rows[0].keys())
        with csv_path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(batch_rows)

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Annotation"
        sheet.append(fields)
        for cell in sheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="1F4E78")
            cell.alignment = Alignment(wrap_text=True)
        for row in batch_rows:
            sheet.append([row[field] for field in fields])
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = f"A1:{chr(64 + len(fields))}{len(batch_rows) + 1}"
        for column in range(1, len(fields) + 1):
            sheet.column_dimensions[chr(64 + column)].width = 18
        sheet.column_dimensions["B"].width = 45
        sheet.column_dimensions["I"].width = 70

        grade = DataValidation(type="list", formula1='"0,1,2,3"', allow_blank=True)
        status = DataValidation(type="list", formula1='"PENDING,APPROVED,NEEDS_ADJUDICATION,REJECTED"', allow_blank=False)
        sheet.add_data_validation(grade)
        sheet.add_data_validation(status)
        grade.add(f"J2:J{len(batch_rows) + 1}")
        status.add(f"K2:K{len(batch_rows) + 1}")
        instructions = workbook.create_sheet("Instructions")
        instructions.append(["Grade", "Meaning"])
        instructions.append(["0", "Not relevant"])
        instructions.append(["1", "Marginally relevant"])
        instructions.append(["2", "Relevant but partial"])
        instructions.append(["3", "Highly relevant"])
        instructions.append(["Submission", "Enter reviewer and UTC timestamp before review_status leaves PENDING."])
        instructions.column_dimensions["A"].width = 18
        instructions.column_dimensions["B"].width = 90
        workbook.save(xlsx_path)

        batches.append(
            {
                "batch_id": batch_id,
                "query_ids": batch_query_ids,
                "pair_count": len(batch_rows),
                "csv_path": str(csv_path),
                "xlsx_path": str(xlsx_path),
                "status": "PENDING",
            }
        )

    progress = {
        "phase": "SHAKTI_PHASE3_HUMAN_ANNOTATION",
        "status": "NOT_STARTED",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "static_query_count": len(query_ids),
        "candidate_pair_count": len(rows),
        "batch_size": batch_size,
        "completed_query_count": 0,
        "completed_pair_count": 0,
        "pending_query_count": len(query_ids),
        "pending_pair_count": len(rows),
        "batches": batches,
        "source_csv_sha256": SOURCE_CSV_SHA256,
        "source_xlsx_sha256": SOURCE_XLSX_SHA256,
        "first_batch_ready": len(batches) > 0,
    }
    PROGRESS_PATH.write_text(json.dumps(progress, ensure_ascii=False, sort_keys=True, indent=2), encoding="utf-8")
    artifact_manifest = {
        "generated_at": progress["generated_at"],
        "source_csv_sha256": SOURCE_CSV_SHA256,
        "source_xlsx_sha256": SOURCE_XLSX_SHA256,
        "batches": [
            {
                "batch_id": batch["batch_id"],
                "query_ids": batch["query_ids"],
                "pair_count": batch["pair_count"],
                "csv_sha256": sha256_file(Path(batch["csv_path"])),
                "xlsx_sha256": sha256_file(Path(batch["xlsx_path"])),
            }
            for batch in batches
        ],
    }
    ARTIFACT_MANIFEST_PATH.write_text(
        json.dumps(artifact_manifest, ensure_ascii=False, sort_keys=True, indent=2),
        encoding="utf-8",
    )
    return progress


def validate_annotation_environment() -> dict[str, Any]:
    source_rows = load_static_rows()
    source_xlsx = PHASE3_DIR / "pre_annotation" / "qrels_static_annotation_template.xlsx"
    batch_files = sorted(BATCH_DIR.glob("BATCH-*_annotation.csv"))
    batch_rows: list[dict[str, str]] = []
    batch_pair_counts: dict[str, int] = {}
    malformed_batches: list[str] = []
    for batch_file in batch_files:
        with batch_file.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        batch_pair_counts[batch_file.name] = len(rows)
        batch_rows.extend(rows)
        if not rows:
            malformed_batches.append(batch_file.name)

    source_pairs = {(row["query_id"], row["chunk_id"]) for row in source_rows}
    batch_pairs = [(row["query_id"], row["chunk_id"]) for row in batch_rows]
    duplicate_pairs = sorted(
        pair for pair, count in __import__("collections").Counter(batch_pairs).items() if count > 1
    )
    missing_required = [
        (row["query_id"], row["chunk_id"])
        for row in batch_rows
        if not row.get("query_id")
        or not row.get("query_text")
        or not row.get("chunk_id")
        or not row.get("document_id")
        or not row.get("source_url")
        or not row.get("chunk_text")
    ]
    invalid_status = [
        row["query_id"]
        for row in batch_rows
        if row.get("review_status") not in {"PENDING", "APPROVED", "NEEDS_ADJUDICATION", "REJECTED"}
    ]
    invalid_grade = [
        row["query_id"]
        for row in batch_rows
        if row.get("relevance_grade") not in {"", "0", "1", "2", "3"}
    ]
    submitted_without_metadata = [
        row["query_id"]
        for row in batch_rows
        if row.get("relevance_grade") not in {"", None}
        and (not row.get("reviewer") or not row.get("reviewed_at"))
    ]

    report = {
        "validated_at": datetime.now(timezone.utc).isoformat(),
        "source_csv_sha256": sha256_file(SOURCE_CSV),
        "source_xlsx_sha256": sha256_file(source_xlsx),
        "source_csv_hash_valid": sha256_file(SOURCE_CSV) == SOURCE_CSV_SHA256,
        "source_xlsx_hash_valid": sha256_file(source_xlsx) == SOURCE_XLSX_SHA256,
        "source_query_count": len({row["query_id"] for row in source_rows}),
        "source_pair_count": len(source_pairs),
        "batch_count": len(batch_files),
        "batch_pair_count": len(batch_rows),
        "batch_query_count": len({row["query_id"] for row in batch_rows}),
        "batch_pair_counts": batch_pair_counts,
        "batch_pair_count_valid": len(batch_rows) == len(source_rows) == 1156,
        "all_source_pairs_present": set(batch_pairs) == source_pairs,
        "duplicate_pair_count": len(duplicate_pairs),
        "duplicate_pairs": duplicate_pairs,
        "missing_required_field_count": len(missing_required),
        "missing_required_fields": missing_required,
        "invalid_status_count": len(invalid_status),
        "invalid_status_query_ids": invalid_status,
        "invalid_grade_count": len(invalid_grade),
        "invalid_grade_query_ids": invalid_grade,
        "submitted_without_reviewer_or_timestamp_count": len(submitted_without_metadata),
        "submitted_without_reviewer_or_timestamp": submitted_without_metadata,
        "malformed_batch_count": len(malformed_batches),
        "malformed_batches": malformed_batches,
        "all_rows_pending": all(row.get("review_status") == "PENDING" for row in batch_rows),
        "all_grades_blank": all(row.get("relevance_grade") == "" for row in batch_rows),
        "all_reviewers_blank": all(row.get("reviewer") == "" for row in batch_rows),
        "all_reviewed_at_blank": all(row.get("reviewed_at") == "" for row in batch_rows),
    }
    report["passed"] = (
        report["source_csv_hash_valid"]
        and report["source_xlsx_hash_valid"]
        and report["source_query_count"] == 87
        and report["source_pair_count"] == 1156
        and report["batch_count"] == 22
        and report["batch_pair_count_valid"]
        and report["all_source_pairs_present"]
        and report["duplicate_pair_count"] == 0
        and report["missing_required_field_count"] == 0
        and report["invalid_status_count"] == 0
        and report["invalid_grade_count"] == 0
        and report["submitted_without_reviewer_or_timestamp_count"] == 0
        and report["malformed_batch_count"] == 0
        and report["all_rows_pending"]
        and report["all_grades_blank"]
        and report["all_reviewers_blank"]
        and report["all_reviewed_at_blank"]
    )
    VALIDATION_REPORT_PATH.write_text(
        json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2),
        encoding="utf-8",
    )
    return report


def sha256_file(path: Path) -> str:
    import hashlib

    return hashlib.sha256(path.read_bytes()).hexdigest()


if __name__ == "__main__":
    print(json.dumps(build_batches(), ensure_ascii=False, indent=2))
