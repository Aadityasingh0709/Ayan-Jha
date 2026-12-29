# Project Status Tracker

**Project:** Unified Weather & Travel Platform (Taap Chetna + Weatherise)  
**Last updated:** 27 December 2026  
**Current stage:** Phase 0 — Documentation & Engineering Foundation (`IN PROGRESS`)  
**Repository type:** Documentation and engineering-foundation repository (no executable application code yet) `[CODE-OBSERVED]`

> **Status legend:** `NOT STARTED` | `IN PROGRESS` | `BLOCKED` | `NEEDS REVIEW` | `COMPLETED`  
> Nothing may be marked `COMPLETED` without verifiable evidence in this repository.

---

## 1. Existing Assets & Evidence Baseline

| Asset | Location / Reference | Status | Evidence Note |
|---|---|---|---|
| Documentation package | `Unified_Weather_Travel_Agent_Package/` | `COMPLETED` | Present in repo root; read and verified `[CODE-OBSERVED]` |
| Taap Chetna source repository | `https://github.com/Aadityasingh0709/taap-chetna` | `COMPLETED` (Read-Only Audit) | Inspected locally at commit `6c8ffdb2` (`main`); `TC-V01`–`TC-V16` verified in source (`TAAP_CHETNA_IMPLEMENTATION_AUDIT.md`); runtime execution `[NOT VERIFIED]` |
| Weatherise source codebase | Unknown | `NOT VERIFIED` | No codebase present locally; unconfirmed whether any implementation exists |
| Executable app (`frontend/`, `backend/`, `ml/`) | Not present in this repo | `NOT STARTED` | Intentionally not created before stack/repo decisions are approved |

---

## 2. Foundation Documentation Status

| Deliverable | Path | Status | Evidence / Notes |
|---|---|---|---|
| Agent onboarding instructions | `AGENTS.md` | `COMPLETED` | Permanent coding-agent manual created |
| Status tracker | `STATUS.md` | `COMPLETED` | This file |
| Repository hygiene | `.gitignore` | `COMPLETED` | Covers Node, Python, env secrets, IDE, OS, logs, local DBs |
| ADR template & index | `docs/decisions/ADR_TEMPLATE.md`, `docs/decisions/README.md` | `COMPLETED` | Pending decision register populated; no ADRs approved yet |
| Testing strategy | `docs/testing/TEST_STRATEGY.md` | `COMPLETED` | Full test layers & critical journey acceptance criteria |
| Security & privacy policy | `docs/security/SECURITY_AND_PRIVACY.md` | `COMPLETED` | Includes Taap Chetna health-data & prompt-injection safeguards |
| Data provenance & freshness policy | `docs/data/DATA_PROVENANCE_AND_FRESHNESS.md` | `COMPLETED` | Strict classification & metadata contract |
| Integration contract template & index | `docs/integrations/INTEGRATION_CONTRACT_TEMPLATE.md`, `docs/integrations/README.md` | `COMPLETED` | Candidate investigation list; zero approved integrations |
| Environment configuration policy | `docs/engineering/ENVIRONMENT_CONFIGURATION.md` | `COMPLETED` | Policy only; no `.env.example` created because no executable app exists here |
| CI & release strategy | `docs/engineering/CI_AND_RELEASE_STRATEGY.md` | `COMPLETED` | Strategy only; no fake CI workflow created without a toolchain |
| 3-person team execution plan | `docs/engineering/TEAM_WORK_BREAKDOWN.md` | `COMPLETED` | Strictly sequential Phase 0–6 breakdown (FE / BE / ML) |
| Team responsibilities & RACI | `docs/engineering/TEAM_RESPONSIBILITIES.md` | `COMPLETED` | Primary ownership; ML Developer is ML workstream owner |
| Integration workflow | `docs/engineering/INTEGRATION_WORKFLOW.md` | `COMPLETED` | FE ↔ Node.js BE ↔ Python FastAPI ML boundaries |
| Phase acceptance template | `docs/engineering/PHASE_ACCEPTANCE_TEMPLATE.md` | `COMPLETED` | Joint phase-gate sign-off template |
| Dedicated ML workspace (`ml/`) | `ml/README.md`, `ml/phase_plan.md`, `ml/execution.md`, `ml/phase_verification.md` | `COMPLETED` | Directory structure & 6-phase Shakti NLP/ML roadmap (no code/models yet) |
| Implementation readiness report | `Unified_Weather_Travel_Agent_Package/docs/discovery/IMPLEMENTATION_READINESS_REPORT.md` | `COMPLETED` | Based on workspace inspection + dated Taap Chetna snapshot |

