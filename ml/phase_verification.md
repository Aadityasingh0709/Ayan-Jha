# Shakti ML Workstream — Phase Verification & Acceptance

**Allowed Statuses:** `PASS` | `FAIL` | `BLOCKED` | `NEEDS REVIEW`

> **Progression Rule:** A phase can only be marked `PASS` when all required work has been implemented and verified with **actual executed evidence**. The next phase must **not** start until the previous phase is approved.

---

## Phase 1 — Intent Classification
- **Status:** `PASS` — `COMPLETED` *(Closed `2026-12-29` — Model `v1.0.0`, under explicit **Product Owner `OWNER_BULK_ATTESTATION` acceptance**; NOT independent row-by-row review)*
- **Deliverables Checklist:** `[x]` Intent taxonomy | `[x]` Raw candidate CSV preserved unchanged | `[x]` Adjudicated CSV (`691/691` bulk-approved) | `[x]` TF-IDF + Dummy/LR/SVM code & final refit model (`ml/models/final/shakti_intent_model_v1.0.0.joblib`) | `[x]` Final evaluation report (`ml/experiments/final_run_2026-12-29/summary.md`)
- **Code Review:** `[x]` Reviewed & verified via automated tests
- **Dataset Validation:** `[x]` Passed (`691` rows, `691` unique `sample_id`s, `0` errors, `2` warnings: `35` near-dup pairs + `10` repeated target-text groups kept intact & grouped across splits)
- **Unit Tests:** `[x]` `pytest ml/tests -v` → **`11 passed`**
- **Integration Tests:** `N/A` (standalone module)
- **Actual Metrics (Leakage-safe group split, seed `42`, owner-approved synthetic corpus):**
  - `dummy_most_frequent`: Val Acc `0.0891` / Macro F1 `0.0136`; Test Acc `0.0900` / Macro F1 `0.0138`
  - `logistic_regression` (selected): Val Acc `0.9307` / Macro F1 `0.9268`; Test Acc `0.9200` / Macro F1 `0.9258`
  - `linear_svm`: Val Acc `0.9208` / Macro F1 `0.9165`; Test Acc `0.9200` / Macro F1 `0.9215`
  - **Final refit (`logistic_regression` v1.0.0 on `train+val`, held-out `test`):** Acc **`0.9600`**, Macro F1 **`0.9633`**, Weighted F1 **`0.9604`** (`EN`: `1.0000`, `HI`: `0.9412`, `HINGLISH`: `0.9394`, `4/100` errors)
- **Evidence References:** `ml/datasets/processed/adjudicated_validation_report.md`, `ml/experiments/final_run_2026-12-29/summary.md`, `ml/models/final/model_metadata.json`
- **Known Limitations:** Synthetic LLM-generated corpus approved via `OWNER_BULK_ATTESTATION` (not independent row-by-row review); small test set (`100` rows); metrics do not establish real-world user performance.
- **Reviewer Approval:** `Product Owner` (`OWNER_BULK_ATTESTATION`, `2026-12-29T09:43:37.422454+00:00`)
- **Product Owner Acceptance Document:** [`ml/docs/PHASE1_PRODUCT_OWNER_ACCEPTANCE.md`](docs/PHASE1_PRODUCT_OWNER_ACCEPTANCE.md)
- **Acceptance Table:** 12-intent taxonomy PASS; original dataset preservation PASS; dataset structure PASS; bulk attestation ACCEPTED / WAIVED from independent row review; independent row-by-row annotation explicitly NOT CLAIMED; leakage-safe evaluation PASS; reproducible training PASS; final serialization PASS; public final-model inference PASS; UNKNOWN/OUT_OF_SCOPE handling PASS; automated tests PASS; real-user generalisation DEFERRED — PRODUCTION VALIDATION.
- **Scope Statement:** Phase 1 is a development and engineering milestone, not a production-validation certification.

---

## Phase 2 — Entity Extraction
- **Status:** `BLOCKED` (Locked until Phase 1 `PASS`)
- **Deliverables Checklist:** `[ ]` Entity schema | `[ ]` Rule/dictionary extractors | `[ ]` Normalisers | `[ ]` Annotated eval set
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[ ]` Pending
- **Unit Tests:** `[ ]` Pending
- **Integration Tests:** `[ ]` Schema compatibility with Backend
- **Actual Metrics:** *Not yet measured.*
- **Evidence References:** *None yet.*
- **Known Limitations:** *TBD*
- **Reviewer Approval:** *Pending*

---

## Phase 3 — Knowledge Retrieval
- **Status:** `BLOCKED` (Locked until Phase 2 `PASS`)
- **Deliverables Checklist:** `[ ]` Trusted source registry | `[ ]` Ingestion/cleaning | `[ ]` BM25 baseline | `[ ]` Embeddings justification note
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[ ]` Source URLs, dates & freshness verified
- **Unit Tests:** `[ ]` Pending
- **Integration Tests:** `[ ]` Pending
- **Actual Metrics:** *Not yet measured.*
- **Evidence References:** *None yet.*
- **Known Limitations:** *TBD*
- **Reviewer Approval:** *Pending*

---

## Phase 4 — Conversation Management
- **Status:** `BLOCKED` (Locked until Phase 3 `PASS`)
- **Deliverables Checklist:** `[ ]` State schema | `[ ]` Follow-up/correction resolver | `[ ]` Clarification prompts | `[ ]` Session TTL
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[ ]` Multi-turn test scenarios reviewed
- **Unit Tests:** `[ ]` Pending
- **Integration Tests:** `[ ]` Backend session boundary
- **Actual Metrics:** *Not yet measured.*
- **Evidence References:** *None yet.*
- **Known Limitations:** *TBD*
- **Reviewer Approval:** *Pending*

---

## Phase 5 — Response Generation Engine
- **Status:** `BLOCKED` (Locked until Phase 4 `PASS`)
- **Deliverables Checklist:** `[ ]` Pipeline integration | `[ ]` EN/HI/Hinglish templates | `[ ]` FastAPI contract | `[ ]` Unavailable/fallback handling
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[ ]` Pending
- **Unit Tests:** `[ ]` Pending
- **Integration Tests:** `[ ]` Node.js Backend ↔ FastAPI ML contract verified
- **Actual Metrics:** *Not yet measured.*
- **Evidence References:** *None yet.*
- **Known Limitations:** *TBD*
- **Reviewer Approval:** *Pending*

---

## Phase 6 — Testing and Evaluation
- **Status:** `BLOCKED` (Locked until Phase 5 `PASS`)
- **Deliverables Checklist:** `[ ]` Independent test set | `[ ]` E2E & typo/language tests | `[ ]` Latency benchmark | `[ ]` Final limitations log
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[ ]` Held-out independence verified
- **Unit Tests:** `[ ]` Pending
- **Integration Tests:** `[ ]` Full FE → BE → ML E2E verified
- **Actual Metrics:** *Not yet measured.*
- **Evidence References:** *None yet.*
- **Known Limitations:** *TBD*
- **Reviewer Approval:** *Pending*
