# Team Work Breakdown — 3-Person Phase-Wise Execution Plan

**Project:** Unified Weather & Travel Platform (Taap Chetna + Weatherise)  
**Status:** `[PROPOSED]` execution plan — Phase 0 active (`BLOCKED` on local Taap Chetna checkout and pending ADRs)  
**Primary Owners:** Exactly 3 developers (see [`TEAM_RESPONSIBILITIES.md`](TEAM_RESPONSIBILITIES.md))

1. **Frontend Developer (FE)** — All frontend implementation and user experience.
2. **Backend Developer (BE)** — APIs, databases, integrations, authentication, application logic, and infrastructure.
3. **ML Developer (ML)** — Python ML service, data pipelines, feature engineering, model development, evaluation, model serving, and ML integration (**Project Owner for the ML workstream**).

---

## Strict Execution Rule (Non-Negotiable)

> **All three developers work only on the currently active phase.** They may work in parallel *within* that phase, but **nobody starts tasks belonging to the next phase** until:
> 1. All three developers have completed their current-phase assignments.
> 2. Their work is integrated across Frontend ↔ Backend ↔ ML boundaries.
> 3. Required tests for the phase have been executed and passed with real evidence.
> 4. Results, limitations, and contracts are documented.
> 5. **Joint phase approval** is signed off using [`PHASE_ACCEPTANCE_TEMPLATE.md`](PHASE_ACCEPTANCE_TEMPLATE.md).

---

## Architectural Boundaries (Enforced Across Every Phase)

