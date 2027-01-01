# Shakti ML Workstream — Live Operational Execution Record

**PROJECT STATUS:** `SHAKTI ML PHASE 4 IN PROGRESS (PLANNING & ARCHITECTURE) — PHASE 3 PASS (LIMITED DEVELOPMENT BASELINE, P3-CR-02 PASS WITHIN US CDC SCOPE)` *(Platform Phase 0 remains open/blocked)*
**ACTIVE PHASE:** `PHASE 4 — CONVERSATION MANAGEMENT` (`IN PROGRESS — PLANNING & ARCHITECTURE`)
**PHASE 2 IMPLEMENTATION / VERSION:** `rules_based_entity_extractor_v1.0.0` (`ml/src/entities/extractor.py`)
**PHASE 2 COMPLETION DATE:** `2026-12-29`
**PHASE 2 FINAL DATASET:** `ml/datasets/phase2/shakti_phase2_reviewed_candidates.csv` (`967` records, SHA-256 `FB54A8B1EF070DA15FBB879E623B028058F17305CC4CF57AE901183716B0A7CF`)
**PHASE 2 APPROVAL:** `Product Owner` (`OWNER_BULK_ATTESTATION`, Approval ID `PH2-a6fb7da7-c768-4438-9c63-8904d150651e`, `2026-12-29T15:01:37.529392+00:00`)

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
- `[2026-12-29]` Created a separate 967-record Phase 2 reviewed dataset (`ml/datasets/phase2/shakti_phase2_reviewed_candidates.csv`, SHA-256 `FB54A8B1EF070DA15FBB879E623B028058F17305CC4CF57AE901183716B0A7CF`) through Product Owner bulk attestation (`PH2-a6fb7da7-c768-4438-9c63-8904d150651e`). Candidate dataset remains unchanged (SHA-256 `C0EAC84BF8C87F1F56E74EDEF4C87180786CB0CAEDC891605CD1404B1CE72FB1`).
- `[2026-12-29]` Executed Phase 2 leakage-safe group evaluation (`ml/experiments/phase2_eval_2026-12-29/summary.md`): `dev=774`, `test=193` (`752` groups, `0` cross-split leaks); held-out test micro P/R/F1 `1.0000`/`1.0000`/`1.0000` (`TP=209, FP=0, FN=0`); full 967-row regression P/R/F1 `1.0000`/`1.0000`/`1.0000`.
- `[2026-12-29]` Verified Phase 1 + Phase 2 automated test suite: `pytest ml/tests -v` → **`22 passed in 12.07s`** (Phase 1 model unmodified).
- `[2026-12-29]` Closed **Phase 2 — Entity Extraction** as `COMPLETED` under explicit Product Owner bulk attestation.
- `[2026-12-29]` Reconciled Phase 2 as `PASS — COMPLETED` and set Phase 3 to `IN PROGRESS`.
- `[2026-12-29]` Added the approved Phase 3 source registry and execution package to `ml/docs/`.
- `[2026-12-29]` Implemented provenance schemas, Unicode normalization, BM25, exact local dense cosine retrieval, RRF hybrid fusion, query construction, source eligibility, chunking and freshness policy.
- `[2026-12-29]` Generated 120 unreviewed Phase 3 candidate queries (40 EN, 40 HI, 40 HINGLISH); no candidate qrels are approved.
- `[2026-12-30]` Preserved the 10 official-source PDFs, original manifest and SHA-256 checksums under `ml/datasets/phase3/`.
- `[2026-12-30]` Created a document-level registry and verified publisher, jurisdiction, publication date, licence, reuse and attribution conditions. Seven NWS/FEMA PDFs remain `RIGHTS_PENDING`; three WHO PDFs are CC BY-NC-SA 3.0 IGO and not approved for a commercial corpus.
- `[2026-12-30]` Added and inspected the three CDC Yellow Book URLs and relevant chapter pages. Seven text chapters are approved for text-only ingestion with CDC attribution/disclaimer conditions; all images and third-party materials are excluded.
- `[2026-12-30]` Performed the first controlled CDC-only ingestion of exactly seven approved Yellow Book chapters. Corpus label: `DEVELOPMENT_CORPUS_US_CDC_ONLY`; 7 documents, 88 chunks.
- `[2026-12-30]` Built deterministic BM25 and exact local dense indexes. Dense model: `intfloat/multilingual-e5-small`, revision `614241f622f53c4eeff9890bdc4f31cfecc418b3`, MIT, 384 dimensions.
- `[2026-12-30]` Final BM25/dense/hybrid benchmark remains pending because reviewed relevance judgements do not exist.
- `[2026-12-30]` Froze the evaluation inputs and generated an auditable pooled relevance-annotation workflow for all 120 queries.
- `[2026-12-30]` Generated 1,729 unique query-chunk annotation rows across BM25, dense and hybrid RRF top-10 pools; all rows are PENDING and unreviewed.
- `[2026-12-30]` No relevance grades or human reviewers were fabricated. Benchmarking remains disabled until reviewed judgements exist.
- `[2026-12-30]` Repaired the 120-query evaluation input without altering the original dataset or prior frozen artifacts. The corrected dataset has 40 EN, 40 HI and 40 HINGLISH queries across 40 underlying scenarios, all 12 intent IDs, and explicit static/live separation.
- `[2026-12-30]` Generated a corrected frozen annotation pool with 1,620 unique query-chunk pairs. All rows remain PENDING and unreviewed.
- `[2026-12-31]` Recorded Product Owner Calibration Scenario 001 as `USER_APPROVED_CALIBRATION_STANDARD` (A=3, B=2, C=1, D=0). The decision is separate from relevance annotation; no qrels row was graded or assigned reviewer metadata.
- `[2026-12-31]` Removed unintended leading whitespace from `P3Q-CORR-004-HI` and regenerated affected query, pool, annotation and frozen artifacts.
- `[2026-12-31]` Repaired `ml/src/retrieval/qrels_consolidation.py` (configurable workbook directory, `REVIEWED` status support, batch-based provenance, quarantine of `P3Q-CORR-027-*` and `P3Q-CORR-028-*`), regenerated `ml/datasets/phase3/qrels_reviewed/` (`1,156/1,156` validated, `1,076` eligible, `80` quarantined; `USER_SUBMITTED=158`, `USER_APPROVED_ASSISTANT_SUGGESTIONS=998`), and completed BM25 / Dense (`intfloat/multilingual-e5-small` rev `614241f622f53c4eeff9890bdc4f31cfecc418b3`) / Hybrid RRF (`k=60`) benchmark evaluation (`ml/experiments/phase3_eval_2026-12-31/summary.md`) on `81` eligible queries (`88` chunks / `7` CDC docs, `ml/datasets/phase3/development_corpus/chunks.jsonl`).
- `[2026-12-31]` Verified Phase 3 automated test suite: `pytest ml/tests/test_phase3_annotation.py ml/tests/test_phase3_retrieval.py ml/tests/test_phase3_human_annotation.py -v` → **`20 passed`**.
- `[2026-12-31]` Completed post-patch reproducibility run (`evaluate_phase3.py` dynamically loading `revision=614241f622f53c4eeff9890bdc4f31cfecc418b3` from `model_metadata.json`, identical metrics), independent code review (`ml/reviews/PHASE3_CODE_REVIEW.md`), source coverage matrix (`ml/docs/PHASE3_SOURCE_COVERAGE_MATRIX.md`), and integration/regression tests (`ml/tests/test_phase3_integration.py`, `ml/experiments/phase3_eval_2026-12-31/INTEGRATION_TEST_REPORT.md`) — **`23 passed in 15.24s`**. Phase 3 remains `IN PROGRESS` awaiting Product Owner sign-off.
- `[2026-12-31]` **Product Owner Scope Decision (`ml/docs/PHASE3_PRODUCT_OWNER_ACCEPTANCE.md`):** Closed **Phase 3 — Knowledge Retrieval** as `PASS` (`LIMITED DEVELOPMENT BASELINE — PRODUCT OWNER ACCEPTED SCOPE DEVIATION`). India sources (IMD, NDMA Sachet), global coverage, and `P3-CR-02` (`HybridRetriever` runtime filtering/no-answer/conflicting-source) are tracked in `ml/docs/PHASE3_DEFERRED_WORK.md`; retrieval must not be exposed to users until `P3-CR-02` is resolved.
- `[2026-12-31]` **P3-CR-02 Final Correction & Independent Verification (`ml/docs/P3_CR_02_FINAL_REVIEW_PACKAGE.md`):** Resolved Findings A–D (operation-specific `allowed_operations` on `APPROVED`, `ingest_sources()` centralized `eligible_for_ingestion()` gate, pool-level `detect_conflicts()` before `top_k` truncation with distinct `source_id` & region/window/audience checks, and `max_dense < min_dense_score` applied even with BM25 hits). Verified `12 passed in 0.94s` targeted safety/integration tests, `78 passed in 22.49s` full `ml/tests` suite, and identical Phase 3 benchmark regression (`81` queries). Independent Code Reviewer subagent (`660181aa-2183-43c7-b38e-1c3e9e2c3366`) marked **`P3-CR-02: PASS — INDEPENDENTLY VERIFIED`**; user-facing retrieval integration gate lifted strictly within `DEVELOPMENT_CORPUS_US_CDC_ONLY` (`US`, `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION`) scope.
- `[2027-01-01]` **Phase 4 — Conversation Management Kickoff (Planning & Architecture):** Created `ml/docs/PHASE4_CONVERSATION_MANAGEMENT_PLAN.md`, `ml/docs/PHASE4_CONVERSATION_STATE_SCHEMA.md`, `ml/docs/PHASE4_MULTITURN_TEST_PLAN.md`, `docs/decisions/ADR-0018-conversation-state-persistence-and-ownership.md`, and `docs/decisions/ADR-0019-conversation-session-ttl-and-lifecycle.md`. No Python implementation code written yet; awaiting Product Owner approval to begin Phase 4.1 (`schemas.py` & `state_validator.py`).
- `[2027-01-01]` **Product Owner ADR Decisions (`ADR-0018`, `ADR-0019`):** Approved `ADR-0018` (bounded approval: Python injectable `SessionStore` protocol + `InMemorySessionStore` for unit tests/local dev only; durable persistence owner, production storage technology, and backend-to-ML persistence protocol **deferred** pending `ADR-0003` & `ADR-0004`) and `ADR-0019` (configurable `sliding_ttl_seconds=1800`, `max_session_lifetime_seconds=86400`, `max_clarification_attempts=2`, runtime expiry `now >= expires_at`). **Phase 4.1** (`ml/src/conversation/schemas.py`, `state_validator.py` + unit tests) is **authorized as the next implementation task**; **no Phase 4 implementation code has been written yet**.
- `[2027-01-01]` **Phase 4.1 — Conversation State Schema & Validator Implemented:** Created `ml/src/conversation/__init__.py`, `ml/src/conversation/schemas.py`, `ml/src/conversation/state_validator.py`, and `ml/tests/test_phase4_schemas_and_validator.py`. Independent reviewer (`519702e7-3b19-4b4e-aa0c-70498ac7adbf`) returned **PASS**; applied `re.fullmatch` hardening on ID/topic/SemVer regexes. Phase 4.2 has not started and durable persistence remains deferred pending `ADR-0003`/`ADR-0004`.
- `[2027-01-01]` **Phase 4.2 — Follow-up & Correction Resolver Implemented:** Created `ml/src/conversation/followup_resolver.py`, `ml/src/conversation/correction_resolver.py`, updated `ml/src/conversation/__init__.py`, and added `ml/tests/test_phase4_followup_and_correction.py` (`13 passed in 0.22s`; full ML suite `113 passed in 28.00s`). Independent reviewer (`9ff7511d-d049-49a3-8413-86cbcb737922`) returned **PASS**. Known limits: Phase 2 `E01` location dictionary is finite and defaults to `WEATHER_QUERY_LOCATION` (conservative text-cue mapping used; ambiguous `from`/`to` returns no mutation); superseded values are returned in `SlotUpdateResult.superseded_slots` only (Phase 4.1 schema has no `superseded_history` field). Phase 4.3 has not started and durable persistence remains deferred.

