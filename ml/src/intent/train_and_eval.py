"""Provisional baseline training & evaluation (TF-IDF + LogisticRegression & LinearSVC).

All outputs are explicitly tagged `PROVISIONAL_SYNTHETIC_CANDIDATE_EXPERIMENT`.
Do NOT use these metrics as real-user generalization claims or approved Phase 1 completion.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
)
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.svm import LinearSVC

from ml.src.intent.constants import (
    CANONICAL_INTENTS,
    EXPERIMENT_TAG,
    EXPERIMENTS_DIR,
    MODEL_VERSION,
    MODELS_PROVISIONAL_DIR,
    PROCESSED_DIR,
    RANDOM_SEED,
    RAW_DATASET_PATH,
)
from ml.src.intent.preprocessing import build_model_input
from ml.src.intent.splitting import create_stratified_group_splits, save_splits

ORDERED_LABELS: list[str] = [CANONICAL_INTENTS[k] for k in sorted(CANONICAL_INTENTS.keys())]


def build_tfidf_vectorizer() -> FeatureUnion:
    """Multilingual word + char_wb TF-IDF preserving Devanagari & Roman scripts."""
    word_vec = TfidfVectorizer(
        ngram_range=(1, 2),
        sublinear_tf=True,
        min_df=1,
        lowercase=False,  # already casefolded by preprocessing.normalize_text
        token_pattern=r"(?u)\b\w+\b",
    )
    char_vec = TfidfVectorizer(
        analyzer="char_wb",
        ngram_range=(3, 5),
        sublinear_tf=True,
        min_df=2,
        lowercase=False,
    )
    return FeatureUnion([("word", word_vec), ("char_wb", char_vec)])


def build_candidates(random_seed: int = RANDOM_SEED) -> dict[str, Pipeline]:
    """Return LogisticRegression and LinearSVC candidate pipelines."""
    return {
        "logistic_regression": Pipeline(
            [
                ("features", build_tfidf_vectorizer()),
                (
                    "clf",
                    LogisticRegression(
                        alpha=0.25,
                        max_iter=2000,
                        class_weight="balanced",
                        random_state=random_seed,
                    ),
                ),
            ]
        ),
        "linear_svm": Pipeline(
            [
                ("features", build_tfidf_vectorizer()),
                (
                    "clf",
                    LinearSVC(
                        C=1.0,
                        class_weight="balanced",
                        random_state=random_seed,
                    ),
                ),
            ]
        ),
    }


def evaluate_predictions(
    df_eval: pd.DataFrame,
    y_true: list[str],
    y_pred: list[str],
) -> dict[str, Any]:
    """Compute overall, per-class, confusion-matrix, per-language metrics and error samples."""
    acc = float(accuracy_score(y_true, y_pred))
    macro_f1 = float(f1_score(y_true, y_pred, labels=ORDERED_LABELS, average="macro", zero_division=0))
    weighted_f1 = float(
        f1_score(y_true, y_pred, labels=ORDERED_LABELS, average="weighted", zero_division=0)
    )
    per_class = classification_report(
        y_true,
        y_pred,
        labels=ORDERED_LABELS,
        output_dict=True,
        zero_division=0,
    )
    cm = confusion_matrix(y_true, y_pred, labels=ORDERED_LABELS).tolist()

    per_language: dict[str, dict[str, Any]] = {}
    for lang in sorted(df_eval["language"].unique()):
        mask = (df_eval["language"] == lang).to_numpy()
        yt_l = [y_true[i] for i, m in enumerate(mask) if m]
        yp_l = [y_pred[i] for i, m in enumerate(mask) if m]
        per_language[lang] = {
            "count": len(yt_l),
            "accuracy": round(float(accuracy_score(yt_l, yp_l)), 4),
            "macro_f1": round(float(f1_score(yt_l, yp_l, average="macro", zero_division=0)), 4),
            "weighted_f1": round(
                float(f1_score(yt_l, yp_l, average="weighted", zero_division=0)), 4
            ),
        }

    errors: list[dict[str, str]] = []
    for i, (yt, yp) in enumerate(zip(y_true, y_pred)):
        if yt != yp:
            row = df_eval.iloc[i]
            errors.append(
                {
                    "sample_id": str(row["sample_id"]),
                    "language": str(row["language"]),
                    "text_original": str(row["text_original"]),
                    "context_text": str(row.get("context_text", "") or ""),
                    "true_label": yt,
                    "predicted_label": yp,
                }
            )

    return {
        "count": len(y_true),
        "accuracy": round(acc, 4),
        "macro_f1": round(macro_f1, 4),
        "weighted_f1": round(weighted_f1, 4),
        "per_class": per_class,
        "confusion_matrix_labels": ORDERED_LABELS,
        "confusion_matrix": cm,
        "per_language": per_language,
        "error_count": len(errors),
        "errors": errors,
    }


def run_provisional_experiment(
    raw_path: Path = RAW_DATASET_PATH,
    models_dir: Path = MODELS_PROVISIONAL_DIR,
    experiments_dir: Path = EXPERIMENTS_DIR,
    processed_dir: Path = PROCESSED_DIR,
    random_seed: int = RANDOM_SEED,
) -> dict[str, Any]:
    """Run full provisional training, validation selection, test eval, and artifact save."""
    df = pd.read_csv(raw_path, encoding="utf-8-sig")
    df_split, split_summary = create_stratified_group_splits(
        df, random_seed=random_seed, near_dup_threshold=0.90
    )
    if not split_summary["leakage_audit"]["passed"]:
        raise RuntimeError(f"Leakage audit failed: {split_summary['leakage_audit']}")

    split_csv, split_json = save_splits(df_split, split_summary, output_dir=processed_dir)

    df_split["model_input"] = [
        build_model_input(t, c)
        for t, c in zip(df_split["text_original"], df_split["context_text"].fillna(""))
    ]

    train_df = df_split[df_split["split"] == "train"].reset_index(drop=True)
    val_df = df_split[df_split["split"] == "val"].reset_index(drop=True)
    test_df = df_split[df_split["split"] == "test"].reset_index(drop=True)

    X_train, y_train = train_df["model_input"].tolist(), train_df["intent_label"].tolist()
    X_val, y_val = val_df["model_input"].tolist(), val_df["intent_label"].tolist()
    X_test, y_test = test_df["model_input"].tolist(), test_df["intent_label"].tolist()

    candidates = build_candidates(random_seed=random_seed)
    results: dict[str, Any] = {}
    fitted: dict[str, Pipeline] = {}

    for name, pipe in candidates.items():
        pipe.fit(X_train, y_train)
        fitted[name] = pipe
        val_pred = pipe.predict(X_val).tolist()
        test_pred = pipe.predict(X_test).tolist()
        results[name] = {
            "val": evaluate_predictions(val_df, y_val, val_pred),
            "test": evaluate_predictions(test_df, y_test, test_pred),
        }

    # Select best candidate strictly using validation macro_f1 (never test set)
    selected_name = max(
        results.keys(),
        key=lambda k: (results[k]["val"]["macro_f1"], results[k]["val"]["accuracy"]),
    )

    models_dir.mkdir(parents=True, exist_ok=True)
    for name, pipe in fitted.items():
        artifact_path = models_dir / f"{name}_provisional.joblib"
        joblib.dump(pipe, artifact_path)

    # Documented uncertainty thresholds (NOT calibrated probabilities for LinearSVC)
    uncertainty_policy = {
        "logistic_regression": {
            "score_type": "predicted_probability_max",
            "min_threshold": 0.35,
            "note": "Unverified softmax probability on synthetic candidate data; flag is_uncertain=True if < 0.35.",
        },
        "linear_svm": {
            "score_type": "decision_function_margin_max",
            "min_threshold": 0.0,
            "note": "LinearSVC does NOT produce calibrated probabilities; uses raw decision_function margin. Flag is_uncertain=True if max margin < 0.0.",
        },
    }

    metadata = {
        "experiment_tag": EXPERIMENT_TAG,
        "model_version": MODEL_VERSION,
        "trained_at_utc": datetime.now(timezone.utc).isoformat(),
        "random_seed": random_seed,
        "raw_dataset": str(raw_path),
        "split_csv": str(split_csv),
        "split_summary": split_summary,
        "selected_model_by_val_macro_f1": selected_name,
        "uncertainty_policy": uncertainty_policy,
        "warning": (
            "PROVISIONAL ONLY: Trained on unreviewed LLM-generated candidate data. "
            "Not human-approved, not production-ready, and does not measure real-user generalization."
        ),
    }
    meta_path = models_dir / "provisional_metadata.json"
    meta_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")

    run_dir = experiments_dir / "provisional_run_2026-12-29"
    run_dir.mkdir(parents=True, exist_ok=True)
    metrics_payload = {
        "metadata": metadata,
        "results": results,
    }
    metrics_path = run_dir / "metrics.json"
    metrics_path.write_text(json.dumps(metrics_payload, ensure_ascii=False, indent=2), encoding="utf-8")

    # Compact human-readable experiment summary
    md_lines = [
        "# Shakti Phase 1 — Provisional Experiment Summary",
        "",
        f"> **Tag:** `{EXPERIMENT_TAG}`  ",
        "> **Caveat:** Trained on **unreviewed LLM-generated candidate data** (`691` rows). Metrics reflect performance on this synthetic corpus only — **not** real-user generalisation or Phase 1 completion.",
        "",
        f"- **Model Version:** `{MODEL_VERSION}`",
        f"- **Random Seed:** `{random_seed}`",
        f"- **Split Counts:** `{split_summary['split_counts']}` (groups: `{split_summary['total_groups']}`)",
        f"- **Leakage Audit Passed:** `{split_summary['leakage_audit']['passed']}` (`0` cross-split conv/exact/near-dup leaks)",
        f"- **Selected Model (by Val Macro F1):** `{selected_name}`",
        "",
        "## Model Comparison",
        "",
        "| Model | Split | Accuracy | Macro F1 | Weighted F1 | Errors |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for name in ("logistic_regression", "linear_svm"):
        for sp in ("val", "test"):
            m = results[name][sp]
            md_lines.append(
                f"| `{name}` | `{sp}` | {m['accuracy']:.4f} | {m['macro_f1']:.4f} | {m['weighted_f1']:.4f} | {m['error_count']}/{m['count']} |"
            )

    md_lines += ["", "## Per-Language Test Metrics", ""]
    for name in ("logistic_regression", "linear_svm"):
        md_lines.append(f"### `{name}`")
        md_lines.append("| Language | Count | Accuracy | Macro F1 | Weighted F1 |")
        md_lines.append("|---|---:|---:|---:|---:|")
        for lang, lm in results[name]["test"]["per_language"].items():
            md_lines.append(
                f"| `{lang}` | {lm['count']} | {lm['accuracy']:.4f} | {lm['macro_f1']:.4f} | {lm['weighted_f1']:.4f} |"
            )
        md_lines.append("")

    (run_dir / "summary.md").write_text("\n".join(md_lines), encoding="utf-8")
    return metrics_payload


if __name__ == "__main__":
    payload = run_provisional_experiment()
    print(f"Experiment complete: {EXPERIMENT_TAG}")
    print("Selected (val macro F1):", payload["metadata"]["selected_model_by_val_macro_f1"])
    for name, res in payload["results"].items():
        print(f"  {name} val:  acc={res['val']['accuracy']} macro_f1={res['val']['macro_f1']}")
        print(f"  {name} test: acc={res['test']['accuracy']} macro_f1={res['test']['macro_f1']}")
