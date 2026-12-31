"""Consolidate completed Phase 3 human annotation workbooks without modifying sources.

Expected workbook directory:
  Pass `workbook_dir` to `consolidation()`, set `SHAKTI_PHASE3_WORKBOOK_DIR`,
  or place the 22 `BATCH-*_annotation_progress_pairs_*.xlsx` workbooks in
  `ml/datasets/phase3/human_annotation/completed_batches/`.
"""

from __future__ import annotations

import csv
import hashlib
import json
import os
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

PHASE3_DIR = Path(__file__).resolve().parents[2] / "datasets" / "phase3"
SOURCE_CSV = PHASE3_DIR / "pre_annotation" / "qrels_static_annotation_ready.csv"
DEFAULT_WORKBOOK_DIR = PHASE3_DIR / "human_annotation" / "completed_batches"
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

ALLOWED_REVIEW_STATUSES = {
    "PENDING",
    "REVIEWED",
    "APPROVED",
    "NEEDS_ADJUDICATION",
    "REJECTED",
}

QUARANTINED_QUERY_ISSUES = {
    "P3Q-CORR-027": (
        "INVALID_FRAGMENTARY_QUERY",
        "Exclude from ordinary relevance interpretation; do not treat zero grades as valid non-relevance judgments.",
    ),
    "P3Q-CORR-028": (
        "QUERY_INTERPRETATION_REVIEW",
        "Quarantined for query interpretation review; exclude from ordinary qrels scoring until resolved.",
    ),
}

_BATCH_NUM_RE = re.compile(r"BATCH-(\d+)", re.IGNORECASE)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_source_rows() -> list[dict[str, str]]:
    with SOURCE_CSV.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def normalize(value: Any) -> str:
    return "" if value is None else str(value).strip()


