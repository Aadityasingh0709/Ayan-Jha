# Shakti ML Workstream — Phase Verification & Acceptance

**Allowed Statuses:** `IN PROGRESS` | `PASS` | `FAIL` | `BLOCKED` | `NEEDS REVIEW`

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
- **Status:** `PASS` — `COMPLETED` *(Closed `2026-12-29` — `rules_based_entity_extractor_v1.0.0`, under explicit **Product Owner `OWNER_BULK_ATTESTATION`**; NOT independent row-by-row human annotation)*
- **Deliverables Checklist:** `[x]` Entity schema (`E01`–`E09`) | `[x]` Rule/dictionary extractors (`EN`/`HI`/`HINGLISH`) | `[x]` Normalisers & relative-date/context resolution | `[x]` Bulk-attested reviewed dataset (`967/967`) | `[x]` Leakage-safe evaluation (`ml/experiments/phase2_eval_2026-12-29/summary.md`)
- **Code Review:** `[x]` Verified via automated test suite & Phase 1 integration tests
- **Dataset Validation:** `[x]` Passed (`967` rows, `967/967` approved & linked, `0` omitted, candidate CSV unchanged SHA-256 `C0EAC84BF8C87F1F56E74EDEF4C87180786CB0CAEDC891605CD1404B1CE72FB1`; reviewed CSV `ml/datasets/phase2/shakti_phase2_reviewed_candidates.csv` SHA-256 `FB54A8B1EF070DA15FBB879E623B028058F17305CC4CF57AE901183716B0A7CF`)
- **Unit Tests:** `[x]` `pytest ml/tests -v` → **`22 passed in 12.07s`**
- **Integration Tests:** `[x]` Phase 1 `IntentPredictor` → Phase 2 `extract_entities()` verified without modifying Phase 1 model
- **Actual Metrics (Leakage-safe group split, seed `42`, `dev=774` / `test=193`, `752` groups, `0` leaks):**
  - Held-out test micro: Precision `1.0000`, Recall `1.0000`, F1 `1.0000` (`TP=209, FP=0, FN=0`)
  - By language: `EN` (`95/0/0`), `HI` (`40/0/0`), `HINGLISH` (`74/0/0`)
  - Full 967-row regression: Precision `1.0000`, Recall `1.0000`, F1 `1.0000` (`mismatch_rows=0`)
- **Evidence References:** `ml/datasets/phase2/shakti_phase2_bulk_attestation_audit.md`, `ml/datasets/phase2/shakti_phase2_reviewed_candidates.csv`, `ml/experiments/phase2_eval_2026-12-29/summary.md`
- **Known Limitations:** Candidate entity spans were seeded by the deterministic rules-based extractor and approved via `OWNER_BULK_ATTESTATION` (not independent row-by-row human verification). Metrics verify internal consistency, span alignment, context-aware resolution, and leakage-safe regression — **not** independent real-world extraction accuracy. Independent human-annotated evaluation is deferred to pre-production.
- **Reviewer Approval:** `Product Owner` (`OWNER_BULK_ATTESTATION`, Approval ID `PH2-a6fb7da7-c768-4438-9c63-8904d150651e`, `2026-12-29T15:01:37.529392+00:00`)

---

