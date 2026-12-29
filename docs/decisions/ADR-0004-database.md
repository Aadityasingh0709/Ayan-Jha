# ADR-0004: Primary Database & Persistence

- **ADR Number:** `ADR-0004`
- **Title:** Retain MongoDB + Mongoose for Initial Project
- **Date:** 2026-12-29
- **Status:** `Proposed`
- **Owner / Approver:** Product Owner (pending formal sign-off)
- **Related PRD Requirements:** `FR-001`–`FR-022`

## 1. Context
Taap Chetna uses MongoDB + Mongoose. `PRD.md` and `system_design.md` proposed PostgreSQL + PostGIS as a candidate for relational trips and geospatial alert matching.

## 2. Problem
Should the initial project retain MongoDB + Mongoose or migrate to PostgreSQL + PostGIS?

## 3. Options Considered
- **Option A:** Retain MongoDB + Mongoose with no database migration for the initial project.
- **Option B:** Migrate to PostgreSQL + PostGIS before MVP.

## 4. Decision
**Proposed (Pending owner approval):** Option A — Retain MongoDB + Mongoose with no database migration for the initial project.

## 5. Reasons
Avoids migration overhead during initial MVP delivery while leveraging MongoDB `2dsphere` geospatial indexes for alert matching.

## 6. Consequences
- **Positive:** Faster setup and schema continuity for reused Taap Chetna models.
- **Negative / Trade-offs:** Complex polygon intersections and multi-document trip transactions require careful Mongoose/MongoDB design and testing.

## 7. Security & Privacy Implications
Separate `UserPreferences` from optional sensitive `HeatHealthProfile` documents; enforce ownership checks on all queries.

## 8. Alternatives Rejected
Immediate PostgreSQL + PostGIS migration for MVP.

## 9. Related Decisions
`ADR-0001`, `ADR-0003`.

## 10. References
`STATUS.md`, `docs/security/SECURITY_AND_PRIVACY.md`.
