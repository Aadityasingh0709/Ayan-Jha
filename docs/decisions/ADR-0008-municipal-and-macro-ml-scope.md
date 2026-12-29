# ADR-0008: Municipal Operations & Macro Heat-Burden ML Scope

- **ADR Number:** `ADR-0008`
- **Title:** Defer Municipal Dashboard, Admin Portal and Macro Heat-Burden ML from Consumer MVP
- **Date:** 2026-12-29
- **Status:** `Proposed`
- **Owner / Approver:** Product Owner (pending formal sign-off)
- **Related PRD Requirements:** Consumer MVP (`FR-001`–`FR-013`, `FR-022`)

## 1. Context
Taap Chetna includes a Municipal Officer Dashboard (`/authority`), Admin Portal (`/admin`), and a macro state-year XGBoost heat-burden service (`ml/`).

## 2. Problem
Should municipal operations and the macro heat-burden ML panel be included in the consumer MVP?

## 3. Options Considered
- **Option A:** Defer Municipal Officer Dashboard, Admin Portal, and macro heat-burden ML from the consumer MVP.
- **Option B:** Include B2G municipal workflows in the consumer MVP.

## 4. Decision
**Proposed (Pending owner approval):** Option A — Defer the Municipal Officer Dashboard, Admin Portal, and macro heat-burden ML from the consumer MVP.

## 5. Reasons
Keeps the consumer MVP focused on everyday weather, heat-health, and travel planning while avoiding B2G governance/clinical complexity.

## 6. Consequences
- **Positive:** Cleaner consumer UX and RBAC boundary; removes `TC-V04`/`TC-V13`/`TC-V14` from consumer MVP critical path.
- **Negative / Trade-offs:** Municipal capabilities remain in the original `taap-chetna` repo until a later phase.

## 7. Security & Privacy Implications
Eliminates municipal officer credential management and public alert broadcasting risks from the consumer MVP.

## 8. Alternatives Rejected
Bundling B2G municipal workflows into the consumer MVP.

## 9. Related Decisions
`ADR-0001`, `ADR-0003`, `ADR-0009`.

## 10. References
`Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_INTEGRATION_ASSESSMENT.md`.
