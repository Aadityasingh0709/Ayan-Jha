# Implementation Readiness Report — Unified Taap Chetna + Weatherise Platform

**Date:** 26 December 2026  
**Workspace Inspected (original snapshot):** `c:\Users\HP\OneDrive\Desktop\ayan jha`  
**Status:** Discovery / Onboarding Audit Complete — **NOT READY FOR IMPLEMENTATION** (Blocked on local repository checkout and product/architecture decisions)

> **Update Note (27 December 2026):** This documentation package has since been committed to GitHub (`https://github.com/Aadityasingh0709/Ayan-Jha.git`) and is checked out as a Git repository (current active branch: `kj`). The original 26 December 2026 snapshot notes below are preserved verbatim for provenance. All core readiness blockers remain **unchanged**: neither the `taap-chetna` source repository nor any Weatherise source code is present here, and the stack, provider, and governance decisions remain unresolved.

---

## 1. Executive Summary

### Facts
- The local workspace (`c:\Users\HP\OneDrive\Desktop\ayan jha`) contains **only** the documentation package `Unified_Weather_Travel_Agent_Package/`.
- No Git repository is initialized or checked out in the workspace (`git status` and `git rev-parse HEAD` returned `fatal: not a git repository`).
- Neither the existing **Taap Chetna** repository (`https://github.com/Aadityasingh0709/taap-chetna`) nor any **Weatherise** source code is present locally.
- Consequently, no local build, lint, test suite, database migration check, or runtime API/UI verification could be executed.
- All findings regarding Taap Chetna's implementation in this report are grounded in the dated evidence snapshot (`docs/taap-chetna/TAAP_CHETNA_CONTEXT.md`, `docs/taap-chetna/TAAP_CHETNA_INTEGRATION_ASSESSMENT.md`, and `docs/taap-chetna/TAAP_CHETNA_REPOSITORY_README.md`) inspected on 26 December 2026, and are explicitly separated from unverified claims.

### Readiness Verdict
**Not Ready to Begin Development.** Three hard blockers must be resolved before Phase 1 coding can safely start:
1. **Missing Local Codebase:** Clone or provide local access to `taap-chetna` (and any existing Weatherise code, if any exists) and run a live local build/test audit.
2. **Unresolved Core Architecture & Stack Decisions:** Decide between evolving the existing React 19 + Node/Express + MongoDB + FastAPI stack versus adopting the PRD/`system_design.md` candidate stack (Mobile-first React Native/Flutter + PostgreSQL/PostGIS + Redis/durable queue).
3. **Unresolved Provider, Safety, and Scope Decisions:** Confirm pilot geography, commercial provider approvals (IMD, NDMA Sachet, Google Maps/Mappls, OpenWeather/Open-Meteo), municipal portal inclusion in MVP, and clinical/public-health validation of heat-health formulas.

---

## 2. Product Understanding

### Unified Vision
The unified platform combines **Taap Chetna** (hyperlocal heat-health intelligence, personal vulnerability estimation, diurnal activity shifting, and municipal heat command) with **Weatherise** (an everyday weather companion and weather-aware travel planner). Rather than placing a weather app and a travel app side by side, the platform is intended to operate as a **single connected decision-support system** sharing user context, location, weather, official alerts, and provenance metadata.

