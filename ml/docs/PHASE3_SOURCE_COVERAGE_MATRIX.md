# Shakti Phase 3 — Source Governance & Coverage Matrix

**Policy:** Official-source-only (`ml/docs/PHASE3_SOURCE_POLICY.md`).  
**Development Corpus vs. Global Readiness:** The current development corpus (`DEVELOPMENT_CORPUS_US_CDC_ONLY`, `7` US CDC Yellow Book chapters, `88` chunks, `EN` only) is a **controlled development/benchmark corpus accepted for the Phase 3 limited development baseline** (`ml/docs/PHASE3_PRODUCT_OWNER_ACCEPTANCE.md`). It does **not** establish global retrieval readiness or multilingual source coverage. India-specific sources (IMD, NDMA Sachet) and global coverage are deferred (`ml/docs/PHASE3_DEFERRED_WORK.md`), not rejected.

---

## Country / Jurisdiction Coverage Matrix

| Country / Jurisdiction | Official Authority | Content Domain | Canonical Source | Language Availability | Authority Verification | Rights / Licence Status | Ingestion Eligibility |
|---|---|---|---|---|---|---|---|
| **United States** | US CDC | Travel health & heat/environmental hazards | CDC Yellow Book (7 approved chapters) | `EN` | Verified | Approved (text-only with attribution/disclaimer) | **ELIGIBLE & INGESTED** (`7` docs, `88` chunks) |
| **United States** | NWS / FEMA | Severe weather & disaster preparedness | 7 NWS/FEMA PDFs (`ml/datasets/phase3/source_pdfs/`) | `EN` | Verified | `RIGHTS_PENDING` | **BLOCKED** (do not ingest until rights cleared) |
| **Global / UN** | WHO | Public health & heat-health | 3 WHO PDFs (`ml/datasets/phase3/source_pdfs/`) | `EN` | Verified | `CC BY-NC-SA 3.0 IGO` (non-commercial only) | **BLOCKED** for commercial corpus |
| **India** | IMD (India Meteorological Dept) | Weather warnings, heatwave advisories | IMD API / official bulletins | `EN` / `HI` | Pending (`ADR-0010`) | Pending commercial/portal terms | **NOT_INGESTED** (awaiting `ADR-0010` & contract) |
| **India** | NDMA | National disaster alerts (CAP/RSS) | NDMA Sachet (`ADR-0011`) | `EN` / `HI` | Pending (`ADR-0011`) | Pending feed contract | **NOT_INGESTED** (awaiting `ADR-0011` & contract) |
| **Other Countries** | National Met / Health Agencies | Local weather, travel & safety | TBD | TBD | `UNVERIFIED` | `UNVERIFIED` | **BLOCKED** |
