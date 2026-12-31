# P3-CR-02 Implementation Report — Runtime Retrieval Safety & Evidence Handling

**Date:** 2026-12-31  
**Branch:** `pre-commit`  
**Starting Baseline Commit:** `12872e9f8d16e8652904def1c372a6a7e5321570`  
**Status:** `P3-CR-02: PASS — INDEPENDENTLY VERIFIED` *(Independent Reviewer: subagent `660181aa-2183-43c7-b38e-1c3e9e2c3366`, `2026-12-31`. User-facing retrieval integration gate lifted strictly within `DEVELOPMENT_CORPUS_US_CDC_ONLY` / `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION` scope.)*

---

## 1. Root Cause & Defects Addressed

Prior to this change, `HybridRetriever.search()` in `ml/src/retrieval/retriever.py` returned a plain `list[dict]` of top-`k` fused chunks without enforcing runtime source eligibility or abstention/conflict contracts:

1. `HybridRetriever.search()` returned a plain list instead of a typed response envelope.
2. No runtime jurisdiction, operation-specific rights, or freshness/validity filtering was applied during search.
3. `freshness_status()` in `ml/src/retrieval/freshness.py` only checked `next_review_at` and returned `FRESH`, `STALE`, or `UNKNOWN` without `EXPIRED`, `valid_from`/`valid_until`, `validity_status`, `review_interval_days`, or an injectable clock.
4. `build_document_record()` in `ml/src/retrieval/ingestion.py` hardcoded `jurisdiction = "US"`, `freshness_status = "FRESH"`, and `rights_status = "APPROVED_TEXT_ONLY_WITH_ATTRIBUTION"`.
5. `ml/src/retrieval/source_registry.py` checked `rights_status == "APPROVED"` while the approved CDC development corpus uses `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION`.
6. `build_query()` in `ml/src/retrieval/query_builder.py` did not accept or emit a structured `RetrievalContext` jurisdiction filter.
7. `test_freshness_and_no_answer_behavior()` in `ml/tests/test_phase3_integration.py` did not test `HybridRetriever` returning `NO_ANSWER`.

---

## 2. Architecture & Implemented Behavior

### A. Structured Retrieval Contract (`ml/src/retrieval/schemas.py`)
- Added `RetrievalStatus` (`ANSWER_FOUND`, `NO_ANSWER`, `CONFLICTING_SOURCES`).
- Added controlled `RetrievalReasonCode` (`NO_ELIGIBLE_SOURCES`, `NO_RETRIEVAL_CANDIDATES`, `JURISDICTION_UNRESOLVED`, `BELOW_EVIDENCE_THRESHOLD`, `FRESHNESS_REQUIREMENT_NOT_MET`, `RIGHTS_RESTRICTION`, `AUTHORITATIVE_SOURCES_DISAGREE`).
- Added `RetrievalOperation`, `RetrievalContext`, `ExcludedSourceRecord`, `ConflictRecord`, and `RetrievalResponse`.

### B. Centralized Eligibility Policy (`ml/src/retrieval/eligibility.py`, `freshness.py`, `source_registry.py`, `ingestion.py`, `query_builder.py`)
- **Rights (`check_rights_eligibility`):** Operation-specific checks supporting `APPROVED`, `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION` (enforcing attribution presence and blocking non-text/image operations), while failing closed on `RESTRICTED`, `PENDING`, `REJECTED`, and unknown/empty states. Updated `source_registry.py` (`ALLOWED_INGESTION_REUSE_STATUSES`) consistently.
- **Jurisdiction (`check_jurisdiction_eligibility`):** Uses structured `RetrievalContext` (`country_code`, `region`, `requires_jurisdiction_specific_guidance`, `allow_global_sources`) rather than guessing jurisdiction from query text. Global sources are only eligible when explicitly marked global in metadata and allowed by context. When `requires_jurisdiction_specific_guidance=True` and `country_code` is empty, `HybridRetriever.search()` fails closed with `NO_ANSWER` (`JURISDICTION_UNRESOLVED`).
- **Freshness & Validity (`freshness_status`):** Evaluates `validity_status`, `valid_until`, `valid_from`, `next_review_at`, `review_interval_days` + `published_at`/`updated_at`, and evergreen policy (`evergreen_max_age_days=365`), returning `FRESH`, `STALE`, `EXPIRED`, or `UNKNOWN`. Uses an injectable `now` clock for deterministic testing. Missing or malformed dates return `UNKNOWN`, and `retrieved_at` alone never proves freshness. Time-sensitive documents fail closed on `STALE`/`EXPIRED`/`UNKNOWN`.
- **Ingestion & Query Builder:** `build_document_record()` now derives `jurisdiction`, `rights_status`, `validity_status`, and computed `freshness_status` from `source` and `freshness_status(record)` instead of hardcoding values. `build_query()` accepts optional `retrieval_context` to populate `filters["jurisdiction_context"]`.

