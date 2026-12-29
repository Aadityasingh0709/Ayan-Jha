# ADR-0001: Repository & Codebase Strategy

- **ADR Number:** `ADR-0001`
- **Title:** Use Ayan-Jha as Unified Monorepo and Keep Original Taap Chetna Separate
- **Date:** 2026-12-29
- **Status:** `Proposed`
- **Owner / Approver:** Product Owner (pending formal sign-off)
- **Related PRD Requirements:** Cross-cutting

## 1. Context
The project combines Taap Chetna (`https://github.com/Aadityasingh0709/taap-chetna`) with the Weatherise vision. Currently `Ayan-Jha` holds the documentation and engineering foundation.

## 2. Problem
Where should unified application code live, and how should the original Taap Chetna repository be treated?

## 3. Options Considered
- **Option A:** Use `Ayan-Jha` as the unified project monorepo, keeping the original `taap-chetna` repository separate and unmodified, and reusing its components only after local audit.
- **Option B:** Develop directly inside the `taap-chetna` repository.

## 4. Decision
**Proposed (Pending owner approval):** Option A — Use `Ayan-Jha` as the unified project monorepo, keep the original `taap-chetna` repository separate and unmodified, and reuse components only after completing the local audit.

## 5. Reasons
Preserves clean history and governance in `Ayan-Jha` while preventing accidental breakage of the existing Taap Chetna repository.

## 6. Consequences
- **Positive:** Clear monorepo structure (`frontend/`, `backend/`, `ml/`) once Phase 0 passes; original Taap Chetna remains intact.
- **Negative / Trade-offs:** Requires deliberate, audited porting of verified Taap Chetna modules.

## 7. Security & Privacy Implications
Allows security defects (`TC-V09`–`TC-V11`) to be remediated before any code is ported into the unified monorepo.

## 8. Alternatives Rejected
Direct modification of `taap-chetna` (Option B) is deferred/rejected to avoid destabilising the original repo.

## 9. Related Decisions
`ADR-0002`, `ADR-0003`, `ADR-0004`, `ADR-0008`.

## 10. References
`STATUS.md`, `Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_INTEGRATION_ASSESSMENT.md`.
