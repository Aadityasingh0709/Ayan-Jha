# P3-CR-02 Final Review Package — Runtime Retrieval Safety & Independent Verification

**Date:** 2026-12-31  
**Branch:** `pre-commit`  
**Prior Commit:** `d24b4902e038b28415c0d547f810763e80a3db75`  
**Implementation Status:** `P3-CR-02: PASS — INDEPENDENTLY VERIFIED` *(Independent Code Reviewer subagent `660181aa-2183-43c7-b38e-1c3e9e2c3366`, `2026-12-31`; user-facing retrieval integration gate lifted strictly within `DEVELOPMENT_CORPUS_US_CDC_ONLY` / `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION` scope.)*

---

## 1. Original Four Findings & Exact Resolutions

| Finding | Original Defect | Resolution & Exact Files |
|---|---|---|
| **Finding A — Operation-specific rights enforcement** | `check_rights_eligibility()` returned `True` for any `rights_status == "APPROVED"`, allowing commercial reuse and media redistribution without explicit permission. | `ml/src/retrieval/eligibility.py`: `APPROVED` now requires an explicit `allowed_operations` (or `permitted_operations`) list containing the requested `RetrievalOperation` (`TEXT_RETRIEVAL_WITH_ATTRIBUTION`, `TEXT_RETRIEVAL_NO_ATTRIBUTION`, `COMMERCIAL_REUSE`, `MEDIA_REDISTRIBUTION`), plus attribution metadata for `TEXT_RETRIEVAL_WITH_ATTRIBUTION`. `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION` remains restricted strictly to `TEXT_RETRIEVAL_WITH_ATTRIBUTION`. `PENDING`, `RESTRICTED`, `REJECTED`, and unknown states fail closed. |
| **Finding B — Ingestion permission bypass** | `ingest_sources()` only checked `source["ingestion_status"] != "APPROVED_FOR_INGESTION"`, bypassing centralized registry & rights validation. | `ml/src/retrieval/ingestion.py`: `ingest_sources()` now calls `eligible_for_ingestion(source)` and `validate_source(source)` from `ml/src/retrieval/source_registry.py` before reading HTML or creating documents, blocking `PENDING`/`RESTRICTED`/`REJECTED`/incomplete sources and recording structured `excluded_sources` & `excluded_source_count` in `manifest.json`. |
| **Finding C — Conflict detection after top-k truncation & source identity** | `HybridRetriever.search()` ran `detect_conflicts()` only on `top_k` results, and `detect_conflicts()` only skipped identical `(source_id, document_id)` pairs (allowing two documents from the same `source_id` to self-conflict, and not checking `jurisdiction_region`). | `ml/src/retrieval/retriever.py` & `ml/src/retrieval/conflicts.py`: `HybridRetriever.search()` now fuses and evaluates `detect_conflicts(pool_results)` across the broader `pool_k = max(top_k, 50)` eligible candidate pool before truncating ordinary results to `top_k`, while appending any extra conflicting citation chunks needed to explain `CONFLICTING_SOURCES`. `detect_conflicts()` now requires distinct non-empty `source_id`s, matching `jurisdiction`, compatible `jurisdiction_region`, overlapping `valid_from`..`valid_until`, and compatible `audience`. |
| **Finding D — Evidence sufficiency & `NO_ANSWER`** | `HybridRetriever.search()` only checked `max_dense < min_dense_score` when `bm25_hits` was empty, allowing weak BM25-only matches to return `ANSWER_FOUND`. | `ml/src/retrieval/retriever.py`: `HybridRetriever.search()` now enforces `max_dense < min_dense_score` even when `bm25_hits` is non-empty, returning `NO_ANSWER` (`BELOW_EVIDENCE_THRESHOLD`). `min_dense_score=0.25` is explicitly documented as an uncalibrated conservative development heuristic (not a calibrated probability). |

---

## 2. Rights-Permission Matrix

| `rights_status` | `TEXT_RETRIEVAL_WITH_ATTRIBUTION` | `TEXT_RETRIEVAL_NO_ATTRIBUTION` | `COMMERCIAL_REUSE` | `MEDIA_REDISTRIBUTION` |
|---|---|---|---|---|
| `APPROVED` (no `allowed_operations`) | Blocked (fail closed) | Blocked | Blocked | Blocked |
| `APPROVED` (explicit `allowed_operations`) | Permitted iff listed & attribution present | Permitted iff listed | Permitted iff listed | Permitted iff listed |
| `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION` | Permitted iff attribution/publisher present | Blocked | Blocked | Blocked |
| `PENDING` / `RESTRICTED` / `REJECTED` / Unknown | Blocked | Blocked | Blocked | Blocked |

---

## 3. Test & Benchmark Verification Evidence

### A. Targeted Safety & Integration Tests
Command:
```powershell
ml\.venv\Scripts\python.exe -m pytest ml\tests\test_p3_cr_02_safety.py ml\tests\test_phase3_integration.py -v
```
Result: **`12 passed in 0.94s`** (`9` tests in `test_p3_cr_02_safety.py`, `3` tests in `test_phase3_integration.py`).

### B. Full ML Test Suite
Command:
```powershell
ml\.venv\Scripts\python.exe -m pytest ml\tests -v
```
Result: **`78 passed in 22.49s`** (`0` failed, `0` skipped).

### C. Phase 3 Benchmark Regression
Command:
```powershell
ml\.venv\Scripts\python.exe -m ml.src.retrieval.evaluate_phase3
```
Results (`81` eligible queries, `88` CDC chunks, `qrels_reviewed.csv` SHA-256 `cfb37be380bc3a9b...`, `chunks.jsonl` SHA-256 `48890e7bff734572...`):
- `bm25`: `R@5=0.2400`, `R@10=0.4515`, `MRR@10=0.6481`, `nDCG@10=0.4651`
- `dense_e5_small`: `R@5=0.4380`, `R@10=0.8035`, `MRR@10=0.9753`, `nDCG@10=0.7753`
- `hybrid_rrf_k60`: `R@5=0.4336`, `R@10=0.8019`, `MRR@10=0.9877`, `nDCG@10=0.7950`

---

## 4. NO_ANSWER Calibration & Remaining Known Limitations

1. **Calibration Limitation:** Reviewed CDC qrels contain `0` negative-only queries suitable for calibrating a semantic abstention threshold, and RRF scores are rank-fusion scores rather than probabilities. `min_dense_score=0.25` remains an uncalibrated conservative development heuristic.
2. **Conflict Detection Scope:** `detect_conflicts()` operates on explicit `structured_claim` / `structured_claims` metadata (`subject`, `value`, `audience`); free-text contradiction detection without structured claims is not implemented.
3. **Corpus Scope:** The development corpus remains US CDC English-only (`7` documents, `88` chunks); India official sources (IMD, NDMA Sachet) and native Hindi sources remain deferred in `ml/docs/PHASE3_DEFERRED_WORK.md`.
