# ADR-0002: Client Platform & Frontend Stack

- **ADR Number:** `ADR-0002`
- **Title:** Retain React 19 + Vite for a Responsive Web-First Application
- **Date:** 2026-12-29
- **Status:** `Proposed`
- **Owner / Approver:** Product Owner (pending formal sign-off)
- **Related PRD Requirements:** `FR-001`–`FR-022`

## 1. Context
`PRD.md` listed mobile-first (React Native / Flutter) as a candidate, while Taap Chetna already uses React 19 + Vite + Tailwind CSS.

## 2. Problem
Which client platform and frontend stack should be used for the MVP?

## 3. Options Considered
- **Option A:** Retain React 19 + Vite for a responsive web-first application.
- **Option B:** Rewrite in React Native or Flutter for native mobile-first.

## 4. Decision
**Proposed (Pending owner approval):** Option A — Retain React 19 + Vite for a responsive web-first application.

## 5. Reasons
Aligns with existing Taap Chetna frontend skills and avoids a costly native rewrite during the student-led MVP.

## 6. Consequences
- **Positive:** Faster MVP delivery and direct UI pattern reuse after audit.
- **Negative / Trade-offs:** Native mobile push (FCM/APNs) and background GPS are scoped down unless a PWA/mobile wrapper is added later.

## 7. Security & Privacy Implications
Browser storage and CORS/CSP must be configured securely; no secrets in `VITE_*` variables.

## 8. Alternatives Rejected
Native React Native / Flutter rewrite for MVP.

## 9. Related Decisions
`ADR-0001`, `ADR-0003`.

## 10. References
`Unified_Weather_Travel_Agent_Package/PRD.md`, `STATUS.md`.
