# Shakti ML Phase 2 — Entity Extraction Evaluation Summary

- **Evaluated (UTC):** `2026-12-29T15:08:49.261417+00:00`
- **Implementation:** `rules_based_entity_extractor_v1.0.0`
- **Dataset:** `shakti_phase2_reviewed_candidates.csv` (`967` rows, SHA-256: `FB54A8B1EF070DA1...`)
- **Bulk Approval ID:** `PH2-a6fb7da7-c768-4438-9c63-8904d150651e` (`OWNER_BULK_ATTESTATION`)
- **Leakage-Safe Group Split (seed `42`):** `dev=774`, `test=193` (`752` groups, `leakage_audit_passed=True`)

> **Critical Limitation:** Candidate entity spans were seeded by the deterministic rules-based extractor and approved via Product Owner bulk attestation (OWNER_BULK_ATTESTATION), not independently human-annotated. Therefore these metrics verify schema integrity, span alignment, context-aware consistency, and leakage-safe regression — NOT independent real-world extraction accuracy.

## Held-Out Test Split Micro Metrics
- **Rows:** `193` | **TP/FP/FN:** `209/0/0`
- **Precision:** `1.0000` | **Recall:** `1.0000` | **F1:** `1.0000`

### By Language (Held-Out Test)
| Language | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| `EN` | 95 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| `HI` | 40 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| `HINGLISH` | 74 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |

### By Entity Category (Held-Out Test)
| Entity | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| `E01` (LOCATION) | 64 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| `E02` (DATE_TIME) | 43 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| `E03` (DURATION) | 7 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| `E04` (WEATHER_CONDITION) | 22 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| `E05` (TEMPERATURE) | 28 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| `E06` (TRAVEL_MODE) | 16 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| `E07` (ACTIVITY) | 15 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| `E08` (GROUP_SIZE) | 8 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |
| `E09` (BUDGET) | 6 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 |

### Full Dataset Regression Check (`967` rows)
- **Micro Precision/Recall/F1:** `1.0000` / `1.0000` / `1.0000` (`mismatch_rows=0`)