def resolve_workbook_dir(workbook_dir: Path | str | None = None) -> Path:
    if workbook_dir is not None:
        return Path(workbook_dir)
    env_dir = os.environ.get("SHAKTI_PHASE3_WORKBOOK_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    return DEFAULT_WORKBOOK_DIR


def provenance_for_workbook(workbook_name: str) -> str:
    m = _BATCH_NUM_RE.search(workbook_name)
    if not m:
        raise ValueError(f"Cannot determine batch number from workbook name: {workbook_name}")
    batch_num = int(m.group(1))
    if 1 <= batch_num <= 3:
        return "USER_SUBMITTED"
    if 4 <= batch_num <= 22:
        return "USER_APPROVED_ASSISTANT_SUGGESTIONS"
    raise ValueError(f"Unexpected batch number {batch_num} in {workbook_name}")


def get_quarantine_info(qid: str) -> tuple[str, str] | None:
    for base, info in QUARANTINED_QUERY_ISSUES.items():
        if qid == base or qid.startswith(f"{base}-"):
            return info
    return None


def consolidation(workbook_dir: Path | str | None = None) -> dict[str, Any]:
    wb_dir = resolve_workbook_dir(workbook_dir)
    if not wb_dir.exists():
        raise FileNotFoundError(
            f"Workbook directory not found: {wb_dir}. "
            "Pass workbook_dir or set SHAKTI_PHASE3_WORKBOOK_DIR."
        )

    source_rows = load_source_rows()
    source_pairs = {(row["query_id"], row["chunk_id"]) for row in source_rows}
    source_by_pair = {(row["query_id"], row["chunk_id"]): row for row in source_rows}

    workbook_files = sorted(wb_dir.glob("BATCH-*_annotation_progress_pairs_*.xlsx"))
    if len(workbook_files) != 22:
        raise RuntimeError(f"Expected 22 annotation workbooks in {wb_dir}, found {len(workbook_files)}")

    reviewed_rows: list[dict[str, Any]] = []
    malformed: list[dict[str, Any]] = []
    duplicate_pairs: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    workbook_manifest: list[dict[str, Any]] = []
    provenance_counts: Counter[str] = Counter()
    review_status_counts: Counter[str] = Counter()
    grade_counts: Counter[str] = Counter()
    quarantined_counts: Counter[str] = Counter()

    src_csv_hash = sha256(SOURCE_CSV)
    src_xlsx_hash = sha256(PHASE3_DIR / "pre_annotation" / "qrels_static_annotation_template.xlsx")

    for workbook_path in workbook_files:
        workbook = load_workbook(workbook_path, read_only=True, data_only=False)
        if "Annotation" not in workbook.sheetnames:
            malformed.append({"workbook": workbook_path.name, "type": "MISSING_ANNOTATION_SHEET"})
            continue
        sheet = workbook["Annotation"]
        headers = [normalize(cell.value) for cell in next(sheet.iter_rows(min_row=1, max_row=1))]
        missing = [field for field in REQUIRED_FIELDS if field not in headers]
        if missing:
            malformed.append(
                {"workbook": workbook_path.name, "type": "MISSING_COLUMNS", "fields": missing}
            )
            continue

        batch_provenance = provenance_for_workbook(workbook_path.name)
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
            if status not in ALLOWED_REVIEW_STATUSES:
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

            qid = pair[0]
            quarantine_info = get_quarantine_info(qid)
            is_eligible = quarantine_info is None and status != "REJECTED"
            quarantine_reason = quarantine_info[0] if quarantine_info else ""
            if not is_eligible:
                quarantined_counts[quarantine_reason or status] += 1

            provenance_counts[batch_provenance] += 1
            review_status_counts[status] += 1
            grade_counts[grade] += 1

            reviewed = {field: row[field] for field in REQUIRED_FIELDS}
            reviewed["evaluation_track"] = source.get("evaluation_track", "")
            reviewed["retrieval_audit_status"] = source.get("retrieval_audit_status", "")
            reviewed["provenance"] = batch_provenance
            reviewed["evaluation_eligible"] = "TRUE" if is_eligible else "FALSE"
            reviewed["quarantine_reason"] = quarantine_reason
            reviewed["source_workbook"] = workbook_path.name
            reviewed["source_row"] = row_count + 1
            reviewed["source_csv_sha256"] = src_csv_hash
            reviewed["source_xlsx_sha256"] = src_xlsx_hash
            reviewed_rows.append(reviewed)

        workbook_manifest.append(
            {
                "workbook": workbook_path.name,
                "sha256": sha256(workbook_path),
                "row_count": row_count,
                "provenance": batch_provenance,
                "annotation_sheet_present": True,
                "instructions_sheet_present": "Instructions" in workbook.sheetnames,
            }
        )

    missing_pairs = sorted(source_pairs - seen)
    unresolved_query_issues = []
    source_qids = sorted({row["query_id"] for row in source_rows})
    for qid in source_qids:
        q_info = get_quarantine_info(qid)
        if q_info is not None:
            unresolved_query_issues.append({"query_id": qid, "issue": q_info[0], "action": q_info[1]})

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    fields = REQUIRED_FIELDS + [
        "evaluation_track",
        "retrieval_audit_status",
        "provenance",
        "evaluation_eligible",
        "quarantine_reason",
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
    with unresolved_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["query_id", "issue", "action"])
        writer.writeheader()
        writer.writerows(unresolved_query_issues)

    consolidation_report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_csv_sha256": src_csv_hash,
        "source_xlsx_sha256": src_xlsx_hash,
        "workbook_count": len(workbook_files),
        "workbook_manifest": workbook_manifest,
        "source_pair_count": len(source_pairs),
        "reviewed_pair_count": len(reviewed_rows),
        "eligible_pair_count": sum(1 for r in reviewed_rows if r["evaluation_eligible"] == "TRUE"),
        "quarantined_pair_count": sum(1 for r in reviewed_rows if r["evaluation_eligible"] == "FALSE"),
        "quarantined_counts": dict(sorted(quarantined_counts.items())),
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

    passed = (
        len(source_pairs) == 1156
        and len(reviewed_rows) == 1156
        and len(duplicate_pairs) == 0
        and len(missing_pairs) == 0
        and len(malformed) == 0
    )
    validation_report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "passed": passed,
        "source_pair_count": len(source_pairs),
        "reviewed_pair_count": len(reviewed_rows),
        "eligible_pair_count": consolidation_report["eligible_pair_count"],
        "quarantined_pair_count": consolidation_report["quarantined_pair_count"],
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
            "csv": src_csv_hash,
            "xlsx": src_xlsx_hash,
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
        "quarantined_counts": dict(sorted(quarantined_counts.items())),
        "source_workbooks": workbook_manifest,
    }
    (OUTPUT_DIR / "annotation_provenance_report.json").write_text(
        json.dumps(provenance_report, ensure_ascii=False, sort_keys=True, indent=2),
        encoding="utf-8",
    )

    frozen_manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_csv_sha256": src_csv_hash,
        "source_xlsx_sha256": src_xlsx_hash,
        "reviewed_csv_sha256": sha256(reviewed_csv),
        "reviewed_pair_count": len(reviewed_rows),
        "eligible_pair_count": consolidation_report["eligible_pair_count"],
        "quarantined_pair_count": consolidation_report["quarantined_pair_count"],
        "status": "FROZEN_VALIDATED" if passed else "FROZEN_VALIDATION_FAILED",
    }
    (OUTPUT_DIR / "frozen_qrels_manifest.json").write_text(
        json.dumps(frozen_manifest, ensure_ascii=False, sort_keys=True, indent=2),
        encoding="utf-8",
    )
    return {
        "reviewed_pair_count": len(reviewed_rows),
        "eligible_pair_count": consolidation_report["eligible_pair_count"],
        "quarantined_pair_count": consolidation_report["quarantined_pair_count"],
        "missing_pair_count": len(missing_pairs),
        "duplicate_pair_count": len(duplicate_pairs),
        "malformed_record_count": len(malformed),
        "validation_passed": passed,
        "output_dir": str(OUTPUT_DIR),
    }


if __name__ == "__main__":
    print(json.dumps(consolidation(), ensure_ascii=False, indent=2))
