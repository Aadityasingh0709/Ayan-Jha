# Shakti ML Workstream — Phase Verification & Acceptance

**Allowed Statuses:** `PASS` | `FAIL` | `BLOCKED` | `NEEDS REVIEW`

> **Progression Rule:** A phase can only be marked `PASS` when all required work has been implemented and verified with **actual executed evidence**. The next phase must **not** start until the previous phase is approved.

---

## Phase 1 — Intent Classification
- **Status:** `NEEDS REVIEW` *(Provisional pipeline implemented & tested under PO exception; NOT `PASS` until human data adjudication completes)*
- **Deliverables Checklist:** `[x]` Intent taxonomy (`[PROPOSED]`) | `[x]` Raw candidate CSV preserved & validated | `[x]` TF-IDF + LR/SVM standalone code | `[x]` Provisional experiment report (`PROVISIONAL_SYNTHETIC_CANDIDATE_EXPERIMENT`) | `[ ]` Human-approved EN/HI/Hinglish dataset
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[x]` Structural validation passed (`691` rows × `29` cols, `0` malformed/missing); `[ ]` Human adjudication `PENDING`
- **Unit Tests:** `[x]` `pytest ml/tests/test_intent_pipeline.py -v` → **`8 passed`** (`13.17s`)
- **Integration Tests:** `N/A` (standalone module)
- **Actual Metrics (Provisional Synthetic Only — seed 42, leakage-safe split):**
  - `logistic_regression`: Val Acc `0.9307` / Macro F1 `0.9268`; Test Acc `0.9200` / Macro F1 `0.9258`
  - `linear_svm`: Val Acc `0.9208` / Macro F1 `0.9165`; Test Acc `0.9200` / Macro F1 `0.9215`
- **Evidence References:** `ml/datasets/processed/data_quality_audit_report.md`, `ml/experiments/provisional_run_2026-12-29/summary.md`, `ml/docs/MODEL_CARD.md`
- **Known Limitations:** Trained on `LLM_GENERATED_UNREVIEWED` synthetic candidates; `35` near-duplicate pairs (`>= 90%`) and `10` repeated target-text groups grouped safely within splits.
- **Reviewer Approval:** *Pending*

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
