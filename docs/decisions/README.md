# Architecture Decision Records (ADRs)

This directory is the authoritative register for approved product, architecture, stack, database, integration, security, and data-governance decisions for the **Unified Weather & Travel Platform (Taap Chetna + Weatherise)**.

Use [`ADR_TEMPLATE.md`](ADR_TEMPLATE.md) when proposing a new decision.

> **Governance rule:** No ADR may be marked `Approved` without explicit approval from the product owner. All decisions listed below are currently **PENDING** — no final vendor, stack, or database decision has been approved yet. `[CODE-OBSERVED]`

---

## Approved ADRs

*None yet.*

---

## Pending Decisions Register

| Proposed ID | Topic | Status | Draft File |
|---|---|---|---|
| `ADR-0001` | Repository & codebase strategy (`Ayan-Jha` monorepo; keep `taap-chetna` separate) | `Proposed` | [`ADR-0001-repository-strategy.md`](ADR-0001-repository-strategy.md) |
| `ADR-0002` | Client platform & frontend stack (React 19 + Vite responsive web-first) | `Proposed` | [`ADR-0002-frontend-stack.md`](ADR-0002-frontend-stack.md) |
| `ADR-0003` | Backend framework & internal ML service (Node.js 20 + Express + FastAPI) | `Proposed` | [`ADR-0003-backend-and-ml-service.md`](ADR-0003-backend-and-ml-service.md) |
| `ADR-0004` | Primary database (Retain MongoDB + Mongoose; no initial migration) | `Proposed` | [`ADR-0004-database.md`](ADR-0004-database.md) |
| `ADR-0005` | Cache & durable job/queue mechanism | `NEEDS REVIEW` | *Not drafted yet* |
| `ADR-0006` | Authentication & guest-access policy for consumer weather features | `NEEDS REVIEW` | *Not drafted yet* |
| `ADR-0007` | Pilot geography & launch languages (Kolkata metro; EN/HI/Hinglish) | `Proposed` | [`ADR-0007-pilot-geography-and-languages.md`](ADR-0007-pilot-geography-and-languages.md) |
| `ADR-0008` | Municipal operations & macro ML scope (Defer from consumer MVP) | `Proposed` | [`ADR-0008-municipal-and-macro-ml-scope.md`](ADR-0008-municipal-and-macro-ml-scope.md) |
| `ADR-0009` | Shakti assistant scope & NLP architecture (Traditional ML/BM25/rules; no LLMs) | `Proposed` | [`ADR-0009-shakti-scope-and-nlp-architecture.md`](ADR-0009-shakti-scope-and-nlp-architecture.md) |
| `ADR-0010` | Weather provider & fallback policy (Prefer IMD; Open-Meteo prototype; no OpenWeather) | `Proposed` | [`ADR-0010-weather-providers.md`](ADR-0010-weather-providers.md) |
| `ADR-0011` | Official disaster alert sources (NDMA Sachet CAP/RSS + IMD warnings) | `Proposed` | [`ADR-0011-official-alert-sources.md`](ADR-0011-official-alert-sources.md) |
| `ADR-0012` | Maps, places & routing provider (Evaluate Mappls for India-first pilot) | `Proposed` | [`ADR-0012-maps-and-routing-provider.md`](ADR-0012-maps-and-routing-provider.md) |
| `ADR-0013` | Regional road-closure & hazard source registry | `NEEDS REVIEW` | Required before P1 verified closure constraints (`FR-015`). |
| `ADR-0014` | Crowd / busyness data source & permitted display classes | `NEEDS REVIEW` | Required before P1 crowd insights (`FR-016`, `FR-017`). |
| `ADR-0015` | Data retention, deletion, consent & location-privacy policy | `NEEDS REVIEW` | Mandatory for health and location data protection. |
| `ADR-0016` | Clinical/public-health governance for heat-risk scoring & emergency alerts | `NEEDS REVIEW` | Required before exposing health guidance to consumers. |
| `ADR-0017` | Hosting, deployment, observability & incident ownership | `NEEDS REVIEW` | Required before staging/production release. |
| `ADR-0018` | Conversation state persistence & ownership boundary (Phase 4) | `Proposed` | [`ADR-0018-conversation-state-persistence-and-ownership.md`](ADR-0018-conversation-state-persistence-and-ownership.md) |
| `ADR-0019` | Conversation session TTL, expiration & clarification limits (Phase 4) | `Proposed` | [`ADR-0019-conversation-session-ttl-and-lifecycle.md`](ADR-0019-conversation-session-ttl-and-lifecycle.md) |

---

## Numbering & Maintenance

- Name files `ADR-0001-short-kebab-title.md`.
- Keep superseded ADRs in the repository; update their status to `Superseded` and link to the replacement.
- When an ADR changes, update `STATUS.md` and affected documentation in the same pull request.
