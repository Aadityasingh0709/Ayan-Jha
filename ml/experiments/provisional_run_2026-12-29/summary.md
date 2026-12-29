# Shakti Phase 1 — Provisional Experiment Summary

> **Tag:** `PROVISIONAL_SYNTHETIC_CANDIDATE_EXPERIMENT`  
> **Caveat:** Trained on **unreviewed LLM-generated candidate data** (`691` rows). Metrics reflect performance on this synthetic corpus only — **not** real-user generalisation or Phase 1 completion.

- **Model Version:** `0.1.0-provisional`
- **Random Seed:** `42`
- **Split Counts:** `{'train': 490, 'val': 101, 'test': 100}` (groups: `662`)
- **Leakage Audit Passed:** `True` (`0` cross-split conv/exact/near-dup leaks)
- **Selected Model (by Val Macro F1):** `logistic_regression`

## Model Comparison

| Model | Split | Accuracy | Macro F1 | Weighted F1 | Errors |
|---|---|---:|---:|---:|---:|
| `logistic_regression` | `val` | 0.9307 | 0.9268 | 0.9297 | 7/101 |
| `logistic_regression` | `test` | 0.9200 | 0.9258 | 0.9198 | 8/100 |
| `linear_svm` | `val` | 0.9208 | 0.9165 | 0.9211 | 8/101 |
| `linear_svm` | `test` | 0.9200 | 0.9215 | 0.9167 | 8/100 |

## Per-Language Test Metrics

### `logistic_regression`
| Language | Count | Accuracy | Macro F1 | Weighted F1 |
|---|---:|---:|---:|---:|
| `EN` | 33 | 0.9394 | 0.9429 | 0.9377 |
| `HI` | 34 | 0.9118 | 0.9125 | 0.9074 |
| `HINGLISH` | 33 | 0.9091 | 0.9089 | 0.9006 |

### `linear_svm`
| Language | Count | Accuracy | Macro F1 | Weighted F1 |
|---|---:|---:|---:|---:|
| `EN` | 33 | 0.9091 | 0.9089 | 0.9006 |
| `HI` | 34 | 0.9118 | 0.9173 | 0.9124 |
| `HINGLISH` | 33 | 0.9394 | 0.9458 | 0.9409 |
