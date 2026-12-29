"""Apply Product Owner bulk attestation to a separate Phase 2 reviewed dataset."""

from __future__ import annotations

import csv
import hashlib
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

PHASE2_DIR = Path(__file__).resolve().parents[2] / "datasets" / "phase2"
CANDIDATE_PATH = PHASE2_DIR / "shakti_phase2_annotation_ready_candidates.csv"
REVIEWED_PATH = PHASE2_DIR / "shakti_phase2_reviewed_candidates.csv"
AUDIT_PATH = PHASE2_DIR / "shakti_phase2_bulk_attestation_audit.json"

REVIEWER = "Product Owner"
REVIEW_METHOD = "OWNER_BULK_ATTESTATION"
REVIEW_NOTE = (
    "Explicit Product Owner bulk approval of all 967 Phase 2 entity annotation decisions. "
    "This is a bulk attestation, not independent row-by-row human verification."
)
APPROVAL_SCOPE = "ALL_967_PHASE2_ANNOTATIONS"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def create_bulk_attestation() -> dict:
    candidate_hash_before = sha256(CANDIDATE_PATH)
    timestamp = datetime.now(timezone.utc).isoformat()
    approval_id = f"PH2-{uuid.uuid4()}"

    with CANDIDATE_PATH.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        source_columns = list(reader.fieldnames or [])
        rows = list(reader)

    if len(rows) != 967:
        raise RuntimeError(f"Expected 967 Phase 2 records, found {len(rows)}")

    added_columns = [
        "reviewer",
        "review_method",
        "review_note",
        "review_timestamp",
        "approval_scope",
        "bulk_approval_id",
    ]
    output_columns = source_columns + [column for column in added_columns if column not in source_columns]

    reviewed_rows = []
    for row in rows:
        reviewed = dict(row)
        reviewed["human_review_decision"] = "APPROVED"
        reviewed["review_status"] = "REVIEWED"
        reviewed["reviewer"] = REVIEWER
        reviewed["review_method"] = REVIEW_METHOD
        reviewed["review_note"] = REVIEW_NOTE
        reviewed["review_timestamp"] = timestamp
        reviewed["approval_scope"] = APPROVAL_SCOPE
        reviewed["bulk_approval_id"] = approval_id
        reviewed_rows.append(reviewed)

    with REVIEWED_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=output_columns)
        writer.writeheader()
        writer.writerows(reviewed_rows)

    candidate_hash_after = sha256(CANDIDATE_PATH)
    if candidate_hash_before != candidate_hash_after:
        raise RuntimeError("The original Phase 2 candidate dataset changed during attestation")

    audit = {
        "approval_id": approval_id,
        "approval_scope": APPROVAL_SCOPE,
        "reviewer": REVIEWER,
        "review_method": REVIEW_METHOD,
        "review_timestamp": timestamp,
        "review_note": REVIEW_NOTE,
        "candidate_dataset": str(CANDIDATE_PATH),
        "candidate_dataset_sha256": candidate_hash_after,
        "reviewed_dataset": str(REVIEWED_PATH),
        "reviewed_dataset_sha256": sha256(REVIEWED_PATH),
        "candidate_record_count": len(rows),
        "reviewed_record_count": len(reviewed_rows),
        "processed_record_count": len(reviewed_rows),
        "omitted_record_count": len(rows) - len(reviewed_rows),
        "all_records_approved": all(row["human_review_decision"] == "APPROVED" for row in reviewed_rows),
        "all_records_linked": all(row["bulk_approval_id"] == approval_id for row in reviewed_rows),
        "candidate_dataset_unchanged": candidate_hash_before == candidate_hash_after,
    }
    AUDIT_PATH.write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
    return audit


if __name__ == "__main__":
    print(json.dumps(create_bulk_attestation(), ensure_ascii=False, indent=2))
