# ADR-0007: Pilot Geography & Launch Languages

- **ADR Number:** `ADR-0007`
- **Title:** Kolkata Metropolitan Area Pilot with English, Hindi and Hinglish
- **Date:** 2026-12-29
- **Status:** `Proposed`
- **Owner / Approver:** Product Owner (pending formal sign-off)
- **Related PRD Requirements:** `FR-001`–`FR-013`

## 1. Context
An India-first pilot geography and initial language set are required to scope weather, alert, and Shakti NLP datasets.

## 2. Problem
Which region and languages should the MVP pilot target?

## 3. Options Considered
- **Option A:** Kolkata metropolitan area with English, Hindi, and Hinglish support.
- **Option B:** Pan-India multi-state launch with additional regional languages.

## 4. Decision
**Proposed (Pending owner approval):** Option A — Target the Kolkata metropolitan area for the pilot, supporting English, Hindi, and Hinglish.

## 5. Reasons
Matches existing Taap Chetna familiarity/ward context while keeping alert, map, and Shakti Phase 1 datasets bounded and testable.

## 6. Consequences
- **Positive:** Bounded testing of IMD/NDMA feeds and Mappls coverage in one metro region.
- **Negative / Trade-offs:** Must still reject unknown geocodes cleanly (`TC-V01`) and avoid hardcoding Kolkata as a silent fallback.

## 7. Security & Privacy Implications
Minimise precise location storage; manual location search must still work across India when GPS is denied.

## 8. Alternatives Rejected
Pan-India launch before validating regional data coverage.

## 9. Related Decisions
`ADR-0009`, `ADR-0010`, `ADR-0011`, `ADR-0012`.

## 10. References
`Unified_Weather_Travel_Agent_Package/PRD.md`, `ml/phase_plan.md`.
