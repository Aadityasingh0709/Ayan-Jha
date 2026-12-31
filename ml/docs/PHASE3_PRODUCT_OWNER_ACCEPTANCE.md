# Shakti ML Phase 3 — Product Owner Acceptance Record

- **Milestone:** `Phase 3 — Knowledge Retrieval`
- **Decision Date:** `2026-12-31`
- **Decision Status:** **`PASS` — `LIMITED DEVELOPMENT BASELINE — PRODUCT OWNER ACCEPTED SCOPE DEVIATION`**
- **Approver:** `Product Owner`
- **Branch / Base Commit:** `pre-commit` (`2582810858591bec6852ffecd4620ace0079a829`)

> **Important Scope Boundary:** This acceptance applies **only** to the Phase 3 retrieval engineering and benchmark milestone on the `7`-document US CDC development corpus (`88` chunks). It does **not** establish global retrieval readiness, full multilingual source coverage, or production safety.

---

## 1. Accepted Technical Deliverables & Verified Evidence

- **Implementations:** BM25 (`bm25_retriever.py`), Dense (`dense_retriever.py`, `intfloat/multilingual-e5-small`, revision `614241f622f53c4eeff9890bdc4f31cfecc418b3`, fileset SHA-256 `ba20b1c54df9df1f927726b7fff41228c8957a5edb851a84f8cbfd555e532794`), and Hybrid RRF (`k=60`, `bm25_top_k=50`, `dense_top_k=50`, `final_top_k=20`).
- **Development Corpus:** `ml/datasets/phase3/development_corpus/chunks.jsonl` (SHA-256 `48890e7bff734572051198443feda09295f67b93bfe088cf3da55f7b926ee348`), **`7`** US CDC Yellow Book chapters, **`88`** chunks (`EN` only).
- **Qrels Validation & Provenance (`ml/datasets/phase3/qrels_reviewed/qrels_reviewed.csv`, SHA-256 `cfb37be380bc3a9bf7017f582c7a63cd6762f0f74fb4f9e8cf7cc92f8bdcd9d9`):**
  - Validation: **`1,156 / 1,156`** passed (`0` missing, `0` duplicates, `0` malformed, `0` invalid grades).
  - Provenance: `USER_SUBMITTED` = `158` (Batches 01–03), `USER_APPROVED_ASSISTANT_SUGGESTIONS` = `998` (Batches 04–22).
  - Eligibility: **`1,076`** eligible pairs (`81` evaluated queries); **`80`** quarantined (`P3Q-CORR-027-*`: `37` `INVALID_FRAGMENTARY_QUERY`; `P3Q-CORR-028-*`: `43` `QUERY_INTERPRETATION_REVIEW`).
- **Automated Tests:** `ml\.venv\Scripts\python.exe -m pytest ml\tests\test_phase3_annotation.py ml\tests\test_phase3_retrieval.py ml\tests\test_phase3_human_annotation.py ml\tests\test_phase3_integration.py -v` → **`23 passed in 15.24s`**.
- **Reproducible Benchmark Results (`ml/experiments/phase3_eval_2026-12-31/summary.md`, `81` eligible queries against `EN` CDC corpus):**
  - `bm25`: Recall@5 `0.2400`, Recall@10 `0.4515`, MRR@10 `0.6481`, nDCG@10 `0.4651` (`EN`: R@10 `0.6624` / nDCG@10 `0.6803`; `HI`: `0.0000` / `0.0000`; `HINGLISH`: R@10 `0.6920` / nDCG@10 `0.7148`).
  - `dense_e5_small`: Recall@5 `0.4380`, Recall@10 `0.8035`, MRR@10 `0.9753`, nDCG@10 `0.7753` (`EN`: R@10 `0.7016` / nDCG@10 `0.7702`; `HI`: R@10 `1.0000` / nDCG@10 `0.8173`; `HINGLISH`: R@10 `0.7087` / nDCG@10 `0.7384`).
  - `hybrid_rrf_k60`: Recall@5 `0.4336`, Recall@10 `0.8019`, MRR@10 `0.9877`, nDCG@10 `0.7950` (`EN`: R@10 `0.6964` / nDCG@10 `0.7861`; `HI`: R@10 `1.0000` / nDCG@10 `0.8173`; `HINGLISH`: R@10 `0.7092` / nDCG@10 `0.7816`).
  - *Note:* `HI` and `HINGLISH` benchmark metrics were measured cross-lingually against an English-language CDC corpus.

---

## 2. Accepted Scope Deviations & Source Limitations

1. **India-specific sources deferred (not rejected):** IMD and NDMA Sachet integrations are deferred to future work (`ml/docs/PHASE3_DEFERRED_WORK.md`) pending commercial/portal terms (`ADR-0010`, `ADR-0011`).
2. **Global coverage incomplete:** Only `7` US CDC chapters are ingested; global country-by-country coverage is not achieved.
3. **Rights-pending & non-commercial exclusions preserved:** `7` NWS/FEMA PDFs remain excluded (`RIGHTS_PENDING`), and `3` WHO PDFs (`CC BY-NC-SA 3.0 IGO`) remain excluded from any commercial corpus without appropriate permission. The official-source-only policy remains in full force.

---

## 3. Accepted Technical Risk (`P3-CR-02`) & Downstream Gate

- **`P3-CR-02` (`MEDIUM` — Deferred for Development Baseline):** `HybridRetriever.search()` (`ml/src/retrieval/retriever.py`) does **not** yet enforce runtime `jurisdiction`, `rights_status`, or `freshness` filtering, nor return explicit `NO_ANSWER` / `CONFLICTING_SOURCES` envelopes.
- **Status:** `P3-CR-02` remains **OPEN / NOT PASS** in `ml/reviews/PHASE3_CODE_REVIEW.md`. Current `HybridRetriever` is **not production-safe**.
- **Mandatory Downstream Prerequisite:** Phase 4 may begin within its approved conversation-state scope, **but the retrieval pipeline must NOT be integrated or exposed to users until `P3-CR-02` is implemented, tested, and verified.**
