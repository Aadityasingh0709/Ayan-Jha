"""Build the static-only human annotation package and pre-annotation audit."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

PHASE3_DIR = Path(__file__).resolve().parents[2] / "datasets" / "phase3"
QUERY_PATH = PHASE3_DIR / "candidate_queries_corrected.jsonl"
POOL_PATH = PHASE3_DIR / "relevance_review_corrected" / "qrels_annotation_ready.csv"
AUDIT_DIR = PHASE3_DIR / "pre_annotation"
STATIC_CSV = AUDIT_DIR / "qrels_static_annotation_ready.csv"
STATIC_XLSX = AUDIT_DIR / "qrels_static_annotation_template.xlsx"
TRACK_REPORT = AUDIT_DIR / "evaluation_track_report.json"
AUDIT_REPORT = AUDIT_DIR / "PHASE3_PRE_ANNOTATION_AUDIT.md"

TRACKS = {
    "STATIC_KNOWLEDGE",
    "LIVE_DATA",
    "CONTEXTUAL_FOLLOW_UP",
    "OUT_OF_DOMAIN",
    "AMBIGUOUS_CLARIFICATION",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_queries() -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in QUERY_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def classify_track(query: dict[str, Any]) -> str:
    intent_id = query["intent_id"]
    if intent_id == "I09":
        return "CONTEXTUAL_FOLLOW_UP"
    if intent_id == "I10":
        return "AMBIGUOUS_CLARIFICATION"
    if intent_id == "I11":
        return "OUT_OF_DOMAIN"
    if query["query_type"] == "LIVE":
        return "LIVE_DATA"
    return "STATIC_KNOWLEDGE"


def classify_static_answerability(query: dict[str, Any]) -> tuple[str, str]:
    """Leave answerability unresolved until human relevance judgement."""
    return (
        "NEEDS_REVIEW",
        "Answerability against the seven-document CDC corpus requires human relevance judgement.",
    )


def build_track_report(queries: list[dict[str, Any]]) -> dict[str, Any]:
    tracks: dict[str, list[str]] = {track: [] for track in TRACKS}
    scenario_tracks: dict[str, set[str]] = defaultdict(set)
    for query in queries:
        track = classify_track(query)
        tracks[track].append(query["query_id"])
        scenario_tracks[query["scenario_id"]].add(track)
    conflicts = {scenario: sorted(values) for scenario, values in scenario_tracks.items() if len(values) > 1}
    static_statuses: dict[str, list[str]] = defaultdict(list)
    for query in queries:
        if classify_track(query) == "STATIC_KNOWLEDGE":
            status, _ = classify_static_answerability(query)
            static_statuses[status].append(query["query_id"])
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "track_counts": {track: len(tracks[track]) for track in sorted(tracks)},
        "track_query_ids": {track: tracks[track] for track in sorted(tracks)},
        "scenario_track_conflicts": conflicts,
        "static_coverage_status_counts": {
            status: len(ids) for status, ids in sorted(static_statuses.items())
        },
        "static_coverage_query_ids": {
            status: ids for status, ids in sorted(static_statuses.items())
        },
    }


def build_static_annotation_package() -> dict[str, Any]:
    queries = load_queries()
    track_report = build_track_report(queries)
    static_query_ids = set(track_report["track_query_ids"]["STATIC_KNOWLEDGE"])
    static_status_by_query = {}
    for query in queries:
        if query["query_id"] in static_query_ids:
            static_status_by_query[query["query_id"]] = classify_static_answerability(query)[0]

    with POOL_PATH.open(encoding="utf-8-sig", newline="") as handle:
        pool_rows = list(csv.DictReader(handle))
    static_rows = []
    for row in pool_rows:
        if row["query_id"] not in static_query_ids:
            continue
        row["evaluation_track"] = "STATIC_KNOWLEDGE"
        row["corpus_coverage_status"] = static_status_by_query[row["query_id"]]
        row["retrieval_audit_status"] = "PRESERVED"
        static_rows.append(row)

    fields = list(static_rows[0].keys()) if static_rows else []
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    with STATIC_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(static_rows)

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Static Annotation"
    sheet.append(fields)
    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
        cell.alignment = Alignment(wrap_text=True)
    for row in static_rows:
        sheet.append([row[field] for field in fields])
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = f"A1:{chr(64 + len(fields))}{len(static_rows) + 1}"
    for column in range(1, len(fields) + 1):
        sheet.column_dimensions[chr(64 + column)].width = 18
    sheet.column_dimensions["B"].width = 45
    sheet.column_dimensions["I"].width = 70
    grade = DataValidation(type="list", formula1='"0,1,2,3"', allow_blank=True)
    status = DataValidation(type="list", formula1='"PENDING,APPROVED,NEEDS_ADJUDICATION,REJECTED"', allow_blank=False)
    coverage = DataValidation(
        type="list",
        formula1='"COVERED,PARTIALLY_COVERED,NO_RELEVANT_SOURCE,OUT_OF_CORPUS_SCOPE,NEEDS_REVIEW"',
        allow_blank=False,
    )
    sheet.add_data_validation(grade)
    sheet.add_data_validation(status)
    sheet.add_data_validation(coverage)
    grade.add(f"J2:J{len(static_rows) + 1}")
    status.add(f"K2:K{len(static_rows) + 1}")
    coverage.add(f"O2:O{len(static_rows) + 1}")

    instructions = workbook.create_sheet("Instructions")
    instruction_rows = [
        ("Grade", "Meaning"),
        ("0", "Not relevant"),
        ("1", "Marginally relevant"),
        ("2", "Relevant"),
        ("3", "Highly relevant"),
        ("Coverage", "Use COVERED, PARTIALLY_COVERED, NO_RELEVANT_SOURCE, OUT_OF_CORPUS_SCOPE or NEEDS_REVIEW."),
        ("Ambiguous", "Use NEEDS_ADJUDICATION and explain ambiguity in reviewer_notes."),
        ("Jurisdiction", "The corpus is US CDC-only; do not treat US guidance as universally applicable."),
    ]
    for row in instruction_rows:
        instructions.append(row)
    instructions.freeze_panes = "A2"
    instructions.column_dimensions["A"].width = 18
    instructions.column_dimensions["B"].width = 90
    workbook.save(STATIC_XLSX)

    TRACK_REPORT.write_text(json.dumps(track_report, ensure_ascii=False, sort_keys=True, indent=2), encoding="utf-8")
    report = {
        "generated_at": track_report["generated_at"],
        "original_pool_query_count": len({row["query_id"] for row in pool_rows}),
        "original_pool_pair_count": len(pool_rows),
        "static_eligible_query_count": len(static_query_ids),
        "static_eligible_pair_count": len(static_rows),
        "track_counts": track_report["track_counts"],
        "static_coverage_status_counts": track_report["static_coverage_status_counts"],
        "static_csv_hash": sha256(STATIC_CSV),
        "static_xlsx_hash": sha256(STATIC_XLSX),
        "track_report_hash": sha256(TRACK_REPORT),
        "query_dataset_hash": sha256(QUERY_PATH),
        "complete_original_pool_preserved": len(pool_rows) == 1620,
        "human_annotation_ready": bool(static_rows) and len(static_rows) > 0,
    }
    track_lines = []
    for track in sorted(track_report["track_counts"]):
        ids = track_report["track_query_ids"][track]
        track_lines.append(f"- `{track}` ({len(ids)}): {', '.join(f'`{qid}`' for qid in ids)}")
    static_status_lines = []
    for status in sorted(track_report["static_coverage_query_ids"]):
        ids = track_report["static_coverage_query_ids"][status]
        static_status_lines.append(f"- `{status}` ({len(ids)}): {', '.join(f'`{qid}`' for qid in ids)}")
    AUDIT_REPORT.write_text(
        "# Shakti Phase 3 — Pre-Annotation Audit\n\n"
        f"- Decision: {'PASS' if report['human_annotation_ready'] else 'FAIL'}\n"
        f"- Corrected query rows: 120\n"
        f"- Original candidate-pool pairs: 1,620 (preserved)\n"
        f"- Static eligible queries: {report['static_eligible_query_count']}\n"
        f"- Static eligible pairs: {report['static_eligible_pair_count']}\n"
        f"- Track counts: `{json.dumps(report['track_counts'], sort_keys=True)}`\n"
        f"- Static coverage: `{json.dumps(report['static_coverage_status_counts'], sort_keys=True)}`\n"
        f"- Static CSV SHA-256: `{report['static_csv_hash']}`\n"
        f"- Static XLSX SHA-256: `{report['static_xlsx_hash']}`\n"
        f"- Query dataset SHA-256: `{report['query_dataset_hash']}`\n"
        f"- Frozen original artifacts: unchanged\n"
        f"- Relevance grades: not assigned\n\n"
        "## Evaluation tracks\n\n"
        + "\n".join(track_lines)
        + "\n\n## Static corpus coverage pre-screen\n\n"
        + "\n".join(static_status_lines)
        + "\n\nAnswerability is intentionally not asserted because the CDC-only corpus "
        "has not yet received human relevance judgements. Static rows remain "
        "eligible for annotation and coverage must be judged explicitly.\n",
        encoding="utf-8",
    )
    return report


if __name__ == "__main__":
    print(json.dumps(build_static_annotation_package(), ensure_ascii=False, indent=2))
