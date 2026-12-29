"""Standalone inference wrapper for Shakti Phase 1 intent classifiers.

Explicitly avoids inventing calibrated probabilities for LinearSVC.
Does not require gold `language` at inference time.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import joblib
import numpy as np

from ml.src.intent.constants import (
    EXPERIMENT_TAG,
    LABEL_TO_ID,
    MODEL_VERSION,
    MODELS_PROVISIONAL_DIR,
)
from ml.src.intent.preprocessing import build_model_input

FINAL_MODELS_DIR = Path(__file__).resolve().parents[2] / "models" / "final"
FINAL_ARTIFACT_NAME = "shakti_intent_model_v1.0.0.joblib"
FINAL_METADATA_NAME = "model_metadata.json"
FINAL_MIN_THRESHOLD = 0.35


def _looks_like_gibberish(text: str) -> bool:
    """Detect malformed Latin-only input without treating short domain queries as unknown."""
    latin_tokens = re.findall(r"[A-Za-z]+", text)
    if not latin_tokens:
        return False

    suspicious = 0
    for token in latin_tokens:
        lowered = token.casefold()
        vowel_count = sum(char in "aeiou" for char in lowered)
        repeated = len(lowered) >= 3 and len(set(lowered)) == 1
        consonant_heavy = len(lowered) >= 4 and vowel_count == 0
        if repeated or consonant_heavy:
            suspicious += 1

    return suspicious > 0


class IntentPredictor:
    """Loads a serialized intent pipeline and serves structured predictions."""

    def __init__(
        self,
        model_name: str = "logistic_regression",
        models_dir: Path | None = None,
        model_path: Path | None = None,
        metadata_path: Path | None = None,
    ) -> None:
        self.model_name = model_name
        if model_path is not None:
            artifact_path = Path(model_path)
            meta_path = Path(metadata_path) if metadata_path is not None else artifact_path.parent / FINAL_METADATA_NAME
        elif models_dir is not None:
            artifact_path = Path(models_dir) / f"{model_name}_provisional.joblib"
            meta_path = Path(models_dir) / "provisional_metadata.json"
        else:
            artifact_path = FINAL_MODELS_DIR / FINAL_ARTIFACT_NAME
            meta_path = FINAL_MODELS_DIR / FINAL_METADATA_NAME

        if not artifact_path.exists():
            raise FileNotFoundError(f"Configured intent model artifact not found: {artifact_path}")
        if not artifact_path.is_file():
            raise FileNotFoundError(f"Configured intent model is not a file: {artifact_path}")
        self.pipeline = joblib.load(artifact_path)
        self.metadata = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
        policy = self.metadata.get("uncertainty_policy", {}).get(model_name, {})
        self.score_type = policy.get(
            "score_type",
            "predicted_probability_max" if model_name == "logistic_regression" else "decision_function_margin_max",
        )
        self.min_threshold = float(
            policy.get("min_threshold", FINAL_MIN_THRESHOLD if model_name == "logistic_regression" else 0.0)
        )
        self.model_version = str(self.metadata.get("model_version", MODEL_VERSION))
        self.experiment_tag = str(self.metadata.get("experiment_tag", EXPERIMENT_TAG))
        self._artifact_path = artifact_path
        self._metadata_path = meta_path

    def predict(
        self,
        text_original: str | None,
        context_text: str | None = None,
    ) -> dict[str, Any]:
        """Predict intent for a single utterance with optional prior context."""
        model_input = build_model_input(text_original, context_text)
        if not model_input:
            return {
                "predicted_intent_id": "I12",
                "predicted_intent_label": "UNKNOWN",
                "is_uncertain": True,
                "uncertainty_reason": "Empty or invalid input text.",
                "score_type": "none",
                "score_value": None,
                "model_name": self.model_name,
                "model_version": self.metadata.get("model_version", MODEL_VERSION),
                "experiment_tag": self.metadata.get("experiment_tag", EXPERIMENT_TAG),
            }

        pred_label = str(self.pipeline.predict([model_input])[0])
        if hasattr(self.pipeline, "predict_proba"):
            probs = self.pipeline.predict_proba([model_input])[0]
            score_val = float(np.max(probs))
        else:
            scores = self.pipeline.decision_function([model_input])[0]
            score_val = float(np.max(scores))

        gibberish = _looks_like_gibberish(text_original or "")
        is_uncertain = score_val < self.min_threshold
        if gibberish:
            pred_label = "UNKNOWN"
            is_uncertain = True

        reason = (
            f"{self.score_type} ({score_val:.4f}) below threshold ({self.min_threshold:.4f})."
            if is_uncertain
            else None
        )
        if gibberish:
            reason = "Input is malformed or unintelligible; refusing OUT_OF_SCOPE classification."
        return {
            "predicted_intent_id": LABEL_TO_ID[pred_label],
            "predicted_intent_label": pred_label,
            "is_uncertain": is_uncertain,
            "uncertainty_reason": reason,
            "score_type": self.score_type,
            "score_value": round(score_val, 4),
            "model_name": self.model_name,
            "model_version": self.model_version,
            "experiment_tag": self.experiment_tag,
            "artifact_path": str(self._artifact_path),
        }
