# Shakti ML Phase 3 — Deferred Work & Pre-Production Backlog

Items below were explicitly deferred when closing Phase 3 as a `LIMITED DEVELOPMENT BASELINE` (`ml/docs/PHASE3_PRODUCT_OWNER_ACCEPTANCE.md`). None of these items are optional for user-facing or production release.

---

| Item | Description | Dependencies | Required Acceptance Evidence | Target Milestone |
|---|---|---|---|---|
| **1. Runtime `HybridRetriever` Safety Filtering (`P3-CR-02`)** | Wire `jurisdiction`, `rights_status == APPROVED`, and `freshness` filtering into `HybridRetriever.search()`. | Phase 3 codebase (`retriever.py`, `freshness.py`) | Automated unit & integration tests verifying expired/unapproved/out-of-jurisdiction chunks are blocked. | **Pre-Phase 5 / Before any user-facing retrieval integration** |
| **2. `NO_ANSWER` & `CONFLICTING_SOURCES` Handling (`P3-CR-02`)** | Return explicit `NO_ANSWER` abstention and `CONFLICTING_SOURCES` metadata when thresholds fail or authorities disagree. | Item 1 (`HybridRetriever` envelope) | Integration tests verifying zero hallucinated answers and preserved dual-source citations on conflicts. | **Pre-Phase 5 / Before any user-facing retrieval integration** |
| **3. India Official-Source Discovery & Rights Verification** | Identify and verify canonical India weather, heat-health, and travel safety sources. | `ADR-0007`, `ADR-0010`, `ADR-0011` | Signed/verified entries in `docs/integrations/` & `PHASE3_SOURCE_COVERAGE_MATRIX.md`. | **Pre-Pilot / Phase 5 Integration** |
| **4. IMD Integration & Commercial/Portal Terms** | Obtain written commercial/API terms and integrate official IMD warnings & heat advisories. | IMD portal access + `ADR-0010` | Completed `docs/integrations/imd.md` contract + ingestion tests. | **Pre-Pilot / Phase 5 Integration** |
| **5. NDMA Sachet CAP/RSS Integration** | Verify feed schema, update/cancellation semantics, and ingest NDMA disaster alerts. | `ADR-0011` | Completed `docs/integrations/ndma_sachet.md` contract + idempotent lifecycle tests. | **Pre-Pilot / Phase 5 Integration** |
| **6. Original-Language Hindi & Regional Source Ingestion** | Ingest official Hindi (`HI`) and regional-language documents so `HI` retrieval does not rely solely on cross-lingual English CDC matching. | Items 3–5 | Native-language corpus manifest + updated BM25/Dense/Hybrid benchmark on `HI` sources. | **Pre-Pilot / Phase 6** |
| **7. Country-by-Country Global Coverage & NWS/FEMA/WHO Clearance** | Clear `RIGHTS_PENDING` on 7 NWS/FEMA PDFs, obtain commercial rights (if needed) for 3 WHO `CC BY-NC-SA 3.0 IGO` PDFs, and expand non-US/non-India coverage. | Rights/legal clearance per agency | Updated `PHASE3_SOURCE_COVERAGE_MATRIX.md` showing `APPROVED` rights before ingestion. | **Post-MVP / Global Expansion** |
