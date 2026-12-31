"""Tests for the Phase 3 pre-annotation audit and static-only package."""

from __future__ import annotations

import csv
import json
from pathlib import Path

from openpyxl import load_workbook

PHASE3_DIR = Path(__file__).resolve().parents[1] / "datasets" / "phase3"
PRE = PHASE3_DIR / "pre_annotation"
CORRECTED = PHASE3_DIR / "candidate_queries_corrected.jsonl"


def test_track_counts_and_query_ids_are_derived() -> None:
    report = json.loads((PRE / "evaluation_track_report.json").read_text(encoding="utf-8"))
    assert report["track_counts"] == {
        "AMBIGUOUS_CLARIFICATION": 3,
        "CONTEXTUAL_FOLLOW_UP": 3,
        "LIVE_DATA": 24,
        "OUT_OF_DOMAIN": 3,
        "STATIC_KNOWLEDGE": 87,
    }
    assert report["scenario_track_conflicts"] == {}
    assert sum(report["track_counts"].values()) == 120


def test_static_csv_and_xlsx_match() -> None:
    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        csv_rows = list(csv.DictReader(handle))
    workbook = load_workbook(PRE / "qrels_static_annotation_template.xlsx", read_only=True)
    sheet = workbook["Static Annotation"]
    headers = [cell.value for cell in next(sheet.iter_rows(min_row=1, max_row=1))]
    xlsx_rows = []
    for values in sheet.iter_rows(min_row=2, values_only=True):
        xlsx_rows.append(dict(zip(headers, values)))
    assert len(csv_rows) == len(xlsx_rows) == 1156
    assert csv_rows[0]["query_id"] == xlsx_rows[0]["query_id"]
    assert csv_rows[-1]["chunk_id"] == xlsx_rows[-1]["chunk_id"]
    assert all(row["evaluation_track"] == "STATIC_KNOWLEDGE" for row in csv_rows)
    assert all(row["review_status"] == "PENDING" for row in csv_rows)
    assert all(row["relevance_grade"] == "" for row in csv_rows)


def test_original_pool_is_preserved_and_static_pairs_are_unique() -> None:
    original = (PHASE3_DIR / "relevance_review_corrected" / "qrels_annotation_ready.csv")
    with original.open(encoding="utf-8-sig", newline="") as handle:
        original_rows = list(csv.DictReader(handle))
    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        static_rows = list(csv.DictReader(handle))
    assert len(original_rows) == 1620
    assert len(static_rows) == 1156
    assert len({(row["query_id"], row["chunk_id"]) for row in static_rows}) == 1156
    assert all(
        (row["query_id"], row["chunk_id"]) in {(r["query_id"], r["chunk_id"]) for r in original_rows}
        for row in static_rows
    )


def test_audit_decision_and_artifact_hashes_are_recorded() -> None:
    audit_text = (PRE / "PHASE3_PRE_ANNOTATION_AUDIT.md").read_text(encoding="utf-8")
    assert "Decision: PASS" in audit_text
    assert "Static CSV SHA-256" in audit_text
    assert "Static XLSX SHA-256" in audit_text


