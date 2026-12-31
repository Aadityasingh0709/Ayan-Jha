# Shakti Phase 3 — Independent Code Review

**Review Date:** 2026-12-31  
**Branch:** `pre-commit`  
**Scope:** `ml/src/retrieval/` (`source_registry.py`, `ingestion.py`, `chunking.py`, `bm25_retriever.py`, `dense_retriever.py`, `hybrid_fusion.py`, `retriever.py`, `query_builder.py`, `freshness.py`, `qrels_consolidation.py`, `evaluate_phase3.py`)

---

## Findings Summary

| ID | Severity | Component / File | Finding | Recommended Action |
|---|---|---|---|---|
| `P3-CR-01` | `LOW` | `ml/src/retrieval/evaluate_phase3.py` L159 | `dense_model_revision` should be loaded dynamically from `ml/models/embedding/model_metadata.json` (`614241f622f53c4eeff9890bdc4f31cfecc418b3`) rather than hardcoded. | Load `model_metadata.json` in `evaluate_phase3.py` and record `revision` & `fileset_sha256`. |
| `P3-CR-02` | `MEDIUM` | `ml/src/retrieval/retriever.py` L1-L45 | `HybridRetriever.search()` returns top-k fused chunks without applying jurisdiction, rights, or freshness filters, and has no explicit no-answer / conflicting-source abstention envelope. **Status: DEFERRED FOR DEVELOPMENT BASELINE (NOT PASS / NOT PRODUCTION-SAFE).** | **Mandatory prerequisite before user-facing retrieval integration:** Implement and verify runtime `jurisdiction`, `rights_status == APPROVED`, `freshness`, `NO_ANSWER`, and `CONFLICTING_SOURCES` handling (`ml/docs/PHASE3_DEFERRED_WORK.md`). |
| `P3-CR-03` | `LOW` | `ml/src/retrieval/bm25_retriever.py` | BM25 scores `0.0000` on Devanagari Hindi queries against the English-only CDC development corpus (`DEVELOPMENT_CORPUS_US_CDC_ONLY`). | Expected lexical mismatch; rely on `dense_e5_small` / `hybrid_rrf_k60` for cross-lingual `HI` queries until Hindi official sources are ingested. |
| `P3-CR-04` | `INFO` | `ml/src/retrieval/qrels_consolidation.py` | `WORKBOOK_DIR` made configurable (`SHAKTI_PHASE3_WORKBOOK_DIR`), `"REVIEWED"` status supported, batch provenance deterministic (`01-03` `USER_SUBMITTED`, `04-22` `USER_APPROVED_ASSISTANT_SUGGESTIONS`), and `P3Q-CORR-027`/`028` quarantined (`evaluation_eligible=FALSE`). | Verified passing (`1,156/1,156`, `0` malformed). |
| `P3-CR-05` | `INFO` | `ml/src/retrieval/dense_retriever.py` | Uses exact cosine similarity (`np.linalg.norm`, `np.divide(..., where=norms != 0)`) with local-only `multilingual-e5-small` (`local_files_only=True`). | Verified deterministic and offline-safe. |

---

## Component Verification Status

- **Source eligibility & licensing enforcement (`source_registry.py`, `ingestion.py`):** `PASS` (blocks unapproved/non-commercial sources; verified by `test_source_ingestion_requires_authority_and_approved_rights`).
- **Provenance-preserving ingestion & chunking (`ingestion.py`, `chunking.py`):** `PASS` (preserves `document_id`, `source_url`, `jurisdiction`, `freshness`; verified by `test_chunking_preserves_provenance_and_freshness`).
- **BM25, Dense & Hybrid RRF (`bm25_retriever.py`, `dense_retriever.py`, `hybrid_fusion.py`):** `PASS` (deterministic; verified by unit & benchmark tests).
- **Quarantined qrels exclusion (`qrels_consolidation.py`, `evaluate_phase3.py`):** `PASS` (`80` pairs for `P3Q-CORR-027-*` and `P3Q-CORR-028-*` excluded via `evaluation_eligible == 'TRUE'`).
- **Runtime jurisdiction/freshness filtering & no-answer/conflicting-source handling (`retriever.py`):** **`NOT PASS` (`DEFERRED` — `P3-CR-02`)** — accepted by Product Owner for the Phase 3 limited development baseline only; **must be resolved before any user-facing retrieval integration**.
