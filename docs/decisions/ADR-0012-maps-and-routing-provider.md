# ADR-0012: Maps, Places & Routing Provider

- **ADR Number:** `ADR-0012`
- **Title:** Evaluate Mappls as Primary Maps and Routing Provider for India-First Pilot
- **Date:** 2026-12-29
- **Status:** `Proposed`
- **Owner / Approver:** Product Owner (pending formal sign-off)
- **Related PRD Requirements:** `FR-001`, `FR-008`–`FR-011`

## 1. Context
The travel planner requires place search and travel-time estimation (`FR-011`). `PRD.md` lists Google Maps Routes/Places and Mappls as candidates.

## 2. Problem
Which maps/places/routing provider should be evaluated first for the Kolkata pilot?

## 3. Options Considered
- **Option A:** Evaluate Mappls as the primary maps and routing provider for the India-first pilot, verifying developer access, quotas, and terms before implementation.
- **Option B:** Commit to Google Maps Platform immediately.

## 4. Decision
**Proposed (Pending owner approval):** Option A — Evaluate Mappls as the primary maps and routing provider for the India-first pilot; verify developer access, quotas, and terms before implementation.

## 5. Reasons
India-first coverage and alignment with local POI/routing needs, subject to verifying free/developer tier quotas and licensing.

## 6. Consequences
- **Positive:** Focused due diligence for one primary provider behind an adapter.
- **Negative / Trade-offs:** Routing API responses must never be treated as proof a road is open or safe (`FR-015` remains P1).

## 7. Security & Privacy Implications
Keep Mappls API keys server-side; avoid logging user origin/destination coordinates.

## 8. Alternatives Rejected
Immediate Google Maps commitment without Mappls evaluation.

## 9. Related Decisions
`ADR-0007`, `ADR-0013`.

## 10. References
`docs/integrations/INTEGRATION_CONTRACT_TEMPLATE.md`, `Unified_Weather_Travel_Agent_Package/PRD.md`.
