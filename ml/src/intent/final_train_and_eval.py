"""Final training, model selection, train+val refit, and held-out test evaluation
for Shakti ML Phase 1 — Intent Classification.

Uses the Product Owner bulk-adjudicated dataset (OWNER_BULK_ATTESTATION).
Metrics describe performance on the owner-approved synthetic candidate corpus,
NOT real-user generalization.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC

from ml.src.intent.adjudicate_and_validate import (
    ADJUDICATED_CSV_PATH,
    REVIEW_METHOD,
    REVIEWER,
    sha256_file,
)
from ml.src.intent.constants import (
    EXPERIMENTS_DIR,
    ML_ROOT,
    PROCESSED_DIR,
    RANDOM_SEED,
)
from ml.src.intent.preprocessing import build_model_input
from ml.src.intent.splitting import create_stratified_group_splits
from ml.src.intent.train_and_eval import (
    ORDERED_LABELS,
    build_tfidf_vectorizer,
    evaluate_predictions,
)

FINAL_MODELS_DIR = ML_ROOT / "models" / "final"
FINAL_EXP_DIR = EXPERIMENTS_DIR / "final_run_2026-12-29"
FINAL_MODEL_VERSION = "1.0.0"
FINAL_ARTIFACT_NAME = f"shakti_intent_model_v{FINAL_MODEL_VERSION}.joblib"


def build_final_candidates(random_seed: int = RANDOM_SEED) -> tuple[dict[str, Pipeline], dict[str, dict[str, Any]]]:
    """Return majority-class baseline, LogisticRegression, and LinearSVC pipelines + hyperparameters."""
    hyperparams = {
        "dummy_most_frequent": {"strategy": "most_frequent"},
        "logistic_regression": {
            "word_ngram_range": [1, 2],
            "char_wb_ngram_range": [3, 5],
            "sublinear_tf": True,
            "alpha": 0.25,
            "max_iter": 2000,
            "class_weight": "balanced",
            "random_state": random_seed,
        },
        "linear_svm": {
            "word_ngram_range": [1, 2],
            "char_wb_ngram_range": [3, 5],
            "sublinear_tf": True,
            "C": 1.0,
            "class_weight": "balanced",
            "random_state": random_seed,
        },
    }
    candidates: dict[str, Pipeline] = {
        "dummy_most_frequent": Pipeline(
            [("clf", DummyClassifier(strategy="most_frequent"))]
        ),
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
    return candidates, hyperparams


def run_final_phase1(
    adjudicated_path: Path = ADJUDICATED_CSV_PATH,
    models_dir: Path = FINAL_MODELS_DIR,
    exp_dir: Path = FINAL_EXP_DIR,
    processed_dir: Path = PROCESSED_DIR,
    random_seed: int = RANDOM_SEED,
) -> dict[str, Any]:
    """Execute final split, candidate comparison, train+val refit, and held-out test eval."""
    df = pd.read_csv(adjudicated_path, encoding="utf-8-sig")
    dataset_hash = sha256_file(adjudicated_path)

    df_split, split_summary = create_stratified_group_splits(
        df, random_seed=random_seed, near_dup_threshold=0.90
    )
    if not split_summary["leakage_audit"]["passed"]:
        raise RuntimeError(f"Leakage audit failed: {split_summary['leakage_audit']}")

    processed_dir.mkdir(parents=True, exist_ok=True)
    split_csv = processed_dir / "shakti_phase1_final_splits.csv"
    split_json = processed_dir / "final_split_summary.json"
    df_split.to_csv(split_csv, index=False, encoding="utf-8")

    # Class distribution per split
    split_class_dist: dict[str, dict[str, int]] = {}
    for sp in ("train", "val", "test"):
        sub = df_split[df_split["split"] == sp]
        split_class_dist[sp] = dict(sorted(Counter(sub["intent_label"]).items()))
    split_summary["class_distribution_by_split"] = split_class_dist
    split_json.write_text(json.dumps(split_summary, ensure_ascii=False, indent=2), encoding="utf-8")

    df_split["model_input"] = [
        build_model_input(t, c)
        for t, c in zip(df_split["text_original"], df_split["context_text"].fillna(""))
    ]

    train_df = df_split[df_split["split"] == "train"].reset_index(drop=True)
    val_df = df_split[df_split["split"] == "val"].reset_index(drop=True)
    test_df = df_split[df_split["split"] == "test"].reset_index(drop=True)
    trainval_df = pd.concat([train_df, val_df], ignore_index=True)

    X_train, y_train = train_df["model_input"].tolist(), train_df["intent_label"].tolist()
    X_val, y_val = val_df["model_input"].tolist(), val_df["intent_label"].tolist()
    X_test, y_test = test_df["model_input"].tolist(), test_df["intent_label"].tolist()
    X_tv, y_tv = trainval_df["model_input"].tolist(), trainval_df["intent_label"].tolist()

    candidates, hyperparams = build_final_candidates(random_seed=random_seed)
    comparison: dict[str, Any] = {}

    for name, pipe in candidates.items():
        pipe.fit(X_train, y_train)
        val_pred = pipe.predict(X_val).tolist()
        test_pred = pipe.predict(X_test).tolist()
        comparison[name] = {
            "val": evaluate_predictions(val_df, y_val, val_pred),
            "test": evaluate_predictions(test_df, y_test, test_pred),
        }

    # Select strictly by VALIDATION macro_f1 (tie-break by val accuracy) — never test set
    non_dummy = [k for k in comparison if k != "dummy_most_frequent"]
    selected_name = max(
        non_dummy,
        key=lambda k: (comparison[k]["val"]["macro_f1"], comparison[k]["val"]["accuracy"]),
    )

    # Retrain fresh instance of selected model on train + val, then evaluate ONCE on held-out test
    refit_candidates, _ = build_final_candidates(random_seed=random_seed)
    final_pipe = refit_candidates[selected_name]
    final_pipe.fit(X_tv, y_tv)
    final_test_pred = final_pipe.predict(X_test).tolist()
    final_test_metrics = evaluate_predictions(test_df, y_test, final_test_pred)

    # Uncertainty / confidence summary on held-out test set
    if hasattr(final_pipe, "predict_proba"):
        probs = final_pipe.predict_proba(X_test)
        max_scores = np.max(probs, axis=1)
        score_type = "predicted_probability_max"
        threshold = 0.35
    else:
        scores = final_pipe.decision_function(X_test)
        max_scores = np.max(scores, axis=1)
        score_type = "decision_function_margin_max"
        threshold = 0.0

    uncertainty_summary = {
        "score_type": score_type,
        "abstention_threshold": threshold,
        "test_score_min": round(float(np.min(max_scores)), 4),
        "test_score_median": round(float(np.median(max_scores)), 4),
        "test_score_mean": round(float(np.mean(max_scores)), 4),
        "test_score_max": round(float(np.max(max_scores)), 4),
        "test_uncertain_count": int(np.sum(max_scores < threshold)),
        "test_total_count": int(len(max_scores)),
    }

    # Save final serialized model artifact & metadata
    models_dir.mkdir(parents=True, exist_ok=True)
    artifact_path = models_dir / FINAL_ARTIFACT_NAME
    joblib.dump(final_pipe, artifact_path)

    metadata = {
        "model_name": selected_name,
        "model_version": FINAL_MODEL_VERSION,
        "experiment_tag": "FINAL_OWNER_ACCEPTED_SYNTHETIC_CANDIDATE_EXPERIMENT",
        "artifact_path": str(artifact_path),
        "trained_at_utc": datetime.now(timezone.utc).isoformat(),
        "random_seed": random_seed,
        "training_dataset": str(adjudicated_path),
        "training_dataset_sha256": dataset_hash,
        "adjudication_disclosure": {
            "reviewer": REVIEWER,
            "method": REVIEW_METHOD,
            "note": "Owner bulk attestation on LLM-generated candidate corpus; not independent row-by-row review or real-user data.",
        },
        "label_mapping": ORDERED_LABELS,
        "library_versions": {
            "python": sys.version.split()[0],
            "scikit_learn": sklearn.__version__,
            "pandas": pd.__version__,
            "numpy": np.__version__,
            "joblib": joblib.__version__,
        },
        "hyperparameters": hyperparams[selected_name],
        "split_summary": split_summary,
        "uncertainty_policy": {
            "score_type": score_type,
            "min_threshold": threshold,
            "note": (
                "Unverified softmax probability; abstain/flag is_uncertain=True if below threshold."
                if score_type == "predicted_probability_max"
                else "Uncalibrated LinearSVC decision_function margin (NOT a probability)."
            ),
        },
        "final_test_metrics_after_trainval_refit": {
            "accuracy": final_test_metrics["accuracy"],
            "macro_f1": final_test_metrics["macro_f1"],
            "weighted_f1": final_test_metrics["weighted_f1"],
            "error_count": final_test_metrics["error_count"],
            "count": final_test_metrics["count"],
        },
        "uncertainty_summary_on_test": uncertainty_summary,
    }
    meta_path = models_dir / "model_metadata.json"
    meta_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")

    # Save full experiment report
    exp_dir.mkdir(parents=True, exist_ok=True)
    full_payload = {
        "metadata": metadata,
        "candidate_comparison": comparison,
        "final_refit_test_evaluation": final_test_metrics,
    }
    (exp_dir / "metrics.json").write_text(
        json.dumps(full_payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    lines = [
        "# Shakti ML Phase 1 — Final Training & Evaluation Report",
        "",
        f"- **Model Version:** `{FINAL_MODEL_VERSION}`",
        f"- **Selected Model (by Val Macro F1):** `{selected_name}`",
        f"- **Dataset:** `{adjudicated_path.name}` (SHA-256: `{dataset_hash[:16]}...`)",
        f"- **Adjudication:** `{REVIEW_METHOD}` by `{REVIEWER}` *(not independent row-by-row review)*",
        f"- **Split Counts:** `{split_summary['split_counts']}` (`{split_summary['total_groups']}` groups, seed `{random_seed}`)",
        f"- **Leakage Audit Passed:** `{split_summary['leakage_audit']['passed']}` (`0` cross-split conversation/exact/near-dup leaks)",
        "",
        "> **Scope Caveat:** Metrics measure performance on the **owner-approved synthetic LLM-generated candidate corpus**, NOT real-world user conversations.",
        "",
        "## Candidate Comparison (Trained on `train` split only)",
        "",
        "| Candidate | Split | Accuracy | Macro F1 | Weighted F1 | Errors |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for name in ("dummy_most_frequent", "logistic_regression", "linear_svm"):
        for sp in ("val", "test"):
            m = comparison[name][sp]
            lines.append(
                f"| `{name}` | `{sp}` | {m['accuracy']:.4f} | {m['macro_f1']:.4f} | {m['weighted_f1']:.4f} | {m['error_count']}/{m['count']} |"
            )

    lines += [
        "",
        f"## Final Selected Model (`{selected_name}`, Refit on `train + val`, Held-Out `test`)",
        "",
        f"- **Accuracy:** `{final_test_metrics['accuracy']:.4f}` ({final_test_metrics['count'] - final_test_metrics['error_count']}/{final_test_metrics['count']})",
        f"- **Macro F1:** `{final_test_metrics['macro_f1']:.4f}`",
        f"- **Weighted F1:** `{final_test_metrics['weighted_f1']:.4f}`",
        f"- **Uncertainty ({score_type}, threshold `{threshold}`):** min=`{uncertainty_summary['test_score_min']}`, median=`{uncertainty_summary['test_score_median']}`, mean=`{uncertainty_summary['test_score_mean']}`, max=`{uncertainty_summary['test_score_max']}`, uncertain=`{uncertainty_summary['test_uncertain_count']}/{uncertainty_summary['test_total_count']}`",
        "",
        "### Per-Language Held-Out Test Performance",
        "",
        "| Language | Count | Accuracy | Macro F1 | Weighted F1 |",
        "|---|---:|---:|---:|---:|",
    ]
    for lang, lm in final_test_metrics["per_language"].items():
        lines.append(
            f"| `{lang}` | {lm['count']} | {lm['accuracy']:.4f} | {lm['macro_f1']:.4f} | {lm['weighted_f1']:.4f} |"
        )

    lines += [
        "",
        "### Held-Out Test Misclassified Examples",
        "",
        "| sample_id | lang | true | predicted | text_original |",
        "|---|---|---|---|---|",
    ]
    for err in final_test_metrics["errors"]:
        lines.append(
            f"| `{err['sample_id']}` | `{err['language']}` | `{err['true_label']}` | `{err['predicted_label']}` | {err['text_original']} |"
        )

    lines += [
        "",
        "### Sample-Size / Reliability Note",
        "- Each intent has ~`8–9` examples in the held-out test set (`100` total) and each language has ~`33–34` examples. Single-example flips shift per-class F1 noticeably; larger human-authored real-user evaluation sets are recommended before production.",
        "",
    ]
    (exp_dir / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    return full_payload


if __name__ == "__main__":
    res = run_final_phase1()
    m = res["metadata"]
    ft = res["final_refit_test_evaluation"]
    print(f"Final Model: {m['model_name']} v{m['model_version']} -> {m['artifact_path']}")
    print(f"Splits: {m['split_summary']['split_counts']} | Leakage passed: {m['split_summary']['leakage_audit']['passed']}")
    for n in ("dummy_most_frequent", "logistic_regression", "linear_svm"):
        v = res["candidate_comparison"][n]["val"]
        t = res["candidate_comparison"][n]["test"]
        print(f"  {n:20s} | val acc={v['accuracy']:.4f} mf1={v['macro_f1']:.4f} | test acc={t['accuracy']:.4f} mf1={t['macro_f1']:.4f}")
    print(f"FINAL REFIT TEST: acc={ft['accuracy']:.4f} mf1={ft['macro_f1']:.4f} wf1={ft['weighted_f1']:.4f} errors={ft['error_count']}/{ft['count']}")
