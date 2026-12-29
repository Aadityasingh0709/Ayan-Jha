# ADR-0003: Backend Framework & Internal ML Service

- **ADR Number:** `ADR-0003`
- **Title:** Retain Node.js 20 + Express Backend and Python FastAPI Internal ML Service
- **Date:** 2026-12-29
- **Status:** `Proposed`
- **Owner / Approver:** Product Owner (pending formal sign-off)
- **Related PRD Requirements:** Cross-cutting

## 1. Context
Taap Chetna uses Node.js 20 + Express and a Python FastAPI ML service (`:5001`). `system_design.md` proposed NestJS or FastAPI as candidates.

## 2. Problem
Which backend framework and ML serving architecture should the unified platform use?

## 3. Options Considered
- **Option A:** Retain Node.js 20 + Express as the primary backend and Python FastAPI as the internal ML service.
- **Option B:** Rewrite the backend in NestJS or consolidate everything into Python FastAPI.

## 4. Decision
**Proposed (Pending owner approval):** Option A — Retain Node.js 20 + Express as the primary backend and Python FastAPI as the internal ML service.

## 5. Reasons
Matches the 3-person team's ownership boundaries (`TEAM_RESPONSIBILITIES.md`) and avoids rewriting working Express/FastAPI patterns.

## 6. Consequences
- **Positive:** Clear FE → Node.js BE → internal FastAPI ML boundary.
- **Negative / Trade-offs:** Express modular-monolith boundaries must be enforced by convention and code review.

## 7. Security & Privacy Implications
FastAPI ML service must remain internal-only (never exposed directly to frontend clients).

## 8. Alternatives Rejected
NestJS rewrite (Option B) for MVP.

## 9. Related Decisions
`ADR-0001`, `ADR-0002`, `ADR-0004`, `ADR-0009`.

## 10. References
`docs/engineering/INTEGRATION_WORKFLOW.md`, `docs/engineering/TEAM_RESPONSIBILITIES.md`.
