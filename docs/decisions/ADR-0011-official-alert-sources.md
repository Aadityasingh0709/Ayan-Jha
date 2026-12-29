# ADR-0011: Official Disaster & Weather Alert Sources

- **ADR Number:** `ADR-0011`
- **Title:** Use NDMA Sachet CAP/RSS Supplemented by Official IMD Warnings
- **Date:** 2026-12-29
- **Status:** `Proposed`
- **Owner / Approver:** Product Owner (pending formal sign-off)
- **Related PRD Requirements:** `FR-004`, `FR-005`, `FR-006`, `FR-013`

## 1. Context
Taap Chetna currently only supports officer-authored DB alerts and lacks official disaster alert ingestion.

## 2. Problem
Which official alert sources should be integrated for `FR-004`–`FR-006` and `FR-013`?

## 3. Options Considered
- **Option A:** Use NDMA Sachet CAP/RSS as the national disaster-alert source, supplemented by official IMD warnings, preserving source, issue time, and validity metadata.
- **Option B:** Rely only on user/local alerts.

## 4. Decision
**Proposed (Pending owner approval):** Option A — Use NDMA Sachet CAP/RSS supplemented by official IMD warnings, preserving full provenance metadata.

## 5. Reasons
Provides authoritative Indian disaster and weather warnings with structured CAP/RSS semantics.

## 6. Consequences
- **Positive:** Supports polygon/admin-area matching and official severity preservation.
- **Negative / Trade-offs:** Requires feed contract verification, idempotent ingestion, and explicit stale-feed handling (`"Unable to refresh official alerts"`).

## 7. Security & Privacy Implications
Validate external XML/RSS payloads strictly; never reinterpret official severity or fabricate instructions.

## 8. Alternatives Rejected
Unofficial or non-verified alert sources.

## 9. Related Decisions
`ADR-0007`, `ADR-0010`.

## 10. References
`docs/data/DATA_PROVENANCE_AND_FRESHNESS.md`, `docs/integrations/README.md`.
