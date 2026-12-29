"""Standalone inference wrapper for provisional Shakti Phase 1 intent classifiers.

Explicitly avoids inventing calibrated probabilities for LinearSVC.
Does not require gold `language` at inference time.
"""

from __future__ import annotations

import json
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


class IntentPredictor:
    """Loads a provisional serialized intent pipeline and serves structured predictions."""

    def __init__(
        self,
        model_name: str = "linear_svm",
        models_dir: Path = MODELS_PROVISIONAL_DIR,
    ) -> None:
        if model_name not in ("logistic_regression", "linear_svm"):
            raise ValueError(f"Unsupported model_name: {model_name}")
        self.model_name = model_name
        artifact_path = models_dir / f"{model_name}_provisional.joblib"
        meta_path = models_dir / "provisional_metadata.json"
        if not artifact_path.exists():
            raise FileNotFoundError(f"Provisional artifact not found: {artifact_path}")
        self.pipeline = joblib.load(artifact_path)
        self.metadata = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
        policy = self.metadata.get("uncertainty_policy", {}).get(model_name, {})
        self.score_type = policy.get(
            "score_type",
            "predicted_probability_max" if model_name == "logistic_regression" else "decision_function_margin_max",
        )
        self.min_threshold = float(
            policy.get("min_threshold", 0.35 if model_name == "logistic_regression" else 0.0)
        )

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

        is_uncertain = score_val < self.min_threshold
        reason = (
            f"{self.score_type} ({score_val:.4f}) below threshold ({self.min_threshold:.4f})."
            if is_uncertain
            else None
        )
        return {
            "predicted_intent_id": LABEL_TO_ID[pred_label],
            "predicted_intent_label": pred_label,
            "is_uncertain": is_uncertain,
            "uncertainty_reason": reason,
            "score_type": self.score_type,
            "score_value": round(score_val, 4),
            "model_name": self.model_name,
            "model_version": self.metadata.get("model_version", MODEL_VERSION),
            "experiment_tag": self.metadata.get("experiment_tag", EXPERIMENT_TAG),
        }
