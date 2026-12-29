"""Owner-authorised bulk adjudication and validation for Shakti ML Phase 1.

Never modifies the original raw candidate CSV.
Records explicit OWNER_BULK_ATTESTATION metadata — does NOT fabricate row-by-row review.
"""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from ml.src.intent.constants import (
    ALLOWED_LANGUAGES,
    CANONICAL_INTENTS,
    CONTEXT_REQUIRED_INTENTS,
    PROCESSED_DIR,
    RAW_DATASET_PATH,
)
from ml.src.intent.preprocessing import normalize_for_dedupe
from ml.src.intent.validate_dataset import find_near_duplicate_pairs

ADJUDICATED_CSV_PATH = PROCESSED_DIR / "shakti_phase1_adjudicated_2026-12-29.csv"
ADJUDICATION_REPORT_JSON = PROCESSED_DIR / "adjudicated_validation_report.json"
ADJUDICATION_REPORT_MD = PROCESSED_DIR / "adjudicated_validation_report.md"

REVIEWER = "Product Owner"
REVIEW_METHOD = "OWNER_BULK_ATTESTATION"
REVIEW_DECISION = "APPROVED"
REVIEW_BASIS = "Explicit Product Owner bulk approval for Shakti ML Phase 1"
REVIEW_NOTE = (
    "Approved through Product Owner bulk adjudication. "
    "This is an explicit owner-level approval, not an independent row-by-row review."
)
ANNOTATION_STATUS_APPROVED = "OWNER_BULK_APPROVED"
READINESS_APPROVED = "APPROVED_OWNER_BULK_ATTESTATION"

