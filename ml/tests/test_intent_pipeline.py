"""Automated tests for Shakti Phase 1 — Intent Classification pipeline."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import pytest

from ml.src.intent.constants import (
    ALLOWED_LANGUAGES,
    CANONICAL_INTENTS,
    EXPERIMENT_TAG,
    RAW_DATASET_PATH,
)
from ml.src.intent.predict import IntentPredictor
from ml.src.intent.preprocessing import build_model_input, normalize_text
from ml.src.intent.splitting import create_stratified_group_splits, verify_no_leakage
from ml.src.intent.train_and_eval import run_provisional_experiment
from ml.src.intent.validate_dataset import validate_dataset


def test_raw_dataset_exists_and_validates_structurally() -> None:
    assert RAW_DATASET_PATH.exists()
    rep = validate_dataset(RAW_DATASET_PATH)
    assert rep["row_count"] == 691
    assert rep["column_count"] == 29
    assert rep["unique_sample_ids"] == 691
    assert rep["structural_validation_passed"] is True
    assert set(rep["language_counts"].keys()) == ALLOWED_LANGUAGES
    assert len(rep["intent_counts"]) == 12


def test_canonical_intent_mapping_complete() -> None:
    assert len(CANONICAL_INTENTS) == 12
    assert CANONICAL_INTENTS["I01"] == "CURRENT_WEATHER"
    assert CANONICAL_INTENTS["I09"] == "FOLLOW_UP"
    assert CANONICAL_INTENTS["I10"] == "CLARIFICATION"
    assert CANONICAL_INTENTS["I11"] == "OUT_OF_SCOPE"
    assert CANONICAL_INTENTS["I12"] == "UNKNOWN"


def test_preprocessing_preserves_devanagari_and_roman_scripts() -> None:
    hi = "ज़रा बताना, नागपुर में अभी धूप निकली है या बादल हैं?"
    norm_hi = normalize_text(hi)
    assert "नागपुर" in norm_hi
    assert "धूप" in norm_hi

    hinglish = "Bangalore mein abhi weather kaisa chal raha hai?"
    norm_hg = normalize_text(hinglish)
    assert "bangalore" in norm_hg
    assert "mausam" not in norm_hg  # no destructive translation

    en = "  What's   the WEATHER in Kochi?? "
    assert normalize_text(en) == "what's the weather in kochi??"


def test_empty_and_noisy_text_handling() -> None:
    assert normalize_text(None) == ""
    assert normalize_text("") == ""
    assert normalize_text("   \t\n  ") == ""
    assert build_model_input("", "USER: Hi") == ""
    assert build_model_input("   ", None) == ""


def test_context_construction_for_follow_up_and_clarification() -> None:
    out_with_ctx = build_model_input(
        "What about tomorrow?",
        "USER: How is the weather in Chennai today?",
    )
    assert out_with_ctx.startswith("ctx: ")
    assert "| msg: " in out_with_ctx
    assert "chennai" in out_with_ctx
    assert "tomorrow" in out_with_ctx

    out_no_ctx = build_model_input("Is it raining?", "")
    assert "ctx:" not in out_no_ctx
    assert out_no_ctx == "is it raining?"


def test_deterministic_leakage_safe_group_splits() -> None:
    df = pd.read_csv(RAW_DATASET_PATH, encoding="utf-8-sig")
    split1, sum1 = create_stratified_group_splits(df, random_seed=42)
    split2, sum2 = create_stratified_group_splits(df, random_seed=42)

    assert split1["split"].tolist() == split2["split"].tolist()
    assert sum1["split_counts"] == sum2["split_counts"]
    assert sum1["leakage_audit"]["passed"] is True
    assert sum1["leakage_audit"]["cross_split_conversation_count"] == 0
    assert sum1["leakage_audit"]["cross_split_exact_text_count"] == 0
    assert sum1["leakage_audit"]["cross_split_near_duplicate_count"] == 0


def test_verify_no_leakage_detects_cross_split_conversation() -> None:
    sample = pd.DataFrame(
        [
            {
                "sample_id": "A",
                "conversation_id": "CONV_1",
                "text_original": "What about tomorrow?",
                "language": "EN",
                "intent_id": "I09",
                "leakage_group_id": "G1",
                "split": "train",
            },
            {
                "sample_id": "B",
                "conversation_id": "CONV_1",
                "text_original": "And in the evening?",
                "language": "EN",
                "intent_id": "I09",
                "leakage_group_id": "G2",
                "split": "test",
            },
        ]
    )
    audit = verify_no_leakage(sample)
    assert audit["passed"] is False
    assert audit["cross_split_conversation_count"] == 1


def test_train_serialize_predict_and_reproducibility(tmp_path: Path) -> None:
    models_dir = tmp_path / "models"
    exp_dir = tmp_path / "experiments"
    proc_dir = tmp_path / "processed"

    payload1 = run_provisional_experiment(
        raw_path=RAW_DATASET_PATH,
        models_dir=models_dir,
        experiments_dir=exp_dir,
        processed_dir=proc_dir,
        random_seed=42,
    )
    assert payload1["metadata"]["experiment_tag"] == EXPERIMENT_TAG
    assert (models_dir / "logistic_regression_provisional.joblib").exists()
    assert (models_dir / "linear_svm_provisional.joblib").exists()

    # Fixed seed reproducibility check
    payload2 = run_provisional_experiment(
        raw_path=RAW_DATASET_PATH,
        models_dir=models_dir,
        experiments_dir=exp_dir,
        processed_dir=proc_dir,
        random_seed=42,
    )
    assert (
        payload1["results"]["logistic_regression"]["test"]["accuracy"]
        == payload2["results"]["logistic_regression"]["test"]["accuracy"]
    )
    assert (
        payload1["results"]["linear_svm"]["test"]["macro_f1"]
        == payload2["results"]["linear_svm"]["test"]["macro_f1"]
    )

    # Prediction interface checks (no gold language required)
    svm_pred = IntentPredictor(model_name="linear_svm", models_dir=models_dir)
    out = svm_pred.predict("Will it rain in Kolkata tomorrow?")
    assert out["predicted_intent_id"] in CANONICAL_INTENTS
    assert out["predicted_intent_label"] == CANONICAL_INTENTS[out["predicted_intent_id"]]
    assert out["score_type"] == "decision_function_margin_max"
    assert out["experiment_tag"] == EXPERIMENT_TAG

    # Empty input must return UNKNOWN and is_uncertain=True
    empty_out = svm_pred.predict("   ")
    assert empty_out["predicted_intent_id"] == "I12"
    assert empty_out["predicted_intent_label"] == "UNKNOWN"
    assert empty_out["is_uncertain"] is True

    # LogisticRegression returns predicted_probability_max
    lr_pred = IntentPredictor(model_name="logistic_regression", models_dir=models_dir)
    lr_out = lr_pred.predict("अभी कोलकाता में मौसम कैसा है?")
    assert lr_out["score_type"] == "predicted_probability_max"
    assert 0.0 <= float(lr_out["score_value"]) <= 1.0