---

## 3. Verified Functionality Status

| Capability | Status | Evidence |
|---|---|---|
| Local Weatherise application features | `NOT STARTED` | No application code exists in this repository `[CODE-OBSERVED]` |
| Local Taap Chetna build, lint, tests, APIs | `BLOCKED` | Repository is not checked out locally; cannot verify runtime behaviour `[NOT VERIFIED]` |
| External provider API integrations (IMD, NDMA, Google/Mappls, OpenWeather, crowd) | `NOT STARTED` | Investigation candidates only; none connected or approved `[README-DOCUMENTED]` |

---

## 4. Known Technical Risks (Snapshot-Observed in Taap Chetna)

All items below are from `Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_CONTEXT.md` (`[README-DOCUMENTED]` / `[NOT VERIFIED locally]`):

- **TC-V01 (`HIGH`):** `weatherService.js` silent fallback to Kolkata coordinates (`22.57, 88.36`) when geocoding fails.
- **TC-V02 (`HIGH`):** `getSimulatedWeather()` outage fallback could mislead users if provenance flags are dropped.
- **TC-V03 (`HIGH`):** Out-of-range forecast dates apply deterministic shifts while returning `isLive: true`.
- **TC-V04 (`MEDIUM`):** Municipal ward weather uses heuristic `treeCanopy`/array-index offsets rather than measured ward sensors.
- **TC-V05 / TC-V06 (`HIGH`):** `citizenController.js` supplies hardcoded defaults (`temp=32`, `humidity=65`) and handles one `healthCondition` vs. README's claim of 8 comorbidities; not clinically validated.
- **TC-V07 / TC-V08 (`MEDIUM`):** `aiProvider.js` defaults Groq to `qwen/qwen3.8-27b` (README says Llama 3.3 70B) and lacks automatic Ollama-to-Groq failover.
- **TC-V09 (`CRITICAL`):** Fallback JWT verification secret reported in `shaktiController.js`.
- **TC-V10 / TC-V11 (`HIGH`):** Demo credentials documented in README; auto-seeding runs when `NODE_ENV !== 'production'`.
- **TC-V12 (`MEDIUM`):** `/api/weather/search` parameter mismatch (README `query` vs. controller `req.query.q`).
- **TC-V13 / TC-V14 (`MEDIUM`):** ML model trained on 2001–2014 data while dashboard hardcodes year `2024`; `heatBurdenService.js` reads `weatherData.temp` while `weatherService.js` returns `temperature`.
- **TC-V15 / TC-V16 (`LOW`):** `travelController.js` ignores `travelMode`/`durationHours`; `whatIfController.js` ignores `durationHours`.

---

## 5. Pending Decisions (Blockers to Implementation)

### Product Decisions (`NEEDS REVIEW`)
- Final combined product name and branding.
- Pilot launch geography (city, state, or corridor) and required launch languages.
- Whether basic weather/location search works in guest mode or requires login.
- Whether Municipal Officer Dashboard (`/authority`), Admin Portal (`/admin`), and macro ML panel are in the unified consumer MVP, separate tier/deployment, or deferred.
- Whether **Shakti** remains heat-health-only or becomes the unified everyday + travel assistant.