- **Frontend → Node.js Backend only.** Frontend clients never call the Python FastAPI ML service or secret-bearing external APIs directly.
- **Node.js Backend → Python FastAPI ML service** through documented, versioned contracts (`docs/engineering/INTEGRATION_WORKFLOW.md`).
- **Do not expose internal ML endpoints directly to frontend clients.**
- **Do not train a separate weather forecasting model** without documented evidence that provider forecasts are insufficient and product-owner approval.
- **Do not present historical macro heat-health predictions** (e.g., Taap Chetna's 2001–2014 NCRB/NASA POWER XGBoost model) as individual health predictions or live casualty forecasts.
- **Do not invent datasets, metrics, or model results.**
- **Do not claim live crowd intelligence, verified road access, or official alert integrations** unless they exist, are licensed, and have been verified.
- **Start recommendation functionality with transparent, deterministic rules** when adequate training data is unavailable.

---

## Phase Overview (Strictly Sequential)

| Phase | Name | Active Gate |
|---|---|---|
| **Phase 0** | Repository Understanding and Planning | **CURRENT (Active / Blocked)** |
| **Phase 1** | Architecture, Contracts and Project Foundation | Locked until Phase 0 approved |
| **Phase 2** | Core Weather Intelligence | Locked until Phase 1 approved |
| **Phase 3** | Taap Chetna and Heat-Health Intelligence | Locked until Phase 2 approved |
| **Phase 4** | Travel Discovery and Trip Planning | Locked until Phase 3 approved |
| **Phase 5** | Smart Recommendations, Alerts and Shakti | Locked until Phase 4 approved |
| **Phase 6** | Testing, Optimisation and Release | Locked until Phase 5 approved |

---

## Phase 0 — Repository Understanding and Planning

### 1. Phase Objective
Establish verified ground truth on the existing Taap Chetna repository, close documentation/code gaps, confirm product/stack/provider decisions, and produce an approved plan before any application code is written.

### 2. Frontend Developer Work
- Read `AGENTS.md`, `STATUS.md`, `PRD.md`, `plan.md`, `system_design.md`, and `TAAP_CHETNA_CONTEXT.md`.
- Once `taap-chetna` is cloned locally, audit `frontend/src/` (routes in `App.jsx`, components, contexts, `services/api.js`, Leaflet/Recharts usage, Shakti UI, accessibility/mobile states).
- Draft target navigation proposal (`Home`, `Explore`, `Trips`, `Alerts`, `Profile` + optional municipal separation) and required UI states (loading, empty, error, offline, stale, permission-denied).
- Identify UI/UX gaps between Taap Chetna and Weatherise PRD (`FR-001`–`FR-022`).

### 3. Backend Developer Work
- Clone `https://github.com/Aadityasingh0709/taap-chetna` locally and record branch, commit SHA, and working-tree status.
- Audit `backend/` (entry points, controllers, routes, models, middleware, services, `config/seed.js`, `weatherService.js`, `heatBurdenService.js`, `shaktiController.js`, `aiProvider.js`).
- Verify snapshot defects `TC-V01`–`TC-V16` against live code (especially `TC-V01`, `TC-V02`, `TC-V03`, `TC-V09`, `TC-V10`, `TC-V11`, `TC-V12`, `TC-V14`).
- Audit external provider candidates (IMD, NDMA Sachet, Open-Meteo, OpenWeather, Google Maps, Mappls) and draft pending ADRs (`ADR-0001`–`ADR-0007`, `ADR-0010`–`ADR-0013`).

### 4. ML Developer Work (ML Workstream Owner)
- Audit `ml/` (`serve.py`, `train_pipeline.py`, `data/`, `models/`, `scripts/`, `utils/`, `ML_REPORT.md`) in the local `taap-chetna` checkout.
- Verify dataset lineage (2001–2014 NCRB + NASA POWER), feature schema, held-out metrics, offline fallback schema, and supported prediction years (`TC-V13`).
- Inspect the Backend → ML contract (`heatBurdenService.js` vs `ml/serve.py`) including the `temp` vs `temperature` field mismatch (`TC-V14`).
- Document ML governance recommendations (`ADR-0008`, `ADR-0016`) and confirm which future problems should use deterministic rules rather than ML.

### 5. Dependencies Between Workstreams
- All three depend on local checkout of `taap-chetna` (provided/coordinated by BE).
- FE and ML depend on BE to record verified existing API paths and response shapes.
- Jointly, FE + BE + ML contribute inputs to pending ADRs before Phase 0 sign-off.

### 6. Deliverables Expected
- **FE:** Frontend capability audit & UI state/navigation inventory note.
- **BE:** Live backend/security/defect audit verifying `TC-V01`–`TC-V16`, provider due-diligence summary, and draft ADRs (`ADR-0001`–`ADR-0017` inputs).
- **ML:** Verified ML audit report covering datasets, model lineage, `ml/serve.py` endpoints, limitations, and `TC-V13`/`TC-V14` findings.

### 7. Integration Tasks
- Cross-check FE `services/api.js` calls against BE actual routes and BE `heatBurdenService.js` payloads against ML `ml/serve.py` schemas.
- Reconcile `TAAP_CHETNA_CONTEXT.md` and `STATUS.md` with live checkout facts.

### 8. Testing Requirements
- Attempt local startup/build checks only (no code edits). Record exact commands and outcomes (`PASS`/`FAIL`/`BLOCKED`).
- Confirm what existing automated tests exist (e.g., `backend/scripts/run_shakti_live_tests.js`).

### 9. Definition of Done
- Every audit claim is tagged `[CODE-OBSERVED]`, `[README-DOCUMENTED]`, `[INFERENCE]`, `[PROPOSED]`, or `[NOT VERIFIED]`.
- `TC-V01`–`TC-V16` are verified against real code.
- Critical ADRs (`ADR-0001`–`ADR-0004`, `ADR-0007`–`ADR-0009`) have explicit owner decisions.

### 10. Phase Acceptance Criteria
- Jointly signed Phase 0 acceptance record using [`PHASE_ACCEPTANCE_TEMPLATE.md`](PHASE_ACCEPTANCE_TEMPLATE.md).
- Clear written decision on repository strategy, stack/database, pilot geography, and municipal/ML MVP scope.

### 11. Progression Blockers
- `taap-chetna` not cloned or inaccessible locally.
- Any unresolved conflict on `ADR-0001` (repo), `ADR-0002` (client stack), `ADR-0003` (backend), or `ADR-0004` (database).
- Missing owner decision on municipal/ML scope or pilot geography.

---

## Phase 1 — Architecture, Contracts and Project Foundation

### 1. Phase Objective
Set up the approved application foundation, shared data/provenance contracts, authentication/RBAC boundaries, backend-to-ML contract, configuration hygiene, and CI baseline — with zero fake production data.

### 2. Frontend Developer Work
- Scaffold or align the approved client shell, routing, theme, and shared UI primitives (loading, empty, error, offline, stale, permission-denied states).
- Build typed/validated API client wrapper communicating **exclusively** with the Node.js backend.
- Add reusable provenance badge component (`LIVE_OBSERVATION`, `FORECAST`, `CACHED`, `ESTIMATE`, `SIMULATION`, `OFFICIAL_ALERT`, `UNAVAILABLE`).

### 3. Backend Developer Work
- Set up approved modular-monolith structure, database connection/migrations, config validation (fail-fast on missing secrets), structured logging (no coordinate/PII leaks), and `.env.example` with placeholders only.
- Remediate critical security baselines (`TC-V09` JWT fallback secret, `TC-V10`/`TC-V11` auto-seeding/demo creds).
- Implement auth/RBAC middleware preserving `CITIZEN`, `MUNICIPAL_OFFICER`, and `SYSTEM_ADMIN` isolation.
- Define shared internal schemas (`LocationReference`, `WeatherRecord`, `AlertRecord`, `ProvenanceEnvelope`) and provider-health skeleton (`FR-022`).
- Build backend proxy/adapter client to internal Python FastAPI ML service (internal network only).

### 4. ML Developer Work (ML Workstream Owner)
- Standardise Python FastAPI service structure, dependency pinning, reproducible local run command, and input/output schema validation (`Pydantic`).
- Publish the formal Backend ↔ ML OpenAPI/JSON contract under `docs/integrations/` (internal contract).
- Ensure `/health` and `/model-info` expose model version, training window, and `dataClass: HISTORICAL` / `ESTIMATE` metadata without exposing stack traces.
- Establish isolated pytest baseline for schema validation and error responses.

### 5. Dependencies Between Workstreams
- BE and ML must agree on the internal ML contract before BE wires the ML proxy.
- FE API client depends on BE publishing error envelope, auth, and provenance schemas.
- All three depend on approved `ADR-0001`–`ADR-0005`.

### 6. Deliverables Expected
- **FE:** Working app shell, navigation skeleton, API client, and provenance/state UI components.
- **BE:** Runnable API server, DB foundation/migrations, auth/RBAC, config validator, ML proxy adapter, and real `.env.example`.
- **ML:** Runnable FastAPI service, pinned Python environment, published internal contract, and baseline pytest suite.

### 7. Integration Tasks
- End-to-end health handshake: FE → BE `/health` (and dependency status) → ML `/health` (internal only; verify ML port is **not** called from FE).
- Confirm auth/RBAC denies cross-role access.

### 8. Testing Requirements
- Lint, build, config-failure startup test (missing `JWT_SECRET` fails fast), RBAC unit/API tests, ML schema contract tests, CI pipeline running real checks.

### 9. Definition of Done
- Clean checkout boots locally for all 3 layers using documented setup steps.
- No secrets committed; no unlabelled mocks in production paths; CI passes on real checks.

### 10. Phase Acceptance Criteria
- Joint Phase 1 acceptance record signed off.
- Verified FE → BE → ML contract handshake with screenshots/command logs.

### 11. Progression Blockers
- Direct FE → ML coupling.
- Missing secret-validation or unresolved `TC-V09`/`TC-V11`.
- Failing CI build/tests or unapproved stack deviation.

---

## Phase 2 — Core Weather Intelligence

### 1. Phase Objective
Deliver trustworthy location selection, saved places, current weather, and hourly/daily forecasts with strict provenance and freshness handling (`FR-001`, `FR-002`, `FR-003`, `FR-022`).

### 2. Frontend Developer Work
- Build location search, manual selection (GPS-denied fallback), saved routine places (`home`, `work`, etc.), and active-location switcher (`FR-001`).
- Build Home weather dashboard & Weather Details screen (`FR-002`, `FR-003`) showing source, observed/valid timestamp, timezone, and stale/unavailable/simulation states.
- Add client-side error/offline handling without blank screens or silent defaults.

### 3. Backend Developer Work
- Implement approved weather & geocoding provider adapter(s) (`ADR-0010`) with timeouts, retries, caching, and provider-health telemetry (`FR-022`).
- Remediate `TC-V01` (no Kolkata fallback), `TC-V02` (label simulation `isFallback: true`), `TC-V03` (no false-live out-of-range forecasts), and `TC-V12` (`q` vs `query` contract).
- Implement `SavedLocation` CRUD with strict user ownership checks.
- Return canonical `ProvenanceEnvelope` on every weather endpoint.

### 4. ML Developer Work (ML Workstream Owner)
- Validate meteorological units, missing-value handling, and anomaly/bounds checks for weather data normalization (supporting BE data-quality checks).
- Evaluate whether existing provider forecasts suffice for target pilot geography; **do not** train a separate weather forecasting model unless documented evidence proves a gap and product owner approves.
- Define clean weather feature interface reserved for downstream Phase 3 heat-health use.

### 5. Dependencies Between Workstreams
- FE depends on BE finalised location/weather API contracts and provenance fields.
- ML weather-quality rules integrate into BE normalisation tests.

### 6. Deliverables Expected
- **FE:** Location search/saved-places UI, Home weather summary, and Weather Details screens with all degraded states.
- **BE:** Weather/geocoding adapters, `SavedLocation` APIs, provider-health endpoint, and `TC-V01`/`TC-V02`/`TC-V03`/`TC-V12` fixes.
- **ML:** Weather data-quality validation spec/tests and documented decision note confirming no custom forecast model is trained.

### 7. Integration Tasks
- End-to-end test: manual city search (with GPS denied) → save location → retrieve current weather & forecast → verify timestamp, timezone, and source.
- Simulate provider outage and verify UI renders explicit unavailable/fallback status.

### 8. Testing Requirements
- Unit/contract tests for weather normalisation, unit/timezone conversion, invalid geocode rejection, out-of-range date rejection, stale TTL behavior, and ownership checks on saved locations.

### 9. Definition of Done
- `FR-001`, `FR-002`, `FR-003`, and weather-side `FR-022` pass all tests.
- Zero silent fallbacks to Kolkata or fake `isLive: true` responses.

### 10. Phase Acceptance Criteria
- Joint Phase 2 acceptance record signed off.
- Verified evidence for live, forecast, stale, and provider-failure states.

### 11. Progression Blockers
- Unresolved `TC-V01`, `TC-V02`, or `TC-V03`.
- Unapproved weather provider usage violating licensing terms.

---

## Phase 3 — Taap Chetna and Heat-Health Intelligence

### 1. Phase Objective
Safely integrate Taap Chetna's heat-health domain (heat index, wet-bulb, personal heat-risk scoring, What-If time-window comparison, thermal transition comparison, and—if approved in `ADR-0008`—isolated municipal/macro ML analytics).

### 2. Frontend Developer Work
- Build/integrate Personal Heat-Risk view with explicit non-medical advisory disclaimers, optional consent-gated profile inputs, and clear input provenance.
- Build/integrate What-If activity window comparison and Travel Thermal Transition view (clearly labelled as **thermal acclimatisation comparison**, not navigation).
- Build/integrate Municipal Dashboard & Macro Heat-Health Burden panel **only if approved in `ADR-0008`**, strictly gated behind officer RBAC and clearly labelling ward heuristics (`TC-V04`) and historical macro ML outputs (`TC-V13`).

### 3. Backend Developer Work
- Separate `UserPreferences` from optional sensitive `HeatHealthProfile` with consent tracking and log redaction.
- Move Heat Index & wet-bulb calculations into a versioned deterministic domain module; remove hardcoded weather defaults (`TC-V05`) and reconcile supported `healthCondition` set (`TC-V06`).
- Update What-If (`TC-V16`) and Travel Thermal Transition (`TC-V15`) endpoints to accurately reflect or implement `durationHours`/`travelMode`.
- Fix `heatBurdenService.js` mapping (`weatherData.temperature`, `TC-V14`) and year handling (`TC-V13`); keep ML service strictly behind backend proxy.

### 4. ML Developer Work (ML Workstream Owner)
- Validate and harden the macro heat-health XGBoost service (`ml/serve.py`) if retained per `ADR-0008`: enforce input year/range bounds, clearly tag outputs as `HISTORICAL` / `ESTIMATE` population-level signals (never individual predictions), and verify offline fallback schema consistency.
- Audit feature importance, limitations, and model metadata exposed via `/model-info`.
- Confirm reproducible evaluation metrics from actual existing datasets — **do not invent new datasets or metrics**.

### 5. Dependencies Between Workstreams
- FE heat-health screens depend on BE finalised provenance, consent, and disclaimer payloads.
- BE `heatBurdenService.js` depends on ML `/predict` contract and explicit field names.
- Clinical/public-health sign-off (`ADR-0016`) governs health threshold wording.

### 6. Deliverables Expected
- **FE:** Heat-risk UI, What-If UI, thermal transition UI, and (if approved) isolated municipal/ML views with clear disclaimers.
- **BE:** Deterministic heat-health module, separated `HeatHealthProfile` storage, remediated `TC-V04`–`TC-V06` & `TC-V14`–`TC-V16`, and backend ML proxy integration.
- **ML:** Hardened FastAPI ML service (or formal retirement record if deferred in `ADR-0008`), verified evaluation report, and regression tests.

### 7. Integration Tasks
- End-to-end test: BE fetches live/verified weather → deterministic heat-risk calculation → FE displays score + formula version + disclaimer.
- (If retained) Verify FE → BE → ML `/predict` passes live `temperature` correctly (`TC-V14`) and offline ML fallback is labelled accurately.

### 8. Testing Requirements
- Known test-vector unit tests for Heat Index & wet-bulb, risk boundary tests, consent/RBAC tests, `TC-V04`–`TC-V06` & `TC-V13`–`TC-V16` regression tests, and ML contract tests.

### 9. Definition of Done
- Heat-health calculations are deterministic, versioned, and separated from general weather/travel logic.
- Macro ML outputs cannot be mistaken for individual clinical predictions.

### 10. Phase Acceptance Criteria
- Joint Phase 3 acceptance record signed off.
- Clinical/disclaimer wording reviewed per `ADR-0016` (or gated behind clear beta/advisory label if review pending).

### 11. Progression Blockers
- Unresolved `TC-V14` mapping bug or missing disclaimers.
- ML service exposed directly to frontend or presenting macro estimates as individual predictions.

---

## Phase 4 — Travel Discovery and Trip Planning

### 1. Phase Objective
Deliver the core Weatherise travel MVP (`FR-008`, `FR-009`, `FR-010`, `FR-011`, `FR-012`) — trip creation, day-wise itinerary editing, weather-aware timing context, travel-time estimation, and smart packing checklists.

### 2. Frontend Developer Work
- Build Trip Overview, Trip Creation/Edit flow (`FR-008`), and Day-Wise Itinerary Editor (`FR-009`) supporting add/remove/reorder, fixed vs. flexible items, and conflict warnings.
- Display weather context per itinerary day/stop (`FR-010`) and travel-time estimates with provider/timestamp (`FR-011`).
- Build Smart Packing Checklist UI (`FR-012`) with category grouping, item edits, checked state, and forecast-based reason explanations.
- Attach Taap Chetna thermal transition comparison cleanly as an optional trip-leg check.

### 3. Backend Developer Work
- Implement `Trip`, `ItineraryItem`, `PlaceReference`, `RouteEstimate`, `PackingList`, and `PackingItem` persistence with strict ownership checks and optimistic concurrency/versioning.
- Integrate approved places/routing provider adapter (`ADR-0012`) with explicit error handling (never invent ETAs or opening hours).
- Implement deterministic packing-list rule engine (`FR-012`) driven by destination, dates, forecast, and activities.
- Enforce destination IANA timezone handling across itinerary dates and forecasts.

### 4. ML Developer Work (ML Workstream Owner)
- Design and validate **deterministic, rule-based** activity-timing and packing scoring criteria in collaboration with BE (no black-box ML without adequate training data).
- Document future data collection requirements (e.g., anonymised feedback schema for `FR-021`) so ML is only introduced later once real data exists.
- Maintain and monitor the existing ML service contract without regressing Phase 3.

### 5. Dependencies Between Workstreams
- FE trip/itinerary/packing screens depend on BE CRUD contracts and approved place/routing adapter.
- Packing and timing rules depend on ML + BE agreeing on deterministic rule specs and test vectors.

### 6. Deliverables Expected
- **FE:** Trip CRUD, Itinerary Editor, weather/ETA display, and Packing Checklist screens.
- **BE:** Trip/itinerary/packing APIs, approved place/route adapter, timezone logic, and deterministic packing engine.
- **ML:** Documented rule specifications/test cases for timing & packing, plus future ML readiness criteria.

### 7. Integration Tasks
- End-to-end flow: create trip → search & add places → reorder stops → view weather & ETA → generate/edit packing list → restart/reload persistence check.
- Verify route provider failure returns unavailable state without fabricated ETA.

### 8. Testing Requirements
- Date/midnight/timezone tests, fixed-item preservation tests, schedule conflict tests, route-timeout tests, packing rule boundary tests, and cross-user trip authorization tests.

### 9. Definition of Done
- `FR-008`–`FR-012` pass all acceptance criteria with zero fabricated places, opening hours, ETAs, or safety claims.

### 10. Phase Acceptance Criteria
- Joint Phase 4 acceptance record signed off.
- Verified end-to-end trip + itinerary + packing flow using approved provider(s).

### 11. Progression Blockers
- Unapproved maps/routing provider (`ADR-0012`).
- Any route API response labelled "safe" without verified closure data.

---

## Phase 5 — Smart Recommendations, Alerts and Shakti

### 1. Phase Objective
Connect official alerts, rule-based everyday/travel recommendations, disruption-to-trip matching (`FR-004`–`FR-007`, `FR-013`), and bounded Shakti assistant capabilities. (P1 items `FR-014`–`FR-017` are gated on verified closure/crowd sources.)

### 2. Frontend Developer Work
- Build Alert Centre UI (`FR-004`–`FR-006`) showing official source, original wording, severity, validity, and explicit *"Unable to refresh official alerts"* state when stale/failed.
- Build Everyday Activity Suggestions cards on Home (`FR-007`) and Disruption-to-Trip Impact notices (`FR-013`).
- Expand Shakti UI with clear data-source pills, uncertainty notes, and confirmation step before any material itinerary change.
- For P1 crowd (`FR-016`–`FR-017`) and adaptive proposals (`FR-014`–`FR-015`): implement **only** if approved licensed sources exist; otherwise display honest unavailable state.

### 3. Backend Developer Work
- Implement approved official alert ingestion workers (e.g., IMD / NDMA Sachet per `ADR-0011`) with idempotent lifecycle (`RECEIVED` → `VALIDATED` → `ACTIVE` → `UPDATED`/`CANCELLED`/`EXPIRED`/`QUARANTINED`).
- Implement geospatial matching engine (`FR-005`, `FR-013`) against saved locations and active trips, plus notification orchestration/deduplication (`FR-006`).
- Expand Shakti backend (`shaktiController.js`, `shaktiTools.js`, `aiProvider.js`) with remediated `TC-V07`/`TC-V08`, allowlisted tools for weather/alerts/trips/packing, strict JSON validation, and prompt-injection guards.
- Implement rule-based everyday activity suggestions (`FR-007`).

### 4. ML Developer Work (ML Workstream Owner)
- Design **transparent rule-based recommendation logic** for everyday activities (`FR-007`) — do **not** deploy unvalidated ML recommenders without training data.
- Build automated **AI response evaluation harness** (grounding tests verifying Shakti cites only retrieved weather/alert/trip/ETA values and rejects hallucinated places/safety claims).
- Evaluate crowd/disruption data feasibility if/when licensed datasets are approved (`ADR-0013`, `ADR-0014`).

### 5. Dependencies Between Workstreams
- FE Alert Centre and Home cards depend on BE alert ingestion, matching, and recommendation endpoints.
- Shakti tool expansion depends on stable BE APIs from Phases 2–4 and ML grounding evaluation suite.

### 6. Deliverables Expected
- **FE:** Alert Centre, Home suggestions, trip impact notices, and updated Shakti UI.
- **BE:** Alert ingestion worker, geospatial matcher, notification service, `FR-007` rules engine, and hardened Shakti backend.
- **ML:** Rule-based recommendation specs/tests and Shakti grounding/anti-hallucination evaluation suite.

### 7. Integration Tasks
- Test official alert inside/outside area → match saved location & active trip → verify notification deduplication and expiry/cancel updates.
- Test Shakti tool invocation end-to-end (FE → BE → backend services/LLM) and verify graceful degradation when LLM is offline.

### 8. Testing Requirements
- Geospatial polygon/admin-area tests, duplicate/stale/malformed alert tests, quiet-hour policy tests, prompt-injection tests, AI grounding evaluation tests, and safety regression tests from `docs/testing/TEST_STRATEGY.md`.

### 9. Definition of Done
- `FR-004`–`FR-007` and `FR-013` pass tests; no false "no alerts" on stale feeds; no ungrounded LLM outputs; no P1 crowd/closure claims without verified sources.

### 10. Phase Acceptance Criteria
- Joint Phase 5 acceptance record signed off.
- Passed alert lifecycle, trip matching, and Shakti grounding evaluation evidence attached.

### 11. Progression Blockers
- Unapproved official alert feed (`ADR-0011`).
- Failing prompt-injection or AI grounding tests.
- Claiming live crowd counts or verified road closures without licensed/authoritative sources.

---

## Phase 6 — Testing, Optimisation and Release

### 1. Phase Objective
Harden the full unified platform across reliability, security, performance, accessibility, and operations, and complete pilot release readiness.

### 2. Frontend Developer Work
- Execute cross-device/responsive QA, accessibility audit (screen readers, contrast, text scaling, touch targets), and polish all degraded/offline states.
- Optimise client bundle and cached dashboard rendering toward PRD targets (measure actual p95; never assume).
- Prepare release build verification and user-facing documentation/disclaimers.

### 3. Backend Developer Work
- Run load/performance testing on cached read APIs and alert ingestion lag (measure actual p95/lag; do not claim targets met without data).
- Complete security hardening review (auth/RBAC, rate limits, CORS, secret rotation, log redaction, backup/restore test per `ADR-0017`).
- Finalise provider-health monitoring dashboard (`FR-022`), runbooks, and deployment approval checklist.

### 4. ML Developer Work (ML Workstream Owner)
- Run final regression, latency, memory, and fallback evaluation on the Python FastAPI ML service (if retained) and final AI grounding benchmark on Shakti.
- Audit all ML/AI disclaimers, model metadata, and monitoring metrics (error rate, schema rejection, latency).
- Sign off on ML release readiness and known limitations log.

### 5. Dependencies Between Workstreams
- Joint E2E, load, and security testing require FE + BE + ML integrated on staging.
- Release sign-off requires all three owners + product owner approval.

### 6. Deliverables Expected
- **FE:** QA/accessibility report, measured client performance notes, and release build evidence.
- **BE:** Load test report, security/backup-restore verification, monitoring dashboards, and incident runbook.
- **ML:** Final ML/AI evaluation report, known limitations register, and ML release sign-off.

### 7. Integration Tasks
- Full staging smoke tests across Everyday, Trip Planning, Packing, Heat-Health, Alerts, Shakti, and (if approved) Municipal/ML flows.
- Failure drills: weather outage, stale alert feed, ML service down, LLM service down, route provider timeout.

### 8. Testing Requirements
- Complete test matrix in `docs/testing/TEST_STRATEGY.md` executed against staging with captured evidence; zero open critical safety/security defects.

### 9. Definition of Done
- Every P0 PRD requirement (`FR-001`–`FR-013`, `FR-022`) verified with real evidence.
- Known limitations clearly documented; monitoring and rollback verified.

### 10. Phase Acceptance Criteria
- Joint Phase 6 / Release acceptance record signed off using [`PHASE_ACCEPTANCE_TEMPLATE.md`](PHASE_ACCEPTANCE_TEMPLATE.md).
- Product-owner approval for controlled pilot launch.

### 11. Progression Blockers
- Any open critical/high security, privacy, or safety defect.
- Unverified backup/restore or missing provider-health alerting.
- Unmeasured performance/test claims or undocumented known limitations.
