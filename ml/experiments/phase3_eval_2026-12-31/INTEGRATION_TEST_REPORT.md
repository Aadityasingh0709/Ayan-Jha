# Shakti Phase 3 — Integration Test Report

**Date:** `2026-12-31`  
**Branch:** `pre-commit`  
**Command Executed:**
```powershell
ml\.venv\Scripts\python.exe -m pytest ml\tests\test_phase3_annotation.py ml\tests\test_phase3_retrieval.py ml\tests\test_phase3_human_annotation.py ml\tests\test_phase3_integration.py -v
```

**Actual Outcome:** **`23 passed in 15.24s`** (`0` failed, `0` skipped)

---

## Integration Coverage Summary

| Area | Test(s) | Status | Notes |
|---|---|---|---|
| Source registry & rights enforcement | `test_source_ingestion_requires_authority_and_approved_rights`, `test_initial_document_registry_preserves_pdfs_and_checksums` | `PASS` | Blocks unapproved / non-commercial sources |
| Ingestion → Chunking → Provenance | `test_end_to_end_ingestion_chunking_to_hybrid_retrieval`, `test_chunking_preserves_provenance_and_freshness` | `PASS` | Strips scripts/images; preserves `document_id`, `jurisdiction`, `rights_status` |
| Query construction → BM25 + Dense + Hybrid RRF | `test_end_to_end_ingestion_chunking_to_hybrid_retrieval`, `test_query_builder_uses_intent_and_selected_entities`, `test_dense_exact_cosine_and_rrf` | `PASS` | End-to-end `HYBRID_RRF` fusion verified |
| Freshness & no-answer behavior | `test_freshness_and_no_answer_behavior` | `PASS` | Non-matching tokens return empty/zero-score results; `freshness_status` verified |
| Benchmark metadata & embedding revision | `test_benchmark_metadata_and_embedding_revision_recorded` | `PASS` | Verifies `intfloat/multilingual-e5-small` rev `614241f622f53c4eeff9890bdc4f31cfecc418b3`, `development_corpus/chunks.jsonl`, `rrf_k=60` |
| Runtime `HybridRetriever` jurisdiction/freshness filtering & conflicting-source handling | *(Not yet wired into `HybridRetriever.search()`)* | `OPEN` (`P3-CR-02`) | Flagged in `ml/reviews/PHASE3_CODE_REVIEW.md` |
