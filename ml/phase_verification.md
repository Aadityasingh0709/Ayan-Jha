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
- **Status:** `IN PROGRESS`
- **Deliverables Checklist:** `[ ]` Trusted source registry | `[ ]` Ingestion/cleaning | `[ ]` BM25 baseline | `[ ]` Embeddings justification note
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[ ]` 22 registry candidates plus 10 received PDFs and 3 CDC URLs documented; exactly 7 CDC chapter pages approved and ingested into `DEVELOPMENT_CORPUS_US_CDC_ONLY`; 7 NWS/FEMA PDFs remain rights-pending; 3 WHO PDFs are CC BY-NC-SA 3.0 IGO and not approved for a commercial corpus; 120 candidate queries and 1,729 pooled query-chunk pairs remain PENDING
- **Unit Tests:** `[ ]` Phase 3 retrieval tests implemented; full acceptance gate pending
- **Integration Tests:** `[ ]` Pending
- **Actual Metrics:** *BM25/dense/hybrid benchmark not yet measured on a reviewed qrels set. Frozen evaluation snapshot and pooled annotation files are prepared.*
- **Evidence References:** `ml/docs/PHASE3_SOURCE_REGISTRY.md`, `ml/docs/PHASE3_EXECUTION_PACKAGE.md`, `ml/datasets/phase3/candidate_queries.jsonl`
- **Known Limitations:** PDF ingestion has not started; no dense embedding model revision/checksum has been benchmarked; no reviewed held-out qrels or final metrics exist.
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