def test_calibration_decision_is_separate_and_does_not_modify_qrels() -> None:
    calibration = json.loads(
        (PHASE3_DIR / "calibration" / "calibration_decisions.json").read_text(encoding="utf-8")
    )
    assert calibration[0]["scenario"] == "001"
    assert calibration[0]["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
    assert calibration[0]["candidate_a_suggested_grade"] == 3
    assert calibration[0]["candidate_b_suggested_grade"] == 2
    assert calibration[0]["candidate_c_suggested_grade"] == 1
    assert calibration[0]["candidate_d_suggested_grade"] == 0
    assert calibration[0]["counts_as_completed_relevance_annotation"] is False
    assert calibration[0]["qrels_rows_modified"] is False

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_002_calibration_decision_matches_qrels_candidates() -> None:
    decision_path = PHASE3_DIR / "calibration" / "SCENARIO_002_CALIBRATION_DECISION.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    assert decision["scenario_number"] == 2
    assert decision["decision"] == "USER_APPROVED_SUGGESTED_GRADES_FOR_CALIBRATION"
    assert len(decision["approved_candidates"]) == 39

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    pool_pairs = {(row["query_id"], row["chunk_id"]) for row in rows}
    decision_pairs = {
        (candidate["query_id"], candidate["chunk_id"])
        for candidate in decision["approved_candidates"]
    }
    assert decision_pairs <= pool_pairs
    assert all(candidate["user_approved_suggested_grade"] is True for candidate in decision["approved_candidates"])
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_003_calibration_decision_matches_qrels_candidates() -> None:
    decision_path = PHASE3_DIR / "calibration" / "SCENARIO_003_CALIBRATION_DECISION.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    assert decision["scenario_id"] == "003"
    assert decision["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
    assert decision["candidate_pair_count"] == 39
    assert decision["language_counts"] == {"EN": 16, "HI": 10, "HINGLISH": 13}
    assert decision["grade_counts"] == {"0": 8, "1": 18, "2": 11, "3": 2}

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    pool_pairs = {(row["query_id"], row["chunk_id"]) for row in rows}
    decision_query_ids = {candidate["query_id"] for candidate in decision["candidate_pairs"]}
    assert decision_query_ids <= {row["query_id"] for row in rows}
    assert all(candidate["qrels_updated"] is False for candidate in decision["candidate_pairs"])
    assert all(candidate["human_annotation_recorded"] is False for candidate in decision["candidate_pairs"])
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_004_calibration_decision_matches_qrels_candidates() -> None:
    decision_path = PHASE3_DIR / "calibration" / "SCENARIO_004_CALIBRATION_DECISION.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    assert decision["scenario_number"] == 4
    assert decision["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
    assert decision["candidate_pair_count"] == 37
    assert decision["language_counts"] == {"EN": 14, "HI": 10, "HINGLISH": 13}
    assert decision["grade_counts"] == {"0": 3, "1": 4, "2": 12, "3": 18}
    assert decision["qrels_mutation_performed"] is False

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    scenario_rows = [row for row in rows if row["query_id"].startswith("P3Q-CORR-004-")]
    assert len(scenario_rows) == 37
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_005_calibration_decision_matches_qrels_candidates() -> None:
    decision_path = PHASE3_DIR / "calibration" / "SCENARIO_005_CALIBRATION_DECISION.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    assert decision["scenario_number"] == 5
    assert decision["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
    assert decision["approved_candidate_pair_count"] == 39
    assert decision["language_counts"] == {"EN": 13, "HI": 10, "HINGLISH": 16}
    assert decision["grade_counts"] == {"0": 1, "1": 8, "2": 19, "3": 11}
    assert decision["qrels_policy"]["qrels_modified"] is False

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    scenario_rows = [row for row in rows if row["query_id"].startswith("P3Q-CORR-005-")]
    assert len(scenario_rows) == 39
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_006_calibration_decision_matches_qrels_candidates() -> None:
    decision_path = PHASE3_DIR / "calibration" / "SCENARIO_006_CALIBRATION_DECISION.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    assert decision["scenario_number"] == 6
    assert decision["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
    assert decision["candidate_pair_count"] == 41
    assert decision["language_counts"] == {"EN": 15, "HI": 10, "HINGLISH": 16}
    assert decision["grade_counts"] == {"0": 11, "1": 13, "2": 10, "3": 7}

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    scenario_rows = [row for row in rows if row["query_id"].startswith("P3Q-CORR-006-")]
    assert len(scenario_rows) == 41
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_007_calibration_decision_preserves_reconciliation_flags() -> None:
    decision_path = PHASE3_DIR / "calibration" / "SCENARIO_007_CALIBRATION_DECISION.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    assert decision["scenario_number"] == 7
    assert decision["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
    assert decision["candidate_pair_count"] == 40
    assert decision["language_counts"] == {"EN": 15, "HI": 10, "HINGLISH": 15}
    assert decision["grade_counts_recomputed_from_existing_qrels_pairs"] == {
        "0": 3,
        "1": 16,
        "2": 9,
        "3": 12,
    }

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    scenario_rows = [row for row in rows if row["query_id"].startswith("P3Q-CORR-007-")]
    assert len(scenario_rows) == 40
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_008_calibration_decision_matches_qrels_candidates() -> None:
    decision_path = PHASE3_DIR / "calibration" / "SCENARIO_008_CALIBRATION_DECISION.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    assert decision["scenario_number"] == 8
    assert decision["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
    assert decision["candidate_pair_count"] == 37
    assert decision["language_counts"] == {"EN": 13, "HI": 10, "HINGLISH": 14}
    assert decision["grade_counts_recomputed_from_explicit_candidate_table"] == {
        "0": 1,
        "1": 13,
        "2": 11,
        "3": 12,
    }

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    scenario_rows = [row for row in rows if row["query_id"].startswith("P3Q-CORR-008-")]
    assert len(scenario_rows) == 37
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_009_calibration_decision_matches_qrels_candidates() -> None:
    decision_path = PHASE3_DIR / "calibration" / "SCENARIO_009_CALIBRATION_DECISION.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    assert decision["scenario_number"] == 9
    assert decision["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
    assert decision["candidate_pair_count"] == 39
    assert decision["language_counts"] == {"EN": 14, "HI": 10, "HINGLISH": 15}
    assert decision["grade_counts_recomputed_from_explicit_candidate_table"] == {
        "0": 1,
        "1": 8,
        "2": 15,
        "3": 15,
    }

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    scenario_rows = [row for row in rows if row["query_id"].startswith("P3Q-CORR-009-")]
    assert len(scenario_rows) == 39
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_010_calibration_decision_matches_qrels_candidates() -> None:
    decision_path = PHASE3_DIR / "calibration" / "SCENARIO_010_CALIBRATION_DECISION.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    assert decision["scenario_number"] == 10
    assert decision["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
    assert decision["candidate_pair_count"] == 38
    assert decision["distinct_chunk_count"] == 17
    assert decision["language_counts"] == {"EN": 15, "HI": 10, "HINGLISH": 13}
    assert decision["grade_counts_recomputed_from_explicit_candidate_table"] == {
        "0": 1,
        "1": 7,
        "2": 15,
        "3": 15,
    }

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    scenario_rows = [row for row in rows if row["query_id"].startswith("P3Q-CORR-010-")]
    assert len(scenario_rows) == 38
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_011_calibration_decision_matches_qrels_candidates() -> None:
    decision_path = PHASE3_DIR / "calibration" / "SCENARIO_011_CALIBRATION_DECISION.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    assert decision["scenario_number"] == 11
    assert decision["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
    assert decision["candidate_pair_count"] == 45
    assert decision["distinct_chunk_count"] == 20
    assert decision["language_counts"] == {"EN": 17, "HI": 10, "HINGLISH": 18}
    assert decision["grade_counts_recomputed_from_explicit_candidate_table"] == {
        "1": 7,
        "2": 17,
        "3": 21,
    }

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    scenario_rows = [row for row in rows if row["query_id"].startswith("P3Q-CORR-011-")]
    assert len(scenario_rows) == 45
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_012_calibration_decision_matches_qrels_candidates() -> None:
    decision_path = PHASE3_DIR / "calibration" / "SCENARIO_012_CALIBRATION_DECISION.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    assert decision["scenario_number"] == 12
    assert decision["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
    assert decision["candidate_pair_count"] == 38
    assert decision["distinct_chunk_count"] == 18
    assert decision["language_counts"] == {"EN": 14, "HI": 10, "HINGLISH": 14}
    assert decision["grade_counts_recomputed_from_explicit_candidate_table"] == {
        "1": 1,
        "2": 19,
        "3": 18,
    }

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    scenario_rows = [row for row in rows if row["query_id"].startswith("P3Q-CORR-012-")]
    assert len(scenario_rows) == 38
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_batch_013_014_015_028_is_separate_and_preserved() -> None:
    calibration = json.loads(
        (PHASE3_DIR / "calibration" / "calibration_decisions.json").read_text(encoding="utf-8")
    )
    scenarios = {entry["scenario"]: entry for entry in calibration}
    expected = {
        "013": 46,
        "014": 41,
        "015": 43,
        "028": 43,
    }
    for scenario, candidate_count in expected.items():
        assert scenarios[scenario]["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
        assert scenarios[scenario]["candidate_count"] == candidate_count
        assert scenarios[scenario]["qrels_rows_modified"] is False

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_batch_029_030_031_032_is_separate_and_preserved() -> None:
    calibration = json.loads(
        (PHASE3_DIR / "calibration" / "calibration_decisions.json").read_text(encoding="utf-8")
    )
    scenarios = {entry["scenario"]: entry for entry in calibration}
    expected = {"029": 41, "030": 40, "031": 39, "032": 34}
    for scenario, candidate_count in expected.items():
        assert scenarios[scenario]["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
        assert scenarios[scenario]["candidate_count"] == candidate_count
        assert scenarios[scenario]["qrels_rows_modified"] is False

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_batch_033_034_035_036_is_separate_and_preserved() -> None:
    calibration = json.loads(
        (PHASE3_DIR / "calibration" / "calibration_decisions.json").read_text(encoding="utf-8")
    )
    scenarios = {entry["scenario"]: entry for entry in calibration}
    expected = {"033": 36, "034": 40, "035": 43, "036": 42}
    for scenario, candidate_count in expected.items():
        assert scenarios[scenario]["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
        assert scenarios[scenario]["candidate_count"] == candidate_count
        assert scenarios[scenario]["qrels_rows_modified"] is False

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_batch_037_038_039_040_is_separate_and_preserved() -> None:
    calibration = json.loads(
        (PHASE3_DIR / "calibration" / "calibration_decisions.json").read_text(encoding="utf-8")
    )
    scenarios = {entry["scenario"]: entry for entry in calibration}
    expected = {"037": 39, "038": 38, "039": 41, "040": 38}
    for scenario, candidate_count in expected.items():
        assert scenarios[scenario]["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
        assert scenarios[scenario]["candidate_count"] == candidate_count
        assert scenarios[scenario]["qrels_rows_modified"] is False

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)


def test_scenario_batch_037_038_039_040_is_separate_and_preserved() -> None:
    calibration = json.loads(
        (PHASE3_DIR / "calibration" / "calibration_decisions.json").read_text(encoding="utf-8")
    )
    scenarios = {entry["scenario"]: entry for entry in calibration}
    expected = {"037": 39, "038": 38, "039": 41, "040": 38}
    for scenario, candidate_count in expected.items():
        assert scenarios[scenario]["decision"] == "USER_APPROVED_CALIBRATION_STANDARD"
        assert scenarios[scenario]["candidate_count"] == candidate_count
        assert scenarios[scenario]["qrels_rows_modified"] is False

    with (PRE / "qrels_static_annotation_ready.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert all(row["relevance_grade"] == "" for row in rows)
    assert all(row["review_status"] == "PENDING" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)
    assert all(row["reviewed_at"] == "" for row in rows)
