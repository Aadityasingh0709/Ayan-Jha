# Shakti ML Workstream — Live Operational Execution Record

**PROJECT STATUS:** `SHAKTI ML PHASE 1 COMPLETED — PRODUCT OWNER ACCEPTED WITH DOCUMENTED LIMITATIONS` *(Platform Phase 0 remains open/blocked)*
**ACTIVE PHASE:** `PHASE 1 — INTENT CLASSIFICATION` (`COMPLETED`)
**COMPLETED MODEL VERSION:** `v1.0.0` (`logistic_regression`, `ml/models/final/shakti_intent_model_v1.0.0.joblib`)  
**COMPLETION DATE:** `2026-12-29`

> **Governance Disclosure:** Dataset approval (`691/691` rows) was performed via **Product Owner bulk attestation (`OWNER_BULK_ATTESTATION`)** at `2026-12-29T09:43:37.422454+00:00` — **not** independent row-by-row human review. Platform-wide Phase 0 and pending platform ADRs remain unchanged.

---

## Work Log

### Completed Work
- `[2026-12-29]` Established `ml/` directory structure and planning docs.
- `[2026-12-29]` Drafted `ml/docs/INTENT_TAXONOMY.md` and `ml/docs/LABELLING_GUIDELINES.md`.
- `[2026-12-29]` Preserved raw candidate CSV unchanged (`ml/datasets/raw/shakti_phase1_llm_candidates_2026-12-29.csv`, SHA-256 `80D55D12640FCFF74F27C36603A0E35CB6EA6D3A3C84AE66E0E08A86A5CC245E`).
- `[2026-12-29]` Implemented standalone `ml/src/intent/` pipeline (preprocessing, validation, review workflow, leakage-safe splitting, training/eval, inference).
- `[2026-12-29]` Completed **Product Owner bulk adjudication** (`shakti_phase1_adjudicated_2026-12-29.csv`, SHA-256 `9811D9F30E7A...`, `691/691` verified, `0` errors, `2` warnings).
- `[2026-12-29]` Executed **final training, selection, and train+val refit** (`ml/experiments/final_run_2026-12-29/summary.md`):
  - Leakage-safe group split (seed `42`): `train=490`, `val=101`, `test=100` (`662` groups, `0` cross-split leaks).
  - `dummy_most_frequent`: Val Acc `0.0891` / Macro F1 `0.0136`; Test Acc `0.0900` / Macro F1 `0.0138`.
  - `logistic_regression` (**selected by Val Macro F1**): Val Acc `0.9307` / Macro F1 `0.9268`; Test Acc `0.9200` / Macro F1 `0.9258`.
  - `linear_svm`: Val Acc `0.9208` / Macro F1 `0.9165`; Test Acc `0.9200` / Macro F1 `0.9215`.
  - **Final refit (`logistic_regression` v1.0.0 on `train + val`, held-out `test`):** Acc **`0.9600`** (`96/100`), Macro F1 **`0.9633`**, Weighted F1 **`0.9604`** (`EN`: `1.0000`, `HI`: `0.9412`, `HINGLISH`: `0.9394`).
- `[2026-12-29]` Fixed the public prediction entry point to load the final artifact by default with explicit path override and missing-artifact failure.
- `[2026-12-29]` Added explicit malformed-input handling that avoids mislabeling gibberish as `OUT_OF_SCOPE`.
- `[2026-12-29]` Removed pandas dtype warnings and regenerated the final model with the scikit-learn-supported configuration.
- `[2026-12-29]` Executed full pytest suite (`ml/tests/`) after remediation.

### Known Limitations & Accepted Risks
- Dataset is a **synthetic LLM-generated candidate corpus** approved by owner bulk attestation — metrics do not establish real-user generalisation.
- Independent real-user evaluation and production-like multilingual validation remain deferred to pre-production work.
- Held-out test set has `100` examples (`~8–9` per intent, `~33–34` per language); single-example flips noticeably shift per-class F1.
- `35` near-duplicate pairs (`>= 90%`) and `10` repeated target-text groups were retained and grouped strictly within the same split.

### Next Approved Task
Await Product Owner approval before starting **Phase 2 — Entity Extraction**.
