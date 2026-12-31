# Shakti Phase 3 — Independent Code Review

**Review Date:** 2026-12-31  
**Branch:** `pre-commit`  
**Scope:** `ml/src/retrieval/` (`source_registry.py`, `ingestion.py`, `chunking.py`, `bm25_retriever.py`, `dense_retriever.py`, `hybrid_fusion.py`, `retriever.py`, `query_builder.py`, `freshness.py`, `qrels_consolidation.py`, `evaluate_phase3.py`)

---

## Findings Summary

| ID | Severity | Component / File | Finding | Recommended Action |
|---|---|---|---|---|
| `P3-CR-01` | `LOW` | `ml/src/retrieval/evaluate_phase3.py` L159 | `dense_model_revision` should be loaded dynamically from `ml/models/embedding/model_metadata.json` (`614241f622f53c4eeff9890bdc4f31cfecc418b3`) rather than hardcoded. | Load `model_metadata.json` in `evaluate_phase3.py` and record `revision` & `fileset_sha256`. |
| `P3-CR-02` | `MEDIUM` | `ml/src/retrieval/retriever.py`, `eligibility.py`, `freshness.py`, `conflicts.py`, `ingestion.py`, `schemas.py` | Findings A–D resolved (`check_rights_eligibility` operation-level enforcement, `ingest_sources` centralized `eligible_for_ingestion` gate, pool-level `detect_conflicts` before `top_k` truncation with distinct `source_id` & region/window/audience checks, and `max_dense < min_dense_score` applied even with BM25 hits). **Status: `P3-CR-02: PASS — INDEPENDENTLY VERIFIED`** (Reviewer: Independent Code Reviewer subagent `660181aa-2183-43c7-b38e-1c3e9e2c3366`, `2026-12-31`). | User-facing retrieval integration gate lifted **strictly within `DEVELOPMENT_CORPUS_US_CDC_ONLY` (`US`, `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION`)**; propagate `allowed_operations` in `build_document_record()` before onboarding generic `APPROVED` sources. |
| `P3-CR-03` | `LOW` | `ml/src/retrieval/bm25_retriever.py` | BM25 scores `0.0000` on Devanagari Hindi queries against the English-only CDC development corpus (`DEVELOPMENT_CORPUS_US_CDC_ONLY`). | Expected lexical mismatch; rely on `dense_e5_small` / `hybrid_rrf_k60` for cross-lingual `HI` queries until Hindi official sources are ingested. |
| `P3-CR-04` | `INFO` | `ml/src/retrieval/qrels_consolidation.py` | `WORKBOOK_DIR` made configurable (`SHAKTI_PHASE3_WORKBOOK_DIR`), `"REVIEWED"` status supported, batch provenance deterministic (`01-03` `USER_SUBMITTED`, `04-22` `USER_APPROVED_ASSISTANT_SUGGESTIONS`), and `P3Q-CORR-027`/`028` quarantined (`evaluation_eligible=FALSE`). | Verified passing (`1,156/1,156`, `0` malformed). |
| `P3-CR-05` | `INFO` | `ml/src/retrieval/dense_retriever.py` | Uses exact cosine similarity (`np.linalg.norm`, `np.divide(..., where=norms != 0)`) with local-only `multilingual-e5-small` (`local_files_only=True`). | Verified deterministic and offline-safe. |

---

## Component Verification Status

- **Source eligibility & licensing enforcement (`source_registry.py`, `ingestion.py`):** `PASS` (blocks unapproved/non-commercial sources; verified by `test_source_ingestion_requires_authority_and_approved_rights`).
- **Provenance-preserving ingestion & chunking (`ingestion.py`, `chunking.py`):** `PASS` (preserves `document_id`, `source_url`, `jurisdiction`, `freshness`; verified by `test_chunking_preserves_provenance_and_freshness`).
- **BM25, Dense & Hybrid RRF (`bm25_retriever.py`, `dense_retriever.py`, `hybrid_fusion.py`):** `PASS` (deterministic; verified by unit & benchmark tests).
- **Quarantined qrels exclusion (`qrels_consolidation.py`, `evaluate_phase3.py`):** `PASS` (`80` pairs for `P3Q-CORR-027-*` and `P3Q-CORR-028-*` excluded via `evaluation_eligible == 'TRUE'`).
- **Runtime jurisdiction/freshness filtering & no-answer/conflicting-source handling (`retriever.py`, `eligibility.py`, `freshness.py`, `conflicts.py`, `ingestion.py`):** **`P3-CR-02: PASS — INDEPENDENTLY VERIFIED`** — verified by Independent Code Reviewer subagent (`660181aa-2183-43c7-b38e-1c3e9e2c3366`) on `2026-12-31` (`12/12` targeted safety/integration tests passed; `78/78` full `ml/tests` suite passed in `ml\.venv`). User-facing retrieval integration gate lifted **only within `DEVELOPMENT_CORPUS_US_CDC_ONLY` (`US`, `APPROVED_TEXT_ONLY_WITH_ATTRIBUTION`)**.
