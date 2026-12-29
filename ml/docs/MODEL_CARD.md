# Model Card — Shakti Phase 1 Provisional Intent Classifiers

- **Experiment Tag:** `PROVISIONAL_SYNTHETIC_CANDIDATE_EXPERIMENT`
- **Version:** `0.1.0-provisional`
- **Artifacts:** `ml/models/provisional/logistic_regression_provisional.joblib`, `ml/models/provisional/linear_svm_provisional.joblib`
- **Metadata:** `ml/models/provisional/provisional_metadata.json`
- **Approval Status:** **NOT APPROVED FOR PRODUCTION** (trained on unreviewed synthetic candidate data under a scoped Product Owner exception)

## Architecture
- **Preprocessing:** Unicode NFC, casefold, whitespace collapse, Devanagari & Roman script preserved (no transliteration/translation); deterministic context concatenation (`ctx: <context> | msg: <text>`).
- **Features:** `FeatureUnion` of word n-grams `(1, 2)` and `char_wb` n-grams `(3, 5)` TF-IDF (`sublinear_tf=True`).
- **Models:** `LogisticRegression(C=4.0, class_weight="balanced")` and `LinearSVC(C=1.0, class_weight="balanced")`.
- **Uncertainty Policy:**
  - `LogisticRegression`: `predicted_probability_max < 0.35` → `is_uncertain=True`.
  - `LinearSVC`: `decision_function_margin_max < 0.0` → `is_uncertain=True` (no fabricated probabilities).

## Observed Provisional Metrics (Leakage-Safe Group Split, Seed 42)
- Splits: `train=490`, `val=101`, `test=100` (`662` groups; `0` cross-split conversation/exact-text/near-dup leaks).
- `logistic_regression` (**selected by Val Macro F1**): Val Acc `0.9307` / Macro F1 `0.9268`; Test Acc `0.9200` / Macro F1 `0.9258`.
- `linear_svm`: Val Acc `0.9208` / Macro F1 `0.9165`; Test Acc `0.9200` / Macro F1 `0.9215`.

## Critical Limitations
- Metrics measure performance on **unreviewed synthetic LLM-generated utterances only** — **not** real-user generalisation.
- Do not deploy or mark Phase 1 `PASS` until human adjudication and an independent held-out real/human-reviewed test set are complete.
