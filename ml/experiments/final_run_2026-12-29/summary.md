# Shakti ML Phase 1 — Final Training & Evaluation Report

- **Model Version:** `1.0.0`
- **Selected Model (by Val Macro F1):** `logistic_regression`
- **Dataset:** `shakti_phase1_adjudicated_2026-12-29.csv` (SHA-256: `9811D9F30E7A79C8...`)
- **Adjudication:** `OWNER_BULK_ATTESTATION` by `Product Owner` *(not independent row-by-row review)*
- **Split Counts:** `{'train': 490, 'val': 101, 'test': 100}` (`662` groups, seed `42`)
- **Leakage Audit Passed:** `True` (`0` cross-split conversation/exact/near-dup leaks)

> **Scope Caveat:** Metrics measure performance on the **owner-approved synthetic LLM-generated candidate corpus**, NOT real-world user conversations.

## Candidate Comparison (Trained on `train` split only)

| Candidate | Split | Accuracy | Macro F1 | Weighted F1 | Errors |
|---|---|---:|---:|---:|---:|
| `dummy_most_frequent` | `val` | 0.0891 | 0.0136 | 0.0146 | 92/101 |
| `dummy_most_frequent` | `test` | 0.0900 | 0.0138 | 0.0149 | 91/100 |
| `logistic_regression` | `val` | 0.9307 | 0.9268 | 0.9297 | 7/101 |
| `logistic_regression` | `test` | 0.9200 | 0.9258 | 0.9198 | 8/100 |
| `linear_svm` | `val` | 0.9208 | 0.9165 | 0.9211 | 8/101 |
| `linear_svm` | `test` | 0.9200 | 0.9215 | 0.9167 | 8/100 |

## Final Selected Model (`logistic_regression`, Refit on `train + val`, Held-Out `test`)

- **Accuracy:** `0.9600` (96/100)
- **Macro F1:** `0.9633`
- **Weighted F1:** `0.9604`
- **Uncertainty (predicted_probability_max, threshold `0.35`):** min=`0.1803`, median=`0.7034`, mean=`0.6448`, max=`0.9228`, uncertain=`14/100`

### Per-Language Held-Out Test Performance

| Language | Count | Accuracy | Macro F1 | Weighted F1 |
|---|---:|---:|---:|---:|
| `EN` | 33 | 1.0000 | 1.0000 | 1.0000 |
| `HI` | 34 | 0.9412 | 0.9437 | 0.9403 |
| `HINGLISH` | 33 | 0.9394 | 0.9458 | 0.9409 |

### Held-Out Test Misclassified Examples

| sample_id | lang | true | predicted | text_original |
|---|---|---|---|---|
| `SHK_000012` | `HINGLISH` | `WEATHER_FORECAST` | `TRAVEL_WEATHER` | Parso subah Amritsar mein kitni thand padegi? |
| `SHK_000178` | `HI` | `ACTIVITY_SUGGESTION` | `DESTINATION_DISCOVERY` | वाराणसी में घूमने के लिए सुबह जल्दी का समय अच्छा है क्या? |
| `SHK_000256` | `HI` | `DESTINATION_DISCOVERY` | `PACKING_ADVICE` | पूर्वोत्तर भारत में प्राकृतिक सुंदरता देखने के लिए किन स्थानों की यात्रा करनी चाहिए? |
| `SHK_000414` | `HINGLISH` | `FOLLOW_UP` | `TRAVEL_WEATHER` | Wahan subah ke time zyada thand toh nahi hogi? |

### Sample-Size / Reliability Note
- Each intent has ~`8–9` examples in the held-out test set (`100` total) and each language has ~`33–34` examples. Single-example flips shift per-class F1 noticeably; larger human-authored real-user evaluation sets are recommended before production.