## Phase 3 — Knowledge Retrieval
- **Status:** `PASS` — `LIMITED DEVELOPMENT BASELINE — PRODUCT OWNER ACCEPTED SCOPE DEVIATION` *(Closed `2026-12-31`; see [`ml/docs/PHASE3_PRODUCT_OWNER_ACCEPTANCE.md`](docs/PHASE3_PRODUCT_OWNER_ACCEPTANCE.md) & [`ml/docs/PHASE3_DEFERRED_WORK.md`](docs/PHASE3_DEFERRED_WORK.md))*
- **Deliverables Checklist:** `[x]` Trusted source registry (`ml/docs/PHASE3_SOURCE_REGISTRY.md`) | `[x]` Ingestion/cleaning (`88` chunks, `7` CDC docs) | `[x]` BM25, Dense (`intfloat/multilingual-e5-small`), & Hybrid RRF (`k=60`) baselines | `[x]` Qrels consolidation & validation (`1,156/1,156` passed) | `[x]` Acceptance & deferred backlog
- **Code Review:** `[x]` Independent review completed ([`ml/reviews/PHASE3_CODE_REVIEW.md`](reviews/PHASE3_CODE_REVIEW.md)) — **`P3-CR-02: PASS — INDEPENDENTLY VERIFIED`** (`ml/docs/P3_CR_02_FINAL_REVIEW_PACKAGE.md`, Reviewer `660181aa-2183-43c7-b38e-1c3e9e2c3366`, `2026-12-31`; `78/78` `ml/tests` passed; user-facing retrieval integration gate lifted strictly within `DEVELOPMENT_CORPUS_US_CDC_ONLY` / `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION` scope)
- **Dataset Validation:** `[x]` Qrels validation **PASSED** (`1,156/1,156` source & reviewed pairs, `0` missing, `0` duplicates, `0` malformed, `0` invalid grades). Provenance: `USER_SUBMITTED` = `158` (Batches 01–03), `USER_APPROVED_ASSISTANT_SUGGESTIONS` = `998` (Batches 04–22). Eligible pairs: **`1,076`** (`81` queries). Quarantined pairs: **`80`** (`P3Q-CORR-027-*`: `37` `INVALID_FRAGMENTARY_QUERY`; `P3Q-CORR-028-*`: `43` `QUERY_INTERPRETATION_REVIEW` — excluded from benchmark, never treated as ordinary negative judgments).
- **Unit Tests:** `[x]` `ml\.venv\Scripts\python.exe -m pytest ml\tests\test_phase3_annotation.py ml\tests\test_phase3_retrieval.py ml\tests\test_phase3_human_annotation.py ml\tests\test_phase3_integration.py -v` → **`23 passed in 15.24s`**
- **Integration Tests:** `[x]` [`ml/experiments/phase3_eval_2026-12-31/INTEGRATION_TEST_REPORT.md`](experiments/phase3_eval_2026-12-31/INTEGRATION_TEST_REPORT.md) (`3/3` integration & metadata regression tests passed)
- **Actual Metrics (`81` eligible queries, `88` chunks / `7` CDC docs, `ml/datasets/phase3/development_corpus/chunks.jsonl` SHA-256 `48890e7bff734572...`, `qrels_reviewed.csv` SHA-256 `cfb37be380bc3a9b...`, reproduced identically post-patch):**
  - `bm25`: Recall@5 `0.2400`, Recall@10 `0.4515`, MRR@10 `0.6481`, nDCG@10 `0.4651` (`EN`: R@10 `0.6624` / nDCG@10 `0.6803`; `HI`: `0.0000` / `0.0000`; `HINGLISH`: R@10 `0.6920` / nDCG@10 `0.7148`)
  - `dense_e5_small` (`intfloat/multilingual-e5-small` rev `614241f622f53c4eeff9890bdc4f31cfecc418b3`): Recall@5 `0.4380`, Recall@10 `0.8035`, MRR@10 `0.9753`, nDCG@10 `0.7753` (`EN`: R@10 `0.7016` / nDCG@10 `0.7702`; `HI`: R@10 `1.0000` / nDCG@10 `0.8173`; `HINGLISH`: R@10 `0.7087` / nDCG@10 `0.7384`)
  - `hybrid_rrf_k60` (`k=60`, `bm25_top_k=50`, `dense_top_k=50`, `final_top_k=20`): Recall@5 `0.4336`, Recall@10 `0.8019`, MRR@10 `0.9877`, nDCG@10 `0.7950` (`EN`: R@10 `0.6964` / nDCG@10 `0.7861`; `HI`: R@10 `1.0000` / nDCG@10 `0.8173`; `HINGLISH`: R@10 `0.7092` / nDCG@10 `0.7816`)
- **Evidence References:** `ml/datasets/phase3/qrels_reviewed/qrels_validation_report.json`, `ml/datasets/phase3/qrels_reviewed/annotation_provenance_report.json`, `ml/experiments/phase3_eval_2026-12-31/summary.md`, `ml/experiments/phase3_eval_2026-12-31/metrics.json`, `ml/reviews/PHASE3_CODE_REVIEW.md`, `ml/docs/PHASE3_SOURCE_COVERAGE_MATRIX.md`, `ml/experiments/phase3_eval_2026-12-31/INTEGRATION_TEST_REPORT.md`
- **Known Limitations:** Development corpus is limited to `7` US CDC chapters (`88` chunks, `EN` only; `HI` and `HINGLISH` metrics were measured cross-lingually against this `EN` corpus); `7` NWS/FEMA PDFs remain `RIGHTS_PENDING` and `3` WHO PDFs are `CC BY-NC-SA 3.0 IGO` (excluded); India official sources (IMD, NDMA Sachet) and global coverage are deferred (`ml/docs/PHASE3_DEFERRED_WORK.md`); `80` pairs (`P3Q-CORR-027-*`, `P3Q-CORR-028-*`) are quarantined; `P3-CR-02` is independently verified (`PASS`) and user-facing retrieval integration is lifted strictly within `DEVELOPMENT_CORPUS_US_CDC_ONLY` / `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION` scope.
- **Reviewer Approval:** `Product Owner` (`LIMITED DEVELOPMENT BASELINE — PRODUCT OWNER ACCEPTED SCOPE DEVIATION`, `2026-12-31`)

