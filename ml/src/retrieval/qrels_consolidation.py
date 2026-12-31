"""Consolidate completed Phase 3 human annotation workbooks without modifying sources."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

PHASE3_DIR = Path(__file__).resolve().parents[2] / "datasets" / "phase3"
SOURCE_CSV = PHASE3_DIR / "pre_annotation" / "qrels_static_annotation_ready.csv"
WORKBOOK_DIR = Path(
    r"C:\Users\HP\.copilot\session-state\9f73d70a-5c54-4c53-bf89-7d7531f57575\files\all-22-workbooks"
)
OUTPUT_DIR = PHASE3_DIR / "qrels_reviewed"

REQUIRED_FIELDS = [
    "query_id",
    "query_text",
    "language",
    "chunk_id",
    "document_id",
    "source_title",
    "source_url",
    "jurisdiction",
    "chunk_text",
    "relevance_grade",
    "review_status",
    "reviewer",
    "reviewed_at",
    "reviewer_notes",
    "corpus_coverage_status",
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_source_rows() -> list[dict[str, str]]:
    with SOURCE_CSV.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def normalize(value: Any) -> str:
    return "" if value is None else str(value).strip()


def consolidation() -> dict[str, Any]:
    source_rows = load_source_rows()
    source_pairs = {(row["query_id"], row["chunk_id"]) for row in source_rows}
    source_by_pair = {(row["query_id"], row["chunk_id"]): row for row in source_rows}

    workbook_files = sorted(WORKBOOK_DIR.glob("BATCH-*_annotation_progress_pairs_*.xlsx"))
    if len(workbook_files) != 22:
        raise RuntimeError(f"Expected 22 annotation workbooks, found {len(workbook_files)}")

    reviewed_rows: list[dict[str, Any]] = []
    malformed: list[dict[str, Any]] = []
    duplicate_pairs: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    workbook_manifest: list[dict[str, Any]] = []
    provenance_counts: Counter[str] = Counter()
    review_status_counts: Counter[str] = Counter()
    grade_counts: Counter[str] = Counter()

    for workbook_path in workbook_files:
        workbook = load_workbook(workbook_path, read_only=True, data_only=False)
        if "Annotation" not in workbook.sheetnames:
            malformed.append(
                {"workbook": workbook_path.name, "type": "MISSING_ANNOTATION_SHEET"}
            )
            continue
        sheet = workbook["Annotation"]
        headers = [normalize(cell.value) for cell in next(sheet.iter_rows(min_row=1, max_row=1))]
        missing = [field for field in REQUIRED_FIELDS if field not in headers]
        if missing:
            malformed.append(
                {"workbook": workbook_path.name, "type": "MISSING_COLUMNS", "fields": missing}
            )
            continue

        row_count = 0
        for values in sheet.iter_rows(min_row=2, values_only=True):
            if not any(normalize(value) for value in values):
                continue
            row_count += 1
            row = dict(zip(headers, values))
            pair = (normalize(row.get("query_id")), normalize(row.get("chunk_id")))
            if not pair[0] or not pair[1]:
                malformed.append(
                    {
                        "workbook": workbook_path.name,
                        "row": row_count + 1,
                        "type": "MISSING_QUERY_OR_CHUNK_ID",
                        "row": row,
                    }
                )
                continue
            if pair in seen:
                duplicate_pairs.append(
                    {"workbook": workbook_path.name, "query_id": pair[0], "chunk_id": pair[1]}
                )
                continue
            seen.add(pair)

            source = source_by_pair.get(pair)
            if source is None:
                malformed.append(
                    {
                        "workbook": workbook_path.name,
                        "row": row_count + 1,
                        "type": "UNKNOWN_SOURCE_PAIR",
                        "query_id": pair[0],
                        "chunk_id": pair[1],
                    }
                )
                continue

            for field in REQUIRED_FIELDS:
                row[field] = normalize(row.get(field))
            grade = row["relevance_grade"]
            if grade not in {"0", "1", "2", "3"}:
                malformed.append(
                    {
                        "workbook": workbook_path.name,
                        "row": row_count + 1,
                        "type": "INVALID_RELEVANCE_GRADE",
                        "query_id": pair[0],
                        "chunk_id": pair[1],
                        "relevance_grade": grade,
                    }
                )
            status = row["review_status"]
            if status not in {"PENDING", "APPROVED", "NEEDS_ADJUDICATION", "REJECTED"}:
                malformed.append(
                    {
                        "workbook": workbook_path.name,
                        "row": row_count + 1,
                        "type": "INVALID_REVIEW_STATUS",
                        "query_id": pair[0],
                        "chunk_id": pair[1],
                        "review_status": status,
                    }
                )
            if status != "PENDING" and (not row["reviewer"] or not row["reviewed_at"]):
                malformed.append(
                    {
                        "workbook": workbook_path.name,
                        "row": row_count + 1,
                        "type": "SUBMITTED_ROW_MISSING_REVIEWER_OR_TIMESTAMP",
                        "query_id": pair[0],
                        "chunk_id": pair[1],
                    }
                )

            provenance = "USER_SUBMITTED"
            if "assistant" in row["reviewer_notes"].casefold() or "suggested" in row["reviewer_notes"].casefold():
                provenance = "USER_APPROVED_ASSISTANT_SUGGESTIONS"
            row["provenance"] = provenance
            provenance_counts[provenance] += 1
            review_status_counts[status] += 1
            grade_counts[grade] += 1
            reviewed = dict(row)
            reviewed["source_workbook"] = workbook_path.name
            reviewed["source_row"] = row_count + 1
            reviewed["source_csv_sha256"] = sha256(SOURCE_CSV)
            reviewed["source_xlsx_sha256"] = sha256(
                PHASE3_DIR / "pre_annotation" / "qrels_static_annotation_template.xlsx"
            )
            reviewed_rows.append(reviewed)

        workbook_manifest.append(
            {
                "workbook": workbook_path.name,
                "sha256": sha256(workbook_path),
                "row_count": row_count,
                "annotation_sheet_present": True,
                "instructions_sheet_present": "Instructions" in workbook.sheetnames,
            }
        )

    missing_pairs = sorted(source_pairs - seen)
    unresolved_query_issues = []
    if "P3Q-CORR-027" in {row["query_id"] for row in source_rows}:
        unresolved_query_issues.append(
            {
                "query_id": "P3Q-CORR-027",
                "issue": "INVALID_FRAGMENTARY_QUERY",
                "action": "Exclude from ordinary relevance interpretation; do not treat zero grades as valid non-relevance judgments.",
            }
        )
    if "P3Q-CORR-028" in {row["query_id"] for row in source_rows}:
        unresolved_query_issues.append(
            {
                "query_id": "P3Q-CORR-028",
                "issue": "QUERY_INTERPRETATION_REVIEW",
                "action": "Resolve intended query meaning before ordinary qrels scoring.",
            }
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    fields = REQUIRED_FIELDS + [
        "evaluation_track",
        "retrieval_audit_status",
        "provenance",
        "source_workbook",
        "source_row",
        "source_csv_sha256",
        "source_xlsx_sha256",
    ]
    reviewed_csv = OUTPUT_DIR / "qrels_reviewed.csv"
    with reviewed_csv.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(reviewed_rows)

    unresolved_path = OUTPUT_DIR / "unresolved_query_issues.csv"
    issue_fields = ["query_id", "issue", "action"]
    with unresolved_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=issue_fields)
        writer.writeheader()
        writer.writerows(unresolved_query_issues)

    consolidation_report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_csv_sha256": sha256(SOURCE_CSV),
        "source_xlsx_sha256": sha256(
            PHASE3_DIR / "pre_annotation" / "qrels_static_annotation_template.xlsx"
        ),
        "workbook_count": len(workbook_files),
        "workbook_manifest": workbook_manifest,
        "source_pair_count": len(source_pairs),
        "reviewed_pair_count": len(reviewed_rows),
        "missing_pair_count": len(missing_pairs),
        "missing_pairs": [{"query_id": pair[0], "chunk_id": pair[1]} for pair in missing_pairs],
        "duplicate_pair_count": len(duplicate_pairs),
        "duplicate_pairs": duplicate_pairs,
        "malformed_record_count": len(malformed),
        "malformed_records": malformed,
        "provenance_counts": dict(sorted(provenance_counts.items())),
        "review_status_counts": dict(sorted(review_status_counts.items())),
        "grade_counts": dict(sorted(grade_counts.items())),
    }
    (OUTPUT_DIR / "qrels_consolidation_report.json").write_text(
        json.dumps(consolidation_report, ensure_ascii=False, sort_keys=True, indent=2),
        encoding="utf-8",
    )

    validation_report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "passed": (
            len(source_pairs) == 1156
            and len(reviewed_rows) == 1156
            and len(duplicate_pairs) == 0
            and len(missing_pairs) == 0
            and len(malformed) == 0
        ),
        "source_pair_count": len(source_pairs),
        "reviewed_pair_count": len(reviewed_rows),
        "duplicate_pair_count": len(duplicate_pairs),
        "missing_pair_count": len(missing_pairs),
        "malformed_record_count": len(malformed),
        "invalid_grade_count": sum(
            1 for row in reviewed_rows if row["relevance_grade"] not in {"0", "1", "2", "3"}
        ),
        "non_pending_review_count": sum(
            1 for row in reviewed_rows if row["review_status"] != "PENDING"
        ),
        "source_hashes": {
            "csv": sha256(SOURCE_CSV),
            "xlsx": sha256(PHASE3_DIR / "pre_annotation" / "qrels_static_annotation_template.xlsx"),
        },
    }
    (OUTPUT_DIR / "qrels_validation_report.json").write_text(
        json.dumps(validation_report, ensure_ascii=False, sort_keys=True, indent=2),
        encoding="utf-8",
    )

    provenance_report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "provenance_counts": dict(sorted(provenance_counts.items())),
        "review_status_counts": dict(sorted(review_status_counts.items())),
        "grade_counts": dict(sorted(grade_counts.items())),
        "source_workbooks": workbook_manifest,
    }
    (OUTPUT_DIR / "annotation_provenance_report.json").write_text(
        json.dumps(provenance_report, ensure_ascii=False, sort_keys=True, indent=2),
        encoding="utf-8",
    )

    frozen_manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_csv_sha256": sha256(SOURCE_CSV),
        "source_xlsx_sha256": sha256(
            PHASE3_DIR / "pre_annotation" / "qrels_static_annotation_template.xlsx"
        ),
        "reviewed_csv_sha256": sha256(reviewed_csv),
        "reviewed_pair_count": len(reviewed_rows),
        "status": "FROZEN_PENDING_INDEPENDENT_REVIEW" if not validation_report["passed"] else "FROZEN",
    }
    (OUTPUT_DIR / "frozen_qrels_manifest.json").write_text(
        json.dumps(frozen_manifest, ensure_ascii=False, sort_keys=True, indent=2),
        encoding="utf-8",
    )
    return {
        "reviewed_pair_count": len(reviewed_rows),
        "missing_pair_count": len(missing_pairs),
        "duplicate_pair_count": len(duplicate_pairs),
        "malformed_record_count": len(malformed),
        "validation_passed": validation_report["passed"],
        "output_dir": str(OUTPUT_DIR),
    }


if __name__ == "__main__":
    print(json.dumps(consolidation(), ensure_ascii=False, indent=2))
