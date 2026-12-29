"""Final acceptance & regression tests for Shakti ML Phase 1 (v1.0.0)."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import numpy as np
import pytest

from ml.src.intent.adjudicate_and_validate import (
    ADJUDICATED_CSV_PATH,
    REVIEW_DECISION,
    REVIEW_METHOD,
    REVIEWER,
    validate_adjudicated_dataset,
)
from ml.src.intent.constants import CANONICAL_INTENTS, LABEL_TO_ID
from ml.src.intent.final_train_and_eval import (
    FINAL_ARTIFACT_NAME,
    FINAL_MODEL_VERSION,
    FINAL_MODELS_DIR,
)
from ml.src.intent.preprocessing import build_model_input
from ml.src.intent.predict import IntentPredictor


def _predict_final(pipe, text: str, context: str = "") -> dict:
    inp = build_model_input(text, context)
    if not inp:
        return {"intent_id": "I12", "intent_label": "UNKNOWN", "is_uncertain": True, "score": None}
    label = str(pipe.predict([inp])[0])
    score = float(np.max(pipe.predict_proba([inp])[0])) if hasattr(pipe, "predict_proba") else float(np.max(pipe.decision_function([inp])[0]))
    return {
        "intent_id": LABEL_TO_ID[label],
        "intent_label": label,
        "is_uncertain": score < 0.35,
        "score": round(score, 4),
    }


def test_adjudicated_dataset_bulk_metadata_and_validation() -> None:
    rep = validate_adjudicated_dataset(ADJUDICATED_CSV_PATH)
    assert rep["total_records"] == 691
    assert rep["unique_sample_ids"] == 691
    assert rep["adjudication_verified_count"] == 691
    assert rep["validation_passed"] is True
    assert rep["error_count"] == 0
    assert len(rep["intent_counts"]) == 12
    assert set(rep["language_counts"].keys()) == {"EN", "HI", "HINGLISH"}


def test_final_model_artifact_and_metadata_exist() -> None:
    artifact = FINAL_MODELS_DIR / FINAL_ARTIFACT_NAME
    meta_path = FINAL_MODELS_DIR / "model_metadata.json"
    assert artifact.exists()
    assert meta_path.exists()

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    assert meta["model_version"] == FINAL_MODEL_VERSION
    assert meta["adjudication_disclosure"]["reviewer"] == REVIEWER
    assert meta["adjudication_disclosure"]["method"] == REVIEW_METHOD
    assert len(meta["label_mapping"]) == 12
    assert meta["split_summary"]["leakage_audit"]["passed"] is True


def test_final_model_multilingual_context_and_unknown_inference() -> None:
    pipe = joblib.load(FINAL_MODELS_DIR / FINAL_ARTIFACT_NAME)

    # All 12 intents are represented in model classes
    assert set(pipe.classes_) == set(CANONICAL_INTENTS.values())

    # EN / HI / HINGLISH without gold language label
    p_en = _predict_final(pipe, "Will it rain in Kolkata tomorrow?")
    assert p_en["intent_id"] == "I02" and p_en["intent_label"] == "WEATHER_FORECAST"

    p_hi = _predict_final(pipe, "अभी कोलकाता में मौसम कैसा है?")
    assert p_hi["intent_id"] == "I01" and p_hi["intent_label"] == "CURRENT_WEATHER"

    p_hg = _predict_final(pipe, "Manali trip ke liye kya pack karun?")
    assert p_hg["intent_id"] == "I05" and p_hg["intent_label"] == "PACKING_ADVICE"

    # Context-dependent FOLLOW_UP & CLARIFICATION
    p_fu = _predict_final(pipe, "What about tomorrow?", "USER: How is the weather in Chennai today?")
    assert p_fu["intent_id"] == "I09"

    p_cl = _predict_final(pipe, "I meant Saturday, not Friday.", "USER: Plan a trip starting Friday.")
    assert p_cl["intent_id"] == "I10"

    # Empty input must abstain as UNKNOWN
    p_empty = _predict_final(pipe, "   ")
    assert p_empty["intent_id"] == "I12" and p_empty["is_uncertain"] is True

    # Out-of-scope query
    p_oos = _predict_final(pipe, "Can you write a Python script to sort a list?")
    assert p_oos["intent_id"] == "I11"


def test_public_predictor_loads_final_artifact_by_default() -> None:
    predictor = IntentPredictor()
    assert predictor._artifact_path.name == FINAL_ARTIFACT_NAME
    assert predictor.model_version == FINAL_MODEL_VERSION

    en = predictor.predict("Will it rain in Kolkata tomorrow?")
    hi = predictor.predict("अभी कोलकाता में मौसम कैसा है?")
    hinglish = predictor.predict("Manali trip ke liye kya pack karun?")
    follow_up = predictor.predict(
        "What about tomorrow?",
        "USER: How is the weather in Chennai today?",
    )

    assert en["predicted_intent_id"] == "I02"
    assert hi["predicted_intent_id"] == "I01"
    assert hinglish["predicted_intent_id"] == "I05"
    assert follow_up["predicted_intent_id"] == "I09"
    assert set(predictor.pipeline.classes_) == set(CANONICAL_INTENTS.values())


def test_public_predictor_distinguishes_unknown_and_out_of_scope() -> None:
    predictor = IntentPredictor()

    gibberish = predictor.predict("xyzzy")
    assert gibberish["predicted_intent_id"] == "I12"
    assert gibberish["predicted_intent_label"] == "UNKNOWN"
    assert gibberish["is_uncertain"] is True

    out_of_scope = predictor.predict("Can you write a Python script to sort a list?")
    assert out_of_scope["predicted_intent_id"] == "I11"
    assert out_of_scope["predicted_intent_label"] == "OUT_OF_SCOPE"


def test_public_predictor_fails_for_missing_configured_artifact(tmp_path: Path) -> None:
    missing = tmp_path / "missing-final-model.joblib"
    with pytest.raises(FileNotFoundError, match="Configured intent model artifact not found"):
        IntentPredictor(model_path=missing)