---

## Phase 4 — Conversation Management
- **Status:** `IN PROGRESS` *(Phase 4.1–4.4 implemented and independently reviewed `2027-01-01`; `ADR-0018` bounded `SessionStore` abstraction & `ADR-0019` runtime TTL/clarification policy approved `2027-01-01`. Phase 4.5 remains pending; durable persistence remains deferred pending `ADR-0003` & `ADR-0004`.)*
- **Deliverables Checklist:** `[x]` Phase 4.1 State schema & validator (`ml/src/conversation/schemas.py`, `state_validator.py`) | `[x]` Phase 4.2 Follow-up/correction resolver (`ml/src/conversation/followup_resolver.py`, `correction_resolver.py`) | `[x]` Phase 4.3 Clarification manager (`ml/src/conversation/clarification_manager.py`) | `[x]` Phase 4.4 Session TTL & in-memory store (`ml/src/conversation/session_manager.py`) | `[ ]` Phase 4.5 Multi-turn eval & orchestrator
- **Code Review:** `[x]` Independent Phase 4.1 review **PASS** (`519702e7-3b19-4b4e-aa0c-70498ac7adbf`, `2027-01-01`) | `[x]` Independent Phase 4.2 review **PASS** (`9ff7511d-d049-49a3-8413-86cbcb737922`, `2027-01-01`) | `[x]` Independent Phase 4.3 review **PASS** (`be84aa4b-fd8f-4612-8f78-624bc9aafa2c`, `2027-01-01`) | `[x]` Independent Phase 4.3 hardening review **PASS** (`5424e1ee-d21e-40c6-8067-12aad184fcf5`, `2027-01-01`) | `[x]` Independent Phase 4.4 review **PASS** (`90bab3cc-c251-41bf-9a8d-b485954fa259`, `2027-01-01`) | `[x]` Independent Phase 4.4 hardening review **PASS** (`c6102ffc-e221-404d-9de6-53cfdef954e2`, `2027-01-01`) | `[x]` Independent Phase 4.4 expiry/reset review **PASS** (`7e54a0b6-fe19-46c4-b92a-8f5b7ca44ad7`, `2027-01-01`) | `[x]` Independent Phase 4.4 final rotation/reset review **PASS** (`384f9a09-0ab2-4fd1-82f4-2f4abdfb01b7`, `2027-01-01`)
- **Dataset Validation:** `[ ]` Multi-turn test scenarios reviewed
- **Unit Tests:** `[x]` Phase 4.1: `ml\.venv\Scripts\python.exe -m pytest ml\tests\test_phase4_schemas_and_validator.py -v` → **`22 passed`** | `[x]` Phase 4.2: `ml\.venv\Scripts\python.exe -m pytest ml\tests\test_phase4_followup_and_correction.py -v` → **`13 passed`** | `[x]` Phase 4.3 (hardened): `ml\.venv\Scripts\python.exe -m pytest ml\tests\test_phase4_clarification_manager.py -v` → **`12 passed`** | `[x]` Phase 4.4 (final): `ml\.venv\Scripts\python.exe -m pytest ml\tests\test_phase4_session_manager.py -v` → **`28 passed`** | Full ML suite: **`153 passed`** (Phase 4.5 pending)
- **Integration Tests:** `[ ]` Durable persistence boundary deferred pending `ADR-0003` & `ADR-0004`
- **Actual Metrics:** *Not yet measured.*
- **Evidence References:** `ml/docs/PHASE4_CONVERSATION_MANAGEMENT_PLAN.md`, `ml/docs/PHASE4_CONVERSATION_STATE_SCHEMA.md`, `ml/docs/PHASE4_MULTITURN_TEST_PLAN.md`, `docs/decisions/ADR-0018-conversation-state-persistence-and-ownership.md`, `docs/decisions/ADR-0019-conversation-session-ttl-and-lifecycle.md`
- **Known Limitations:** *TBD*
- **Reviewer Approval:** Subphase reviews are complete and independently recorded in `ml/phase_verification.md` and `ml/execution.md`; final Phase 4 acceptance remains pending completion and approval of 4.5.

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
