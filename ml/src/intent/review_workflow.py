"""Work Package B — Review-ready candidate export workflow.

Preserves every raw field unchanged and keeps all human_review_decision values PENDING.
Agent recommendations are strictly separated from human decisions.
"""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

from ml.src.intent.constants import (
    ALLOWED_REVIEW_RECOMMENDATIONS,
    EXPECTED_RAW_COLUMNS,
    PROCESSED_DIR,
    RAW_DATASET_PATH,
)
from ml.src.intent.preprocessing import normalize_for_dedupe
from ml.src.intent.validate_dataset import find_near_duplicate_pairs

ADDED_REVIEW_COLUMNS: list[str] = [
    "agent_review_recommendation",
    "agent_review_reason",
    "agent_suggested_text",
    "agent_suggested_intent_id",
    "agent_suggested_language",
]


def load_pilot_recommendations(pilot_csv_path: Path | None) -> dict[str, dict[str, str]]:
    """Load preliminary agent recommendations from an existing pilot CSV, if available.

    Never promotes agent recommendations into human_review_decision.
    """
    if pilot_csv_path is None or not pilot_csv_path.exists():
        return {}
    recs: dict[str, dict[str, str]] = {}
    with open(pilot_csv_path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            sid = (r.get("sample_id") or "").strip()
            rec = (r.get("agent_review_decision") or "").strip()
            if sid and rec in ALLOWED_REVIEW_RECOMMENDATIONS:
                recs[sid] = {
                    "agent_review_recommendation": rec,
                    "agent_review_reason": r.get("agent_review_reason", ""),
                    "agent_suggested_text": r.get("agent_suggested_text", ""),
                    "agent_suggested_intent_id": r.get("agent_suggested_intent_id", ""),
                    "agent_suggested_language": r.get("agent_suggested_language", ""),
                }
    return recs


def export_review_ready_csv(
    raw_path: Path = RAW_DATASET_PATH,
    output_path: Path | None = None,
    pilot_csv_path: Path | None = None,
) -> Path:
    """Create a review-ready candidate CSV retaining all raw provenance and PENDING decisions."""
    if output_path is None:
        output_path = PROCESSED_DIR / "shakti_phase1_review_ready_candidates.csv"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(raw_path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        raw_cols = list(reader.fieldnames or EXPECTED_RAW_COLUMNS)
        rows = list(reader)

    pilot_recs = load_pilot_recommendations(pilot_csv_path)

    # Flag repeated target texts across contexts & near-duplicate pairs automatically
    text_groups: dict[tuple[str, str], list[str]] = defaultdict(list)
    for r in rows:
        text_groups[(normalize_for_dedupe(r["text_original"]), r["language"])].append(r["sample_id"])
    repeated_text_ids = {sid for ids in text_groups.values() if len(ids) > 1 for sid in ids}

    nd_pairs = find_near_duplicate_pairs(rows, threshold=0.90)
    nd_ids = {p["sample_id_A"] for p in nd_pairs} | {p["sample_id_B"] for p in nd_pairs}

    # Place newly added agent columns cleanly without duplicating existing raw columns
    out_cols = list(raw_cols) + [c for c in ADDED_REVIEW_COLUMNS if c not in raw_cols]

    out_rows: list[dict[str, str]] = []
    for r in rows:
        sid = r["sample_id"]
        out_r = dict(r)
        # Never overwrite human_review_decision from raw file
        if sid in pilot_recs:
            out_r.update(pilot_recs[sid])
        elif sid in nd_ids or int((r.get("near_duplicate_pair_count") or "0").strip() or 0) > 0:
            out_r["agent_review_recommendation"] = "HUMAN_ADJUDICATION"
            out_r["agent_review_reason"] = (
                "Flagged in near-duplicate check (>=90% similarity within intent+language); "
                "human must decide keep/remove."
            )
            out_r["agent_suggested_text"] = ""
            out_r["agent_suggested_intent_id"] = ""
            out_r["agent_suggested_language"] = ""
        elif sid in repeated_text_ids:
            out_r["agent_review_recommendation"] = "HUMAN_ADJUDICATION"
            out_r["agent_review_reason"] = (
                "Target text repeats verbatim across multiple rows/contexts; "
                "keep grouped across splits and adjudicate."
            )
            out_r["agent_suggested_text"] = ""
            out_r["agent_suggested_intent_id"] = ""
            out_r["agent_suggested_language"] = ""
        else:
            out_r["agent_review_recommendation"] = "HUMAN_ADJUDICATION"
            out_r["agent_review_reason"] = (
                "Not yet reviewed by human annotator; remains LLM_GENERATED_UNREVIEWED candidate."
            )
            out_r["agent_suggested_text"] = ""
            out_r["agent_suggested_intent_id"] = ""
            out_r["agent_suggested_language"] = ""
        out_rows.append(out_r)

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=out_cols)
        writer.writeheader()
        writer.writerows(out_rows)

    return output_path


if __name__ == "__main__":
    pilot_candidate = Path(
        r"c:\Users\HP\Downloads\shakti_phase1_pilot_review\Shakti_Phase1_Pilot_180_Review.csv"
    )
    out = export_review_ready_csv(pilot_csv_path=pilot_candidate if pilot_candidate.exists() else None)
    print(f"Exported review-ready CSV: {out}")
    print(f"Pilot CSV used: {pilot_candidate.exists()}")
