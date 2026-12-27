# Architecture Decision Records (ADRs)

This directory is the authoritative register for approved product, architecture, stack, database, integration, security, and data-governance decisions for the **Unified Weather & Travel Platform (Taap Chetna + Weatherise)**.

Use [`ADR_TEMPLATE.md`](ADR_TEMPLATE.md) when proposing a new decision.

> **Governance rule:** No ADR may be marked `Approved` without explicit approval from the product owner. All decisions listed below are currently **PENDING** — no final vendor, stack, or database decision has been approved yet. `[CODE-OBSERVED]`

---

## Approved ADRs

*None yet.*

---

## Pending Decisions Register

| Proposed ID | Topic | Status | Why It Blocks Implementation |
|---|---|---|---|
| `ADR-0001` | Repository & codebase strategy (`taap-chetna` vs. new monorepo vs. this repo) | `NEEDS REVIEW` | Determines where code lives, branch strategy, and migration path. |
| `ADR-0002` | Client platform & frontend stack (keep React 19 Vite web vs. React Native / Flutter mobile-first) | `NEEDS REVIEW` | Determines UI architecture, offline support, and push-notification approach. |
| `ADR-0003` | Backend framework & modular monolith layout (Express CommonJS vs. NestJS vs. FastAPI) | `NEEDS REVIEW` | Determines API layer, worker topology, and reuse of existing Taap Chetna controllers. |
| `ADR-0004` | Primary database & geospatial engine (MongoDB/Mongoose vs. PostgreSQL + PostGIS) | `NEEDS REVIEW` | Governs trip/itinerary relations, alert-polygon matching, and Taap Chetna migration. |
| `ADR-0005` | Cache & durable job/queue mechanism (e.g., Redis + worker queue vs. managed alternative) | `NEEDS REVIEW` | Required for idempotent alert ingestion and multi-instance caching. |
| `ADR-0006` | Authentication & guest-access policy for consumer weather features | `NEEDS REVIEW` | Determines whether basic weather/search requires login. |
| `ADR-0007` | Pilot geography & launch languages | `NEEDS REVIEW` | Defines official alert feeds, regional closure sources, and localisation scope. |
| `ADR-0008` | Municipal operations & macro ML scope (in MVP, separate tier/deployment, or deferred) | `NEEDS REVIEW` | Governs `/authority`, `/admin`, RBAC boundaries, and ML governance. |
| `ADR-0009` | Shakti assistant brand & tool scope (heat-health only vs. unified assistant) | `NEEDS REVIEW` | Governs system prompts, allowlisted tools, and safety boundaries. |
| `ADR-0010` | Weather provider & fallback policy (IMD vs. Open-Meteo vs. OpenWeather) | `NEEDS REVIEW` | Commercial rights, SLA, freshness, and fallback rules. |
| `ADR-0011` | Official disaster alert sources & conflict policy (NDMA Sachet CAP/RSS) | `NEEDS REVIEW` | Required for `FR-004`–`FR-006` and `FR-013`. |
| `ADR-0012` | Maps, places & routing provider (Google Maps vs. Mappls) | `NEEDS REVIEW` | Required for `FR-011` ETA estimates and place discovery. |
| `ADR-0013` | Regional road-closure & hazard source registry | `NEEDS REVIEW` | Required before P1 verified closure constraints (`FR-015`). |
| `ADR-0014` | Crowd / busyness data source & permitted display classes | `NEEDS REVIEW` | Required before P1 crowd insights (`FR-016`, `FR-017`). |
| `ADR-0015` | Data retention, deletion, consent & location-privacy policy | `NEEDS REVIEW` | Mandatory for health and location data protection. |
| `ADR-0016` | Clinical/public-health governance for heat-risk scoring & emergency alerts | `NEEDS REVIEW` | Required before exposing health guidance to consumers. |
| `ADR-0017` | Hosting, deployment, observability & incident ownership | `NEEDS REVIEW` | Required before staging/production release. |

---

## Numbering & Maintenance

- Name files `ADR-0001-short-kebab-title.md`.
- Keep superseded ADRs in the repository; update their status to `Superseded` and link to the replacement.
- When an ADR changes, update `STATUS.md` and affected documentation in the same pull request.