ADJUDICATION_COLUMNS = [
    "adjudication_reviewer",
    "adjudication_method",
    "adjudication_basis",
    "adjudication_timestamp_utc",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def create_adjudicated_dataset(
    raw_path: Path = RAW_DATASET_PATH,
    output_path: Path = ADJUDICATED_CSV_PATH,
) -> tuple[Path, str, str]:
    """Create a separate adjudicated dataset from the untouched raw CSV."""
    ts = datetime.now(timezone.utc).isoformat()
    raw_hash = sha256_file(raw_path)

    with open(raw_path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        raw_cols = list(reader.fieldnames or [])
        rows = list(reader)

    out_cols = list(raw_cols) + [c for c in ADJUDICATION_COLUMNS if c not in raw_cols]
    out_rows: list[dict[str, str]] = []
    for r in rows:
        out_r = dict(r)
        # Preserve all provenance fields; update ONLY review/readiness fields
        out_r["annotation_status"] = ANNOTATION_STATUS_APPROVED
        out_r["human_review_decision"] = REVIEW_DECISION
        out_r["human_review_notes"] = REVIEW_NOTE
        out_r["candidate_readiness"] = READINESS_APPROVED
        out_r["adjudication_reviewer"] = REVIEWER
        out_r["adjudication_method"] = REVIEW_METHOD
        out_r["adjudication_basis"] = REVIEW_BASIS
        out_r["adjudication_timestamp_utc"] = ts
        out_rows.append(out_r)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=out_cols)
        writer.writeheader()
        writer.writerows(out_rows)

    # Verify raw file unchanged
    assert sha256_file(raw_path) == raw_hash, "Raw file hash changed!"
    return output_path, ts, sha256_file(output_path)


def validate_adjudicated_dataset(
    csv_path: Path = ADJUDICATED_CSV_PATH,
    raw_path: Path = RAW_DATASET_PATH,
) -> dict[str, Any]:
    """Validate schema, labels, languages, context, duplicates, and bulk-adjudication metadata."""
    with open(csv_path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        cols = list(reader.fieldnames or [])
        rows = list(reader)

    errors: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []

    sample_ids = [r.get("sample_id", "") for r in rows]
    if len(sample_ids) != len(set(sample_ids)):
        errors.append({"type": "DUPLICATE_SAMPLE_ID", "detail": "sample_id values are not unique"})

    for r in rows:
        sid = r.get("sample_id", "")
        iid = (r.get("intent_id") or "").strip()
        ilbl = (r.get("intent_label") or "").strip()
        lang = (r.get("language") or "").strip()
        if CANONICAL_INTENTS.get(iid) != ilbl:
            errors.append({"type": "INVALID_INTENT", "sample_id": sid, "detail": f"{iid}:{ilbl}"})
        if lang not in ALLOWED_LANGUAGES:
            errors.append({"type": "INVALID_LANGUAGE", "sample_id": sid, "detail": lang})
        if not (r.get("text_original") or "").strip():
            errors.append({"type": "EMPTY_TEXT", "sample_id": sid, "detail": "text_original empty"})
        if iid in CONTEXT_REQUIRED_INTENTS and (
            not (r.get("context_text") or "").strip()
            or not (r.get("conversation_id") or "").strip()
            or not (r.get("turn_id") or "").strip()
        ):
            errors.append({"type": "MISSING_CONTEXT", "sample_id": sid, "detail": iid})

        # Adjudication metadata consistency
        if (
            r.get("annotation_status") != ANNOTATION_STATUS_APPROVED
            or r.get("human_review_decision") != REVIEW_DECISION
            or r.get("candidate_readiness") != READINESS_APPROVED
            or r.get("adjudication_reviewer") != REVIEWER
            or r.get("adjudication_method") != REVIEW_METHOD
            or r.get("adjudication_basis") != REVIEW_BASIS
            or not (r.get("adjudication_timestamp_utc") or "").strip()
        ):
            errors.append({"type": "ADJUDICATION_METADATA_MISMATCH", "sample_id": sid, "detail": "incomplete"})

        # Ensure source_type was NOT falsified as human-created
        if r.get("source_type") != "LLM_GENERATED_UNREVIEWED":
            errors.append({"type": "SOURCE_TYPE_ALTERED", "sample_id": sid, "detail": r.get("source_type", "")})

    # Duplicates & near-duplicates (warnings, kept intact for group-aware splitting)
    nd_pairs = find_near_duplicate_pairs(rows, threshold=0.90)
    if nd_pairs:
        warnings.append(
            {
                "type": "NEAR_DUPLICATE_PAIRS_RETAINED",
                "detail": f"{len(nd_pairs)} near-duplicate pairs (>=90% similarity) retained and grouped during split.",
            }
        )

    text_groups: dict[tuple[str, str], list[str]] = {}
    for r in rows:
        k = (normalize_for_dedupe(r.get("text_original")), r.get("language", ""))
        text_groups.setdefault(k, []).append(r["sample_id"])
    repeated_text_groups = {k: v for k, v in text_groups.items() if len(v) > 1}
    if repeated_text_groups:
        warnings.append(
            {
                "type": "REPEATED_TARGET_TEXT_GROUPS",
                "detail": f"{len(repeated_text_groups)} groups share identical target text across contexts; grouped during split.",
            }
        )

    report = {
        "validated_at_utc": datetime.now(timezone.utc).isoformat(),
        "adjudicated_csv": str(csv_path),
        "adjudicated_sha256": sha256_file(csv_path),
        "raw_csv": str(raw_path),
        "raw_sha256": sha256_file(raw_path),
        "total_records": len(rows),
        "column_count": len(cols),
        "unique_sample_ids": len(set(sample_ids)),
        "intent_counts": dict(sorted(Counter(f"{r['intent_id']}:{r['intent_label']}" for r in rows).items())),
        "language_counts": dict(sorted(Counter(r["language"] for r in rows).items())),
        "provider_counts": dict(sorted(Counter(r["source_provider"] for r in rows).items())),
        "adjudication_verified_count": sum(
            1
            for r in rows
            if r.get("human_review_decision") == REVIEW_DECISION
            and r.get("adjudication_method") == REVIEW_METHOD
            and r.get("adjudication_reviewer") == REVIEWER
        ),
        "near_duplicate_pair_count": len(nd_pairs),
        "repeated_target_text_group_count": len(repeated_text_groups),
        "error_count": len(errors),
        "errors": errors,
        "warning_count": len(warnings),
        "warnings": warnings,
        "validation_passed": len(errors) == 0 and len(rows) == 691,
    }
    return report


def write_reports(report: dict[str, Any]) -> tuple[Path, Path]:
    ADJUDICATION_REPORT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# Shakti Phase 1 — Adjudicated Dataset Validation Report",
        "",
        f"- **Validated (UTC):** `{report['validated_at_utc']}`",
        f"- **Adjudicated CSV:** `{report['adjudicated_csv']}`",
        f"- **Adjudicated SHA-256:** `{report['adjudicated_sha256']}`",
        f"- **Raw CSV SHA-256 (unchanged):** `{report['raw_sha256']}`",
        f"- **Total Records:** `{report['total_records']}` (`{report['unique_sample_ids']}` unique `sample_id`s)",
        f"- **Bulk Adjudication Verified:** `{report['adjudication_verified_count']}/{report['total_records']}` (`{REVIEW_METHOD}` by `{REVIEWER}`)",
        f"- **Validation Passed:** `{report['validation_passed']}` (`{report['error_count']}` errors, `{report['warning_count']}` warnings)",
        "",
        "> **Disclosure:** Approved via Product Owner bulk attestation — **not** independent row-by-row review. Original `source_type` (`LLM_GENERATED_UNREVIEWED`) is preserved to reflect synthetic origin.",
        "",
        "## Warnings",
    ]
    for w in report["warnings"]:
        lines.append(f"- **{w['type']}:** {w['detail']}")
    lines += [
        "",
        "## Distributions",
        f"- **Languages:** `{report['language_counts']}`",
        f"- **Providers:** `{report['provider_counts']}`",
        f"- **Intents:** `{report['intent_counts']}`",
        "",
    ]
    ADJUDICATION_REPORT_MD.write_text("\n".join(lines), encoding="utf-8")
    return ADJUDICATION_REPORT_JSON, ADJUDICATION_REPORT_MD


if __name__ == "__main__":
    out_csv, ts, h = create_adjudicated_dataset()
    rep = validate_adjudicated_dataset(out_csv)
    jp, mp = write_reports(rep)
    print(f"Adjudicated CSV: {out_csv} (ts={ts}, sha256={h[:12]}...)")
    print(f"Validation passed={rep['validation_passed']} errors={rep['error_count']} warnings={rep['warning_count']}")
    print(f"Verified bulk adjudication: {rep['adjudication_verified_count']}/{rep['total_records']}")
