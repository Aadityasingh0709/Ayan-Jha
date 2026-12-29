# ADR-0010: Weather Data Providers & Fallback Policy

- **ADR Number:** `ADR-0010`
- **Title:** Prefer IMD for Official Indian Weather; Use Open-Meteo for Non-Commercial Prototype; No OpenWeather Initially
- **Date:** 2026-12-29
- **Status:** `Proposed`
- **Owner / Approver:** Product Owner (pending formal sign-off)
- **Related PRD Requirements:** `FR-002`, `FR-003`, `FR-022`

## 1. Context
Taap Chetna uses Open-Meteo. `PRD.md` lists IMD APIs and OpenWeather as candidates (noting IMD's 2025 RTI on non-commercial terms).

## 2. Problem
Which weather provider(s) should be targeted for the pilot?

## 3. Options Considered
- **Option A:** Prefer IMD for official Indian weather data; use Open-Meteo for the non-commercial student prototype where required (subject to attribution/usage terms); do not introduce OpenWeather initially.
- **Option B:** Introduce OpenWeather immediately.

## 4. Decision
**Proposed (Pending owner approval):** Option A — Prefer IMD for official Indian weather, use Open-Meteo for the non-commercial student prototype where required, and do not introduce OpenWeather initially.

## 5. Reasons
Avoids unnecessary paid/third-party weather keys while prioritising official Indian meteorological data and preserving Open-Meteo continuity.

## 6. Consequences
- **Positive:** Clear adapter scope (`IMD` + `Open-Meteo`).
- **Negative / Trade-offs:** Commercial/portal terms for IMD and Open-Meteo attribution must be documented in `docs/integrations/` before implementation.

## 7. Security & Privacy Implications
Keep any future IMD credentials server-side; never mask simulated fallback data as live weather (`TC-V02`, `TC-V03`).

## 8. Alternatives Rejected
OpenWeather integration in MVP.

## 9. Related Decisions
`ADR-0007`, `ADR-0011`.

## 10. References
`docs/integrations/README.md`, `docs/data/DATA_PROVENANCE_AND_FRESHNESS.md`.