### Two Interconnected Modes
1. **Everyday Mode (Daily Utility):**
   - Actionable weather intelligence (current conditions, hourly/daily forecasts, freshness and source labels).
   - Location-based official advisories and emergency alerts.
   - Rule-based daily activity planning and timing suggestions (building on Taap Chetna's What-If concept).
   - Practical clothing, hydration, and carry recommendations.
   - Optional Taap Chetna heat-health personal risk assessment.
2. **Travel Mode (Trip & Disruption Assistance):**
   - Trip creation, destination discovery, and day-wise itinerary editing.
   - Weather-aware activity scheduling and route/travel-time estimation.
   - Thermal transition awareness between origin and destination (existing Taap Chetna capability).
   - Smart packing checklists driven by destination, dates, forecast, and planned activities.
   - Crowd intelligence with strict data-class labelling (live vs. historical vs. estimated vs. unavailable) in Phase 2/P1.
   - Disruption awareness (P0 alert-to-trip matching) and adaptive itinerary proposals with user approval and verified closure constraints (P1).

### Core Product & Safety Principles
- **Safety before convenience:** Never optimise routes or itineraries at the expense of verified safety constraints.
- **Data honesty & provenance:** Never present forecasts as observations, simulated weather as live weather, heuristic ward offsets as measured sensors, or routing API paths as proof a road is open/safe.
- **User control:** Material itinerary changes require explicit user approval.
- **Deterministic safety logic:** LLMs (including Shakti) may explain and structure user inputs, but must never invent weather, alerts, closures, opening hours, crowd counts, or medical diagnoses.

---

## 3. Existing Repository Overview

### Local Workspace Status
- **Path:** `c:\Users\HP\OneDrive\Desktop\ayan jha`
- **Git Branch / Commit SHA / Working Tree:** N/A — not a Git repository.
- **Contents:** Only `Unified_Weather_Travel_Agent_Package/` (PRD, `plan.md`, `system_design.md`, `README.md`, `AGENT_ONBOARDING_PROMPT.md`, `PACKAGE_MANIFEST.md`, `system_architecture.png`, and `docs/`).

### Required Local Checkout
Per `docs/taap-chetna/SOURCE_NOTE.md` and `TAAP_CHETNA_CONTEXT.md`:
- **Taap Chetna Repository:** `https://github.com/Aadityasingh0709/taap-chetna` (branch `main` was inspected via GitHub raw files on 26 December 2026).
- **Weatherise Repository:** Unconfirmed whether any Weatherise codebase exists or if it is currently a product concept only (`PRD.md`, `plan.md` Section 3).

### Documented & Snapshot-Observed Repository Structure (Taap Chetna)
`[DOCUMENTED]` / `[CODE-OBSERVED in snapshot]` (not locally verified):
- `frontend/` — React 19 + Vite SPA (`src/App.jsx`, `src/components/`, `src/components/shakti/`, `src/context/`, `src/services/api.js`, `src/data/`).
- `backend/` — Node.js Express CommonJS API (`index.js`, `config/db.js`, `config/seed.js`, `controllers/`, `middleware/`, `models/`, `routes/`, `services/`, `scripts/run_shakti_live_tests.js`).
- `ml/` — Python FastAPI ML inference service (`serve.py`, `train_pipeline.py`, `data/`, `models/`, `scripts/`, `utils/`).
- Root files — `package.json` (`concurrently` dev runner), `start-all.bat`, `ML_REPORT.md`, `README.md`.

---

## 4. Existing Technology Stack

All stack details below are `[DOCUMENTED]` / `[CODE-OBSERVED in snapshot]` from `TAAP_CHETNA_CONTEXT.md` and `TAAP_CHETNA_REPOSITORY_README.md`; `[NOT VERIFIED]` against local lockfiles or running services.

| Layer | Taap Chetna Existing Stack | Proposed in `PRD.md` / `system_design.md` | Status / Conflict |
|---|---|---|---|
| **Frontend / Client** | React `^19.2.8`, Vite `^8.3.0`, Tailwind CSS `^4.3.3`, React Router `^7.18.4`, Leaflet `^1.9.4`, React-Leaflet `^5.0.0`, Recharts `^3.10.1` | Mobile-first (React Native + TypeScript or Flutter); Web companion (Next.js or Flutter Web) to be evaluated | **Conflict / Open Decision:** Web SPA exists; mobile-first is proposed but unapproved. |
| **Backend API** | Node.js 20 LTS, Express `^4.19.2` (CommonJS), Axios, `helmet`, `morgan` | Modular monolith (NestJS/Node.js or Python FastAPI) + separate ingestion workers | **Conflict / Open Decision:** Existing Express CommonJS vs. proposed NestJS/FastAPI modular monolith. |
| **Database** | MongoDB via Mongoose `^8.5.2` | Relational + geospatial store (PostgreSQL + PostGIS as candidate) | **Conflict / Open Decision:** MongoDB vs. PostgreSQL + PostGIS for trip/alert geospatial matching. |
| **Cache / Queue** | Process-local in-memory `Map` cache (5-min weather TTL) | Distributed cache + durable queue/jobs (Redis mentioned as option) | **Gap:** In-memory cache is not durable or multi-instance safe. |
| **Authentication** | JWT (`jsonwebtoken`) + `bcryptjs`, RBAC (`CITIZEN`, `MUNICIPAL_OFFICER`, `SYSTEM_ADMIN`) | Account model & basic weather auth requirement unresolved | **Conflict / Open Decision:** Existing RBAC vs. whether consumer weather requires login. |
| **ML Subsystem** | Python 3.10+, FastAPI, Uvicorn, XGBoost, scikit-learn, pandas, NumPy, joblib (`:5001`) | Isolated ML service retained only if municipal scope is approved | **Compatible** if isolated, but scope/governance is open. |
| **Conversational AI** | Local Ollama (`Qwen3 4B`) & Groq (`groq-sdk`, code default `qwen/qwen3.8-27b`) | Hosted LLM API or self-hosted for bounded language tasks | **Mismatch:** README states Llama 3.3 70B; code defaults to `qwen/qwen3.8-27b`. |
| **Weather & Geo** | Open-Meteo API, OSM Nominatim (`countrycodes=in`) | IMD APIs, NDMA Sachet RSS/CAP, OpenWeather, Google Maps / Mappls | **Gap:** None of the PRD candidate providers are integrated yet. |

---

## 5. Feature-by-Feature Implementation Audit

Classification legend:
- **Verified and implemented:** Confirmed via local code + executed tests (none possible locally without checkout).
- **Partially implemented:** Code observed in snapshot, but has significant gaps, bugs, or scope limits.
- **Documented but not verified:** Described in README/context, not confirmed in local execution.
- **Missing or not implemented:** Required by PRD, no implementation evidenced.
- **Conflicting or outdated:** Code, README, and/or PRD disagree.
- **Requires product-owner clarification:** Scope, authority, or ownership is undecided.

| Feature / Capability | Evidence & Status | Classification | Notes & References |
|---|---|---|---|
| **Location search & reverse geocoding** | `[CODE-OBSERVED in snapshot]` `backend/services/weatherService.js`, `backend/controllers/weatherController.js` (`/api/weather/search`, `/api/weather/reverse`), `PlaceSearchInput.jsx` | **Partially implemented** / **Conflicting or outdated** | Uses OSM Nominatim (`countrycodes=in`) + Open-Meteo fallback. **Defect (TC-V01):** `fetchLiveWeather()` defaults to Kolkata (`22.57, 88.36`) on unresolved geocode. **Mismatch (TC-V12):** README documents `query=...`, controller reads `req.query.q`. |
| **Current weather & forecast** | `[CODE-OBSERVED in snapshot]` `weatherService.js`, `/api/weather/current`, `/api/weather/forecast` | **Partially implemented** | Calls Open-Meteo; computes Heat Index & wet-bulb estimate; 5-min in-memory cache. **Defects (TC-V02, TC-V03):** Outage returns `getSimulatedWeather()`; out-of-range dates return deterministic shifts with `isLive: true`. |
| **Personal heat-risk assessment** | `[CODE-OBSERVED in snapshot]` `backend/controllers/citizenController.js`, `CitizenProfile.js`, `PersonalRiskCalculator.jsx`, `/api/citizen/calculate-risk` | **Partially implemented** / **Conflicting or outdated** | Heuristic score (10–100) -> LOW/MODERATE/HIGH/EXTREME. **Gaps (TC-V05, TC-V06):** Defaults to `temp=32, humidity=65` if omitted; accepts 1 `healthCondition` vs. README's "8 comorbidities"; not clinically validated. |
| **What-If activity time-window planner** | `[CODE-OBSERVED in snapshot]` `backend/controllers/whatIfController.js`, `weatherService.evaluateTimeSlots()`, `WhatIfPlanner.jsx`, `/api/whatif/compare` | **Partially implemented** | Ranks candidate start hours by lowest heat index. **Gap (TC-V16):** Accepts `durationHours` but does not pass it to `evaluateTimeSlots()`. |
| **Travel thermal transition analyser** | `[CODE-OBSERVED in snapshot]` `backend/controllers/travelController.js`, `weatherService.compareLocations()`, `TravelRiskAnalyzer.jsx`, `/api/travel/check` | **Partially implemented** | Compares origin vs. destination heat metrics. **Gap (TC-V15):** `travelMode` and `durationHours` are not used in `compareLocations()`. **Boundary:** Not a trip planner, router, or rerouter. |
| **Municipal ward dashboard & alerts** | `[CODE-OBSERVED in snapshot]` `backend/controllers/authorityController.js`, `Ward.js`, `Alert.js`, `MunicipalDashboard.jsx`, `/api/authority/*` | **Partially implemented** / **Requires PO clarification** | Officer-authored DB alerts & Ward 17–24 fallback. **Gap (TC-V04):** Ward weather uses heuristic `treeCanopy`/index offsets, not real sensors. Not official IMD/NDMA ingestion. |
| **Admin officer accreditation** | `[CODE-OBSERVED in snapshot]` `backend/controllers/adminController.js`, `AuthorityRequest.js`, `AdminPortal.jsx`, `/api/admin/*` | **Documented but not verified** / **Requires PO clarification** | Officer request approval/rejection and account creation. Needs local verification and decision on municipal MVP scope. |
| **Macro heat-health ML subsystem** | `[CODE-OBSERVED in snapshot]` `ml/serve.py`, `backend/services/heatBurdenService.js`, `HeatHealthBurdenPanel.jsx` | **Partially implemented** / **Conflicting or outdated** | FastAPI + XGBoost trained on 2001–2014 NCRB + NASA POWER. **Gaps (TC-V13, TC-V14):** Dashboard hardcodes year `2024`; `heatBurdenService.js` reads `weatherData.temp` while `weatherService.js` returns `temperature`. |
| **Shakti conversational assistant** | `[CODE-OBSERVED in snapshot]` `shaktiController.js`, `shaktiContextService.js`, `shaktiSystemPrompt.js`, `shaktiTools.js`, `aiProvider.js`, `components/shakti/*` | **Partially implemented** / **Conflicting or outdated** | 5-tier location resolution, allowlisted tools, Ollama/Groq. **Issues (TC-V07, TC-V08, TC-V09):** Default Groq model mismatch (`qwen/qwen3.8-27b` vs. README Llama 3.3 70B); no automatic Ollama->Groq failover; fallback JWT secret in `shaktiController.js`. |
| **Auth & RBAC** | `[CODE-OBSERVED in snapshot]` `authController.js`, `middleware/auth.js`, `middleware/role.js`, `User.js`, `AuthModal.jsx`, `ProtectedRoute.jsx` | **Documented but not verified** | JWT + bcryptjs with `CITIZEN`, `MUNICIPAL_OFFICER`, `SYSTEM_ADMIN`. Demo creds & auto-seeding in non-prod (TC-V10, TC-V11). |
| **Saved locations & routine places** | `[NOT VERIFIED]` Only single `homeLocation`/`selectedCoords` on `CitizenProfile` | **Missing or not implemented** | PRD `FR-001` requires multiple saved routine places (home, work, campus, gym). |
| **Official weather/disaster alert ingestion (IMD / NDMA)** | None in inspected Taap Chetna code | **Missing or not implemented** | `FR-004` requires approved official feed ingestion (IMD, NDMA Sachet CAP/RSS). |
| **Geospatial alert matching & notifications** | None in inspected Taap Chetna code | **Missing or not implemented** | `FR-005`, `FR-006` require polygon/admin-area matching, deduplication, and push/in-app delivery. |
| **Everyday activity planner (general weather)** | Only heat-focused What-If exists | **Missing or not implemented** | `FR-007` requires general weather-aware daily activity/clothing/carry suggestions. |
| **Trip creation & itinerary editor** | None in inspected Taap Chetna code | **Missing or not implemented** | `FR-008`, `FR-009`, `FR-010` require trip CRUD, day-wise stops, fixed/flexible constraints, and forecast context. |
| **Place discovery & route/ETA estimation** | Leaflet dependencies exist in `frontend/package.json`; no routing engine or POI integration | **Missing or not implemented** | `FR-011` requires approved places & routing provider integration. |
| **Smart packing assistant** | None in inspected Taap Chetna code | **Missing or not implemented** | `FR-012` requires destination/date/activity/forecast-driven editable checklists. |
| **Disruption-to-trip matching & adaptive rerouting** | None in inspected Taap Chetna code | **Missing or not implemented** | `FR-013` (P0) and `FR-014`, `FR-015` (P1) require alert-to-trip impact, verified closures, and user-approved proposals. |
| **Crowd intelligence** | None in inspected Taap Chetna code | **Missing or not implemented** | `FR-016`, `FR-017` (P1), `FR-019` (P2) require licensed crowd data with strict data-class labelling. |
| **Offline itinerary/checklist & trip sharing** | None in inspected Taap Chetna code | **Missing or not implemented** | `FR-020` (P1), `FR-018` (P2). |
| **Provider health & ingestion monitoring** | None in inspected Taap Chetna code | **Missing or not implemented** | `FR-022` (P0) requires admin observability for provider freshness, errors, and retries. |

---

## 6. Taap Chetna Integration Assessment

Following `docs/taap-chetna/TAAP_CHETNA_INTEGRATION_ASSESSMENT.md`, Taap Chetna should **not** be rewritten from scratch nor merged as an isolated, disconnected app. Instead:

- **Retain and Harden (Domain Core):**
  - `weatherService.js` provider adapter pattern, Heat Index & wet-bulb math (after fixing TC-V01, TC-V02, TC-V03, and adding unit/bounds tests).
  - `shaktiContextService.js`, `shaktiTools.js`, and `shaktiSystemPrompt.js` grounded-assistant pattern (after fixing TC-V07, TC-V08, TC-V09, and isolating domain tools).
- **Retain Behind Explicit Domain Boundaries & Validation:**
  - `citizenController.js` personal heat-risk scoring (only after removing hardcoded weather defaults TC-V05, reconciling comorbidities TC-V06, and obtaining clinical/public-health review).
  - `travelController.js` thermal transition analyser (retain as a heat-acclimatisation sub-feature of a trip leg, never as navigation/routing).
- **Adapt & Generalise:**
  - `whatIfController.js` / `evaluateTimeSlots()` time-window comparison -> generalise into the Everyday Activity Planner (`FR-007`) and itinerary timing helper (`FR-010`) with duration-aware window logic (TC-V16).
- **Isolate / Gate Pending Product-Owner Decision:**
  - `authorityController.js`, `adminController.js`, `Ward`, `Alert`, `AuthorityRequest`, and `ml/` macro heat-burden service. Keep municipal RBAC strictly separated from consumer travel/weather accounts, label ward UHI adjustments as heuristics (TC-V04), and fix the `temp` vs `temperature` bug (TC-V14) if retained.

---

## 7. Target Architecture Understanding

The proposed architecture in `system_design.md` and `PRD.md` specifies:
- **Style:** Modular monolith backend + separately deployable background ingestion/matching workers (avoiding premature microservices while keeping 12–13 clean domain module boundaries).
- **Key Layers:**
  1. **Client App:** Unified navigation (`Home`, `Explore`, `Trips`, `Alerts`, `Profile`), supporting loading, empty, error, offline, stale-data, and permission-denied states.
  2. **Backend API:** Validates requests, enforces ownership/consent, serves normalised domain data with mandatory provenance (`source_provider`, `data_class`, `issued_at`, `observed_at`/`valid_from`–`valid_to`, `fetched_at`, `quality_status`).
  3. **Provider Adapter Layer:** Isolates vendor schemas/units/auth behind internal normalised contracts (`WeatherRecord`, `AlertRecord`, `PlaceRecord`, `RouteRecord`, `CrowdSignal`, `LocationReference`).
  4. **Ingestion & Geospatial Workers:** Idempotent, retryable polling/ingestion of official alerts and weather, deduplication, alert lifecycle (`RECEIVED` -> `VALIDATED` -> `ACTIVE` -> `UPDATED`/`CANCELLED`/`EXPIRED`/`QUARANTINED`), and polygon/admin-area matching against saved locations and trips.
  5. **Deterministic Core + Bounded AI:** Rules and constraint solvers handle safety, alerts, routing constraints, and packing; LLMs only parse natural-language intent into validated JSON schemas or summarise verified records.

---

## 8. PRD Requirement Traceability

| PRD ID | Requirement | Priority | Current Status | Notes / Dependencies |
|---|---|---|---|---|
| **FR-001** | Select/search current or saved locations | P0 | Partial | Single location search exists; multi-place saved locations & Kolkata fallback fix needed. |
| **FR-002** | Home current weather + near-term outlook | P0 | Partial | Weather fetch exists; needs source/freshness UI & simulated-data separation. |
| **FR-003** | Hourly/daily forecast with timezone | P0 | Partial | Open-Meteo hourly exists; needs out-of-range fix (TC-V03) & timezone handling. |
| **FR-004** | Ingest approved official weather/disaster alerts | P0 | Missing | Needs approved IMD / NDMA Sachet adapters & schemas. |
| **FR-005** | Match alerts to location and active trips | P0 | Missing | Needs geospatial engine & trip/location models. |
| **FR-006** | Relevant alert notifications | P0 | Missing | Needs notification service, deduplication, quiet-hours & push provider. |
| **FR-007** | Daily activity suggestions | P0 | Partial (Heat only) | Generalise What-If concept with deterministic everyday weather rules. |
| **FR-008** | Basic trip creation and persistence | P0 | Missing | Needs `Trip` model & CRUD flows. |
| **FR-009** | Add, remove, reorder itinerary stops | P0 | Missing | Needs `ItineraryItem` model, ordering & conflict detection. |
| **FR-010** | Weather context for itinerary timing | P0 | Missing | Needs forecast-to-stop linking without overriding fixed events. |
| **FR-011** | Travel-time estimates between stops | P0 | Missing | Needs approved routing provider (Google Routes or Mappls). |
| **FR-012** | Smart packing checklist | P0 | Missing | Needs deterministic packing rules & editable checklist model. |
| **FR-013** | Associate disruption with trip stop/route | P0 | Missing | Needs `AlertMatch` linked to `Trip` / `ItineraryItem` / `RouteRecord`. |
| **FR-014** | Propose itinerary changes after disruption | P1 | Missing | Phase 2; requires user approval workflow. |
| **FR-015** | Verified route closure constraints | P1 | Missing | Phase 2; blocked on authoritative regional closure sources. |
| **FR-016** | Sourced crowd/busyness information | P1 | Missing | Phase 2; blocked on licensed crowd provider & data-class labels. |
| **FR-017** | Crowd-aware visit windows | P1 | Missing | Phase 2; depends on FR-016. |
| **FR-018** | Trip sharing with collaborators | P2 | Missing | Future phase. |
| **FR-019** | Anonymised community crowd observations | P2 | Missing | Future phase; requires privacy & anti-abuse design. |
| **FR-020** | Offline saved itinerary & checklist | P1 | Missing | Phase 2. |
| **FR-021** | Recommendation feedback | P1 | Missing | Phase 2. |
| **FR-022** | Admin provider-health & ingestion monitoring | P0 | Missing | Needs `ProviderHealth` & operational diagnostics. |

---

## 9. Missing Functionality

To satisfy the **P0 MVP** scope, the following net-new capabilities must be designed and built:
1. **Shared Provenance & Location Layer:** Multi-place `SavedLocation` management, strict provenance/freshness envelope, and explicit `OBSERVATION` vs `FORECAST` vs `ESTIMATE` vs `SIMULATION` separation.
2. **Official Alert Ingestion & Geospatial Matching:** Adapters for approved alert feeds (e.g., NDMA Sachet CAP/RSS, IMD warnings), idempotent lifecycle management, and polygon/admin-area matching.
3. **Notification Orchestration:** User notification preferences, severity policy, deduplication, in-app Alert Centre, and push delivery (FCM/APNs if mobile).
4. **Everyday Activity & Carry Planner:** Configurable rule engine for non-heat weather (rain, wind, cold, UV) and routine activities.
5. **Trip & Itinerary Engine:** `Trip` and `ItineraryItem` persistence, fixed vs. flexible scheduling, timezone handling, place search, and routing/ETA adapter.
6. **Smart Packing Assistant:** Deterministic rule taxonomy mapping destination, dates, forecast, and activities to editable, categorized checklists.
7. **Provider Health & Operations Dashboard:** Monitoring feed freshness, schema failures, retry queues, and outage states (`FR-022`).

---

## 10. Technical Debt and Potential Risks

The following risks are documented from `TAAP_CHETNA_CONTEXT.md` (TC-V01 to TC-V16) and `PRD.md` / `system_design.md`:

### Critical Data-Integrity & Safety Risks (Must Fix Before Reuse)
- **Silent Kolkata Fallback (TC-V01):** `weatherService.js` initialises missing coordinates to Kolkata (`22.57, 88.36`), risking returning Kolkata weather for an unrecognised city name.
- **False-Live Out-of-Range Forecasts (TC-V03):** Out-of-range target dates apply deterministic shifts to a baseline while returning `isLive: true`.
- **Simulated Weather Masking (TC-V02):** `getSimulatedWeather()` fallback must never be used for safety decisions or presented as live data.
- **Heuristic Ward Offsets (TC-V04):** Ward cards use `treeCanopy` / array-index offsets; must be labelled as heuristic estimates, not measured sensors.
- **Unvalidated Health Formulas & Defaults (TC-V05, TC-V06):** `citizenController.js` supplies `temp=32, humidity=65` defaults and only supports 1 `healthCondition` despite README claims of 8 comorbidities.
- **False-Safe Routing Risk:** Using any routing API (Google/Mappls) without a verified closure layer can route users into floods/landslides.

### Technical Debt & Discrepancies
- **ML Field Mapping Bug (TC-V14):** `heatBurdenService.js` checks `weatherData.temp`, whereas `weatherService.js` returns `temperature`. Dashboard also hardcodes year `2024` on a 2001–2014 historical model (TC-V13).
- **API Parameter Mismatch (TC-V12):** README says `/api/weather/search?query=...`, controller reads `req.query.q`.
- **Unused Inputs (TC-V15, TC-V16):** `travelController.js` ignores `travelMode`/`durationHours` in thermal comparison; `whatIfController.js` ignores `durationHours` in slot ranking.
- **Shakti Provider Discrepancy (TC-V07, TC-V08):** Code defaults Groq to `qwen/qwen3.8-27b` (not Llama 3.3 70B) and lacks automatic Ollama-to-Groq failover.
- **Process-Local Cache:** In-memory `Map` cache in `weatherService.js` will not scale across workers/instances.

---

## 11. API and Data Integration Requirements

| Integration | Purpose | Current State | Required Due Diligence / Blockers |
|---|---|---|---|
| **Open-Meteo** | Weather/forecast | `[CODE-OBSERVED]` in Taap Chetna | Verify commercial terms, rate limits, and whether it remains fallback or primary. |
| **OSM Nominatim** | Geocoding | `[CODE-OBSERVED]` in Taap Chetna | Strict usage policy (low rate limit, no heavy production autocomplete without self-hosting/paid alternative). |
| **IMD APIs** | India weather & warnings | Candidate only (`PRD.md`) | Confirm portal access, commercial licensing (2025 RTI noted free access was non-commercial), SLA, and schemas. |
| **NDMA Sachet** | Disaster alerts (CAP/RSS) | Candidate only (`PRD.md`) | Validate feed format, update/cancel semantics, polygon precision, and latency. |
| **OpenWeather** | Weather fallback | Candidate only (`PRD.md`) | Verify pricing, coverage, and alert redistribution terms. |
| **Google Maps / Mappls** | Places & routing/ETA | Candidate only (`PRD.md`) | Select provider; verify billing, caching restrictions, and India POI/route coverage. |
| **Road Closures / Hazards** | Route safety constraints | Unconfirmed (`PRD.md`) | No single national feed confirmed; requires regional source registry before P1 rerouting. |
| **Crowd / Busyness** | Visit-time intelligence | Unconfirmed (`PRD.md`) | Verify whether raw API fields are licensed/available (Google Places busyness is UI-centric); required for P1. |

---

## 12. Database and Migration Considerations

- **Current State:** Taap Chetna uses **MongoDB + Mongoose** (`User`, `CitizenProfile`, `Ward`, `Alert`, `AuthorityRequest`).
- **Target Proposal:** `PRD.md` and `system_design.md` propose **PostgreSQL + PostGIS** for relational trip/itinerary integrity and geospatial alert-polygon matching, plus **Redis** (or a durable queue) for background jobs.
- **Migration Risks:**
  - If PostgreSQL + PostGIS is adopted, a data-model mapping and migration strategy is needed for existing Taap Chetna `User`, `CitizenProfile`, `Ward`, `Alert`, and `AuthorityRequest` collections, plus splitting `UserPreferences` from sensitive `HeatHealthProfile` data.
  - If MongoDB is retained, geospatial indexing (`2dsphere`), transactional consistency for itinerary edits, and durable job queuing must be designed explicitly.
  - No schema changes or migrations should be written until the primary database decision is approved.

---

## 13. Security and Privacy Observations

- **Hardcoded Fallback JWT Secret (TC-V09):** `shaktiController.js` reportedly contains a fallback JWT verification secret if `JWT_SECRET` is unset. Must be removed; fail closed on missing secrets.
- **Demo Credentials & Auto-Seeding (TC-V10, TC-V11):** README exposes demo passwords and `backend/index.js` auto-seeds when `NODE_ENV !== 'production'`. Must be gated to explicit non-production seed commands.
- **Health & Location Data Minimisation:** `CitizenProfile` stores age, health condition, exposure, and coordinates. Under the unified platform, health fields must be optional, consent-gated, excluded from general analytics/logs, and not sent unnecessarily to third-party LLMs.
- **RBAC Isolation:** `MUNICIPAL_OFFICER` and `SYSTEM_ADMIN` privileges must remain strictly isolated from consumer travel/weather flows.
- **Prompt Injection & Untrusted Data:** External alert feeds, place descriptions, and user reports must be treated as untrusted data and schema-validated before rendering or LLM injection.

---

## 14. MVP Implementation Readiness

| Dimension | Readiness | Reason |
|---|---|---|
| **Product Scope** | Partial | P0–P3 requirements are well-defined in `PRD.md`, but municipal inclusion, mobile vs. web priority, and pilot geography are open. |
| **Codebase Access** | **Blocked** | Taap Chetna repository is not checked out locally; no baseline tests or build have been run. |
| **Architecture & Stack** | **Blocked** | MongoDB vs. PostGIS and Web SPA vs. Mobile-first stack decisions are unresolved. |
| **External Data Providers** | **Blocked** | IMD, NDMA Sachet, and Maps/Routing commercial terms and API contracts are not yet verified in `docs/integrations/`. |
| **Safety & Clinical Governance** | **Blocked** | Heat-risk formulas, hydration advice, and alert severity/quiet-hour policies require domain sign-off. |

---

## 15. Recommended Implementation Sequence

Aligning `plan.md` Section 8 and `TAAP_CHETNA_INTEGRATION_ASSESSMENT.md` Section 10:

1. **Milestone 0 — Local Checkout, Baseline Audit & Integrity Fixes:**
   - Clone `taap-chetna` into the workspace, record commit SHA, install/run locally, and verify existing tests/endpoints.
   - Fix critical defects (TC-V01 Kolkata fallback, TC-V03 false-live forecasts, TC-V09 JWT fallback secret, TC-V11 auto-seeding, TC-V12 `query` vs `q`, TC-V14 `temp` vs `temperature`).
   - Record approved ADRs in `docs/decisions/` for stack, database, pilot geography, and municipal scope.
2. **Milestone 1 — Shared Core & Provider Foundation:**
   - Implement normalised `Location`, `WeatherDatum`, and `Provenance` contracts + provider adapters and health monitoring (`FR-022`).
3. **Milestone 2 — Everyday Weather, Alerts & Activity Planner (`FR-001`–`FR-007`):**
   - Saved locations, sourced weather/forecast views, official alert ingestion & geospatial matching, Alert Centre, and rule-based everyday activity suggestions.
4. **Milestone 3 — Travel Planning & Smart Packing (`FR-008`–`FR-013`):**
   - Trip CRUD, place search, day-wise itinerary editor, routing/ETA adapter, thermal transition sub-feature, deterministic packing checklist, and P0 alert-to-trip impact matching.
5. **Milestone 4 — Shakti Expansion & P1 Capabilities (`FR-014`–`FR-021`):**
   - Expand Shakti with allowlisted travel/packing tools; implement P1 adaptive proposals, verified closure constraints, and licensed crowd intelligence only after provider/safety gates pass.

---

## 16. Unresolved Questions Requiring Product-Owner Decision

1. **Repository & Codebase Strategy:** Should development continue inside the existing `taap-chetna` repository, a new monorepo, or a new Weatherise repository? (And does any Weatherise source code already exist?)
2. **Technology Stack & Platform Priority:** For the MVP, are we keeping Taap Chetna's existing **React (Vite) + Express + MongoDB** stack, or migrating to **Mobile-first (React Native/Flutter) + PostgreSQL/PostGIS** as proposed in `system_design.md`?
3. **Pilot Geography & Launch Scope:** Which specific Indian city, state, or travel corridor is the pilot target, and which languages are required at launch?
4. **Municipal Portal & ML Scope:** Should Taap Chetna's Municipal Officer Dashboard (`/authority`), Admin Portal (`/admin`), and macro ML panel remain in the unified consumer MVP, move to a separate deployment/tier, or be deferred?
5. **Shakti Brand & Scope:** Should **Shakti** remain a heat-health-focused assistant or become the unified everyday + travel assistant?
6. **Provider Approvals & Commercial Terms:** Which weather (IMD vs. Open-Meteo vs. OpenWeather), official alert (NDMA Sachet), and maps/routing (Google Maps vs. Mappls) providers have approved commercial access/keys for the pilot?
7. **Clinical & Safety Sign-Off:** Who will review and approve the personal heat-risk scoring formula, hydration thresholds, and emergency alert/quiet-hour bypass policies?
8. **Authentication Policy:** Should everyday weather and location search work without creating an account (guest mode), or require login?