### Known Limitations & Accepted Risks
- Phase 1 & Phase 2 datasets are **synthetic LLM-generated candidate corpora** approved via owner bulk attestation — **not** independent row-by-row human verification, and metrics do not establish real-world user performance.
- Phase 2 entity spans were seeded by the deterministic rules-based baseline; evaluation confirms internal consistency, span offsets, context-aware resolution, and leakage-safe regression, not independent real-world extraction accuracy.
- Independent real-user evaluation and production-like multilingual validation remain deferred to pre-production work.
- Held-out Phase 1 test set has `100` examples (`~8–9` per intent, `~33–34` per language); single-example flips noticeably shift per-class F1.
- `35` Phase 1 near-duplicate pairs (`>= 90%`) and `10` repeated target-text groups were retained and grouped strictly within the same split.

### Next Approved Task
**Phase 4.3 — Clarification Manager (`PENDING SEPARATE PRODUCT OWNER AUTHORIZATION`):** Phase 4.1 (`22` tests) and Phase 4.2 (`13` tests) are implemented and independently verified; Phase 4.3 has not started and durable persistence remains deferred pending `ADR-0003` & `ADR-0004`. *(Phase 3 `P3-CR-02` remains independently verified within `DEVELOPMENT_CORPUS_US_CDC_ONLY`; India/global retrieval readiness remains deferred per `ml/docs/PHASE3_DEFERRED_WORK.md`.)*