### Architecture Decisions (`NEEDS REVIEW`)
- Repository strategy: build inside `taap-chetna`, a new monorepo, or this repository.
- Target client platform & stack: keep React 19 (Vite) web app vs. Mobile-first (React Native / Flutter).
- Target backend & database: keep Express (CommonJS) + MongoDB/Mongoose vs. migrate to NestJS/FastAPI + PostgreSQL/PostGIS + Redis/durable queue.
- Data migration & retention policy for existing Taap Chetna user/health/alert records.

### Integration & Safety Decisions (`NEEDS REVIEW`)
- Weather provider selection and commercial rights (IMD vs. Open-Meteo vs. OpenWeather).
- Official disaster alert source approval (NDMA Sachet CAP/RSS) and source-conflict policy.
- Maps, places, and routing provider (Google Maps vs. Mappls).
- Regional road-closure / hazard data sources (required before P1 rerouting).
- Crowd/busyness provider availability, coverage, and licensing (required before P1 crowd insights).
- Clinical / public-health reviewer sign-off on heat-risk formulas, hydration advice, and emergency alert/quiet-hour policies.

---

## 6. Current Implementation Readiness & Phase Gates

**Overall verdict:** `BLOCKED` — **Not ready to begin application feature development.**

| Phase | Name | Status |
|---|---|---|
| **Phase 0** | Repository understanding and planning | `IN PROGRESS` / `BLOCKED` (awaiting local `taap-chetna` checkout & ADRs) |
| **Phase 1** | Architecture, contracts and project foundation | `NOT STARTED` (locked until Phase 0 joint approval) |
| **Phase 2** | Core weather intelligence | `NOT STARTED` (locked until Phase 1 joint approval) |
| **Phase 3** | Taap Chetna and heat-health intelligence | `NOT STARTED` (locked until Phase 2 joint approval) |
| **Phase 4** | Travel discovery and trip planning | `NOT STARTED` (locked until Phase 3 joint approval) |
| **Phase 5** | Smart recommendations, alerts and Shakti | `NOT STARTED` (locked until Phase 4 joint approval) |
| **Phase 6** | Testing, optimisation and release | `NOT STARTED` (locked until Phase 5 joint approval) |

See [`docs/engineering/TEAM_WORK_BREAKDOWN.md`](docs/engineering/TEAM_WORK_BREAKDOWN.md) for assignments and [`docs/engineering/PHASE_ACCEPTANCE_TEMPLATE.md`](docs/engineering/PHASE_ACCEPTANCE_TEMPLATE.md) for joint gate sign-off.

Required before starting Phase 1 implementation:
1. Clone `https://github.com/Aadityasingh0709/taap-chetna` locally and execute a live baseline audit (branch, commit SHA, build, tests, security scan).
2. Resolve the pending decisions in Section 5 and record approved ADRs in `docs/decisions/`.
3. Verify and approve at least the pilot weather, alert, and maps/routing integration contracts in `docs/integrations/`.

---

## 7. Next Recommended Actions

1. **Product owner:** Approve repository strategy, target stack/database, pilot geography, municipal MVP scope, and Shakti's role.
2. **Engineering:** Clone `taap-chetna`, verify `TC-V01`–`TC-V16` against actual source code, and document the live baseline in `Unified_Weather_Travel_Agent_Package/docs/discovery/`.
3. **Architecture:** Create formal ADRs from `docs/decisions/ADR_TEMPLATE.md` for every approved decision.
4. **Integrations:** Complete provider due diligence for IMD, NDMA Sachet, Open-Meteo/OpenWeather, and Google Maps/Mappls using `docs/integrations/INTEGRATION_CONTRACT_TEMPLATE.md`.
5. **Security / Clinical:** Plan remediation for `TC-V09`–`TC-V11` and obtain qualified review of heat-health risk logic before consumer release.