### C. Pre-Ranking Filtering, `NO_ANSWER`, and `CONFLICTING_SOURCES` (`bm25_retriever.py`, `dense_retriever.py`, `conflicts.py`, `retriever.py`)
- Added optional `allowed_chunk_ids: set[str] | None = None` to both `BM25Retriever.search()` and `DenseRetriever.search()` so ineligible documents are excluded **before** top-`k` ranking and RRF fusion, without rebuilding the dense embedding matrix.
- Excluded candidates are recorded in `RetrievalResponse.excluded_sources` (`document_id`, `chunk_id`, `source_id`, `reason_code`, `detail`) without exposing excluded document text.
- **Abstention (`NO_ANSWER`):** Triggered deterministically on unresolved required jurisdiction, zero eligible documents, zero retrieval candidates, or empty BM25 hits paired with `max_dense_score < min_dense_score` (default `0.25`).
- **Calibration Note:** RRF scores are rank-fusion scores, not calibrated probabilities. The reviewed CDC qrels contain `0` negative-only queries suitable for tuning a semantic abstention threshold, so `min_dense_score=0.25` is an uncalibrated configurable floor and is **not** claimed to be a validated semantic confidence threshold.
- **Conflict Detection (`detect_conflicts`):** Declares `CONFLICTING_SOURCES` (`AUTHORITATIVE_SOURCES_DISAGREE`) only when distinct eligible sources disagree on `structured_claim.value` for the same `subject`, compatible `jurisdiction`, overlapping `valid_from`..`valid_until` windows, and compatible `audience` (or `GENERAL`), preserving both citations in `conflicts` and `results`.

---

## 3. Verification & Benchmark Regression

- **Safety & Integration Tests (`ml/tests/test_p3_cr_02_safety.py`, `ml/tests/test_phase3_integration.py`):** **`12 passed in 0.94s`** (`9` safety tests + `3` integration/regression tests), covering operation-specific rights enforcement (Finding A), `ingest_sources()` centralized eligibility gate (Finding B), pool-level conflict detection below `top_k` & distinct `source_id`/region/window/audience checks (Finding C), weak BM25-only and Dense-only `NO_ANSWER` abstention (Finding D), jurisdiction/freshness edge cases, and BM25/Dense/RRF determinism.
- **Full ML Test Suite:** Executed `ml\.venv\Scripts\python.exe -m pytest ml\tests -v` → **`78 passed in 22.49s`** (`0` failed, `0` skipped).
- **Phase 3 Benchmark Regression (`ml\.venv\Scripts\python.exe -m ml.src.retrieval.evaluate_phase3`):**
  - `bm25`: `q=81`, R@5=`0.2400`, R@10=`0.4515`, MRR@10=`0.6481`, nDCG@10=`0.4651`
  - `dense_e5_small`: `q=81`, R@5=`0.4380`, R@10=`0.8035`, MRR@10=`0.9753`, nDCG@10=`0.7753`
  - `hybrid_rrf_k60`: `q=81`, R@5=`0.4336`, R@10=`0.8019`, MRR@10=`0.9877`, nDCG@10=`0.7950`
  - Frozen qrels and CDC corpus hashes remain unchanged.

---

## 4. Known Limitations

- Conflict detection relies on explicit `structured_claim` metadata (`subject`, `value`, `audience`); free-text contradiction detection without structured claims is not implemented.
- `min_dense_score=0.25` is not empirically calibrated on negative queries because the reviewed CDC qrels contain no negative-only queries.
- The development corpus remains US CDC English-only (`88` chunks); India official sources (IMD, NDMA Sachet) and original-language Hindi sources remain deferred in `ml/docs/PHASE3_DEFERRED_WORK.md`.
- `build_document_record()` does not yet propagate `allowed_operations`; this does not affect `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION` (CDC corpus), but must be added before ingesting generic `APPROVED` sources.
- User-facing retrieval integration is lifted **strictly within `DEVELOPMENT_CORPUS_US_CDC_ONLY` (`US`, `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION`)**. India/global integration remains gated on `ml/docs/PHASE3_DEFERRED_WORK.md` items 3–7.

---

## 5. Changed Files

- `ml/src/retrieval/schemas.py`
- `ml/src/retrieval/freshness.py`
- `ml/src/retrieval/eligibility.py` *(new)*
- `ml/src/retrieval/conflicts.py` *(new)*
- `ml/src/retrieval/bm25_retriever.py`
- `ml/src/retrieval/dense_retriever.py`
- `ml/src/retrieval/source_registry.py`
- `ml/src/retrieval/ingestion.py`
- `ml/src/retrieval/query_builder.py`
- `ml/src/retrieval/retriever.py`
- `ml/tests/test_p3_cr_02_safety.py` *(new)*
- `ml/tests/test_phase3_integration.py`
- `ml/reviews/PHASE3_CODE_REVIEW.md`
- `ml/docs/PHASE3_DEFERRED_WORK.md`
- `ml/phase_verification.md`
- `ml/execution.md`
- `ml/docs/P3_CR_02_IMPLEMENTATION_REPORT.md` *(new)*
