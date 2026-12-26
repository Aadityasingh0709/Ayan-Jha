# Taap Chetna — Existing Product Context

> **Purpose of this document:** Give the coding LLM and product team a source-grounded understanding of the existing Taap Chetna product before it is integrated with Weatherise.
>
> **Inspection snapshot:** 26 December 2026  
> **Repository:** <https://github.com/Aadityasingh0709/taap-chetna>  
> **Branch inspected:** `main`  
> **Primary supplied document:** `README.md` supplied by the product owner  
> **Evidence level:** README review plus targeted inspection of current files on the public GitHub `main` branch. The repository was not cloned or executed in this inspection. This is not a complete source-code, security, clinical, or deployment audit.

---

## 0. How to read this document

This file deliberately separates claims by evidence type:

- **[README-DOCUMENTED]** — described in the supplied README or repository README. It is product documentation, not proof that a feature is complete or correct.
- **[CODE-OBSERVED]** — visible in a source file inspected on the repository's `main` branch. It confirms that code is present, but not that the whole user flow works in a running deployment.
- **[INFERENCE]** — a cautious interpretation of the product or architecture based on the documented/code-observed information.
- **[NOT VERIFIED]** — requires a local checkout, execution, test, deployment inspection, product-owner answer, or domain-expert validation.

### Mandatory instruction to the coding agent

Treat this document as context, not permission to change the product. Before implementation:

1. Inspect the actual local checkout and record `git rev-parse HEAD`, current branch, and working-tree status.
2. Compare the local files with this snapshot; the repository may have changed since this document was prepared.
3. Treat **current source code and tests** as evidence of implementation; treat README statements as intended/documented behaviour until verified.
4. Do not infer a feature is production-ready because a component, endpoint, diagram, model artifact, or README section exists.
5. If this document conflicts with the current repository, report the discrepancy and update this context only after review.
6. Never invent missing capabilities, APIs, data sources, test results, clinical validation, municipal partnerships, or deployment status.

---

## 1. Product identity and purpose

### 1.1 Product definition

**Taap Chetna (ताप चेतना — “Heat Awareness”)** is documented as a hyperlocal heat-health intelligence and predictive action platform for India. Its purpose is to connect local weather and heat exposure information with citizen heat-risk awareness, practical activity timing, and municipal heat-response workflows.

It is not simply a general weather application. Its distinctive focus is the effect of hot and humid environmental conditions on people, especially people with high outdoor exposure or other vulnerabilities.

### 1.2 Problem the product addresses

The README identifies four weaknesses in conventional heat governance:

1. Regional or airport observations may fail to represent neighbourhood-level heat variation.
2. Generic heat advisories do not account for differences in age, health conditions, housing, exertion, or hydration.
3. Outdoor workers may be unable to avoid outdoor work and need practical options for changing the time of activity.
4. Municipal response may be reactive and disconnected from ward-level vulnerability, cooling facilities, water distribution, and operational alerts.

### 1.3 Core product proposition

Taap Chetna attempts to provide:

- Hyperlocal weather and biometeorological context.
- Personalised heat-vulnerability estimates and precautions.
- Comparison of alternative time windows for outdoor activities.
- Origin-to-destination thermal transition awareness for travel.
- Municipal ward dashboards, officer-issued alerts, and operational recommendations.
- A conversational assistant, **Shakti (शक्ति)**, that explains heat-health context using application data.

### 1.4 Primary user groups

| User group | Documented need | Existing product surface |
|---|---|---|
| Citizen / general public | Understand local heat and weather conditions and get practical precautions | Personal Risk Calculator, weather search, Shakti |
| Outdoor worker / gig worker | Understand exposure and compare safer activity windows | Personal Risk Calculator, What-If Planner |
| Traveller / commuter | Understand thermal differences between origin and destination | Travel Risk Analyzer |
| Municipal health / disaster-management officer | View ward summaries, active alerts, and heat-health burden information | Municipal Dashboard / Authority API |
| System administrator | Manage municipal officer accreditation and accounts | Admin Portal / Admin API |

**[README-DOCUMENTED]** These personas and roles are present in the product description and RBAC table.  
**[NOT VERIFIED]** Actual deployment users, user research, adoption, and municipal authorisations were not independently verified. The README's “zero-hallucination” wording should be understood as an engineering objective, not a guarantee: the code uses grounding/context controls, but no LLM can be assumed incapable of hallucination. The product must retain deterministic data checks and failure handling.

---

## 2. Existing product capabilities

The following inventory describes Taap Chetna as it is documented and partially confirmed in the current repository. It must not be mistaken for a specification of the new Weatherise platform.

### 2.1 Hyperlocal weather and microclimate telemetry

**Purpose:** Obtain weather values for a selected or detected location and calculate heat-related indicators.

**[README-DOCUMENTED]** The README describes Open-Meteo weather data and OpenStreetMap Nominatim geocoding. Parameters include ambient temperature, apparent temperature, relative humidity, wind speed, precipitation, precipitation probability, UV-related context, hourly/daily forecast fields, heat index, and wet-bulb estimate.

**[CODE-OBSERVED]** `backend/services/weatherService.js`:

- Uses OpenStreetMap Nominatim for place search and reverse geocoding.
- Restricts the Nominatim search request to India (`countrycodes=in`).
- Has an Open-Meteo geocoder fallback when the Nominatim search fails.
- Calls the Open-Meteo forecast endpoint for weather data.
- Computes a heat index and a wet-bulb estimate in application code.
- Uses in-memory `Map` caches for weather and geocoding; the weather cache TTL is five minutes.
- Returns provenance/status fields including `isLive`, `isFallback`, `source`, `timestamp`, and location/coordinate information in its weather result objects.

**Important implementation caveats:**

1. `fetchLiveWeather()` initialises missing coordinates to Kolkata (`22.57, 88.36`). If geocoding returns no places, it can continue using those coordinates. A request for an unrecognised location could therefore retrieve Kolkata weather while retaining the requested display name. This must be fixed or safely rejected before this service is reused for destination-specific decisions.
2. If the upstream weather fetch fails, the service returns a simulated weather object from `getSimulatedWeather()`. That path sets `isLive: false`, `isFallback: true`, and `source: 'Calibrated Indian Meteorological Simulation'`. This is not a weather observation or forecast and must never be presented as live data.
3. For requested dates outside the returned forecast array, the current code applies deterministic temperature/humidity shifts to a baseline and then constructs an object with `isLive: true` and an Open-Meteo source label. That behaviour is not a genuine forecast for the requested date. Treat this as a high-priority data-integrity issue; do not reuse this path for trip forecasts until it is corrected and tested.
4. The in-memory cache is process-local. It is not a shared/distributed cache across multiple server instances.
5. The service's generated fallback hourly values and simulated weather must be explicitly distinguished from provider-returned values.

**Integration rule:** Any shared platform weather contract must carry source, fetched-at time, forecast target time, location resolution, fallback/simulation flag, and confidence/freshness metadata. Unknown or failed location resolution must not silently resolve to Kolkata or another default city.

### 2.2 Personal heat-risk assessment

**Purpose:** Produce a heat-vulnerability estimate based on environmental and user-supplied profile inputs.

**[README-DOCUMENTED]** The product describes a personal physiological risk engine involving age, chronic conditions, exertion/outdoor exposure, housing/living conditions, and hydration.

**[CODE-OBSERVED]** `backend/controllers/citizenController.js` calculates a score using:

- Temperature and relative humidity (passed in the request; defaults are currently supplied if omitted).
- Age band.
- Outdoor exposure hours.
- One `healthCondition` value.
- Living condition / housing type.
- Daily hydration amount.
- Heat-index calculation from `weatherService`.
- A score clamped to the range 10–100, then mapped to LOW, MODERATE, HIGH, or EXTREME.
- Rule-based recommendations.

The `CitizenProfile` schema includes `ageBand`, `homeLocation`, `selectedCoords`, `typicalOutdoorExposure`, `occupation`, `exposureHours`, `healthCondition`, `livingCondition`, `hydrationLiters`, `vulnerabilityScore`, and `recentExposure`.

**Important limitations and safeguards:**

- The implementation is a rule-based heuristic score, not a clinically validated diagnosis, prognostic model, or medical device.
- The inspected controller accepts a single `healthCondition` value; this does not demonstrate the README's broad statement about eight independently represented comorbidities.
- The public calculate-risk controller supplies defaults such as temperature `32` and humidity `65` when values are omitted. A caller must not describe those defaults as verified live weather.
- Current recommendation thresholds and hydration suggestions need clinical/public-health review before being treated as medically authoritative.
- Do not use this score to predict individual illness, survival, or medical outcomes.

**Integration rule:** Preserve the capability only with clear advisory language, source attribution for weather inputs, explicit “estimate” labelling, and expert review of all health thresholds and advice. Never let a general-purpose LLM generate or alter the score.

### 2.3 What-If activity time-window planner

**Purpose:** Compare candidate activity start hours and recommend the candidate with a lower calculated heat index.

**[README-DOCUMENTED]** The README describes a forward 24-hour activity/shift optimisation concept for people who need to work outdoors.

**[CODE-OBSERVED]** `backend/controllers/whatIfController.js` accepts `location`, `activity`, `date`, `durationHours`, `slots`, and `coords`, then calls `weatherService.evaluateTimeSlots()`. The service evaluates the specified hours and selects the slot with the lowest calculated heat index. If hourly provider data is not available, the service applies time-of-day temperature offsets.

**Important limitation:** The inspected implementation compares individual candidate hours; the request accepts `durationHours`, but the controller does not pass it into `evaluateTimeSlots()` and the service ranks the supplied `slotHours` rather than simulating a full continuous work/rest schedule across that duration. Do not claim a validated physiological work-rest optimisation without further code and domain review.

**Integration opportunity:** Reuse the “compare activity windows against weather conditions” concept for everyday planning and travel sightseeing. Do not reuse the heat-specific ranking blindly for all activities; define activity-specific constraints, user preferences, travel time, access, and safety rules.

### 2.4 Travel thermal transition-risk analyser

**Purpose:** Compare heat conditions at origin and destination for a proposed journey.

**[CODE-OBSERVED]** `backend/controllers/travelController.js` accepts `fromLocation`, `toLocation`, optional travel date/mode/duration and coordinates. It calls `weatherService.compareLocations()`, then returns temperature/humidity/heat-index differences, a transition-risk band, message, and precautions.

**Critical scope boundary:** This is a **thermal transition / acclimatisation risk comparison**. The controller accepts `travelMode` and `durationHours`, but the inspected calculation call to `compareLocations()` uses locations, coordinates and date; the mode/duration are returned as metadata and are not evidently part of the thermal comparison formula. It is not a full travel planner and does not, based on the inspected endpoint, implement:

- Route search or navigation.
- Turn-by-turn directions.
- Road closure checks.
- Landslide/flood/accessibility verification.
- Itinerary generation or reordering.
- Accommodation/transport booking.
- Live crowd-density recommendations.

Do not tell the coding LLM that Taap Chetna already has dynamic rerouting or a complete trip planner.

### 2.5 Municipal authority dashboard and alert management

**Purpose:** Support municipal officer visibility and manual public heat-alert workflows.

**[README-DOCUMENTED]** The README describes ward vulnerability displays, alert dispatch, cooling centre/water tanker recommendations, and a macro heat-health burden panel.

**[CODE-OBSERVED]** `backend/controllers/authorityController.js`:

- Loads municipal/ward data and active alert records.
- Returns dashboard, ward, alert, recommendation, and heat-burden information.
- Supports creating and updating Alert records through officer routes.
- Includes fallback ward records for Kolkata Municipal Corporation Wards 17–24.
- Enriches ward cards using city weather plus a heuristic temperature/humidity/heat-index offset.

**Critical data-provenance caveat:** The inspected ward enrichment logic derives offsets partly from `treeCanopy` and, when this is absent, from the ward array index. It is not proof of independently measured ward-level weather sensors or validated ward microclimate observations. Results must be labelled as estimates/heuristics unless an authoritative ward data source is added and validated.

**Alert scope:** The inspected flow supports officer-created database alerts. This inspection did not find evidence that Taap Chetna currently ingests official IMD/NDMA emergency feeds or automatically verifies road closures. Do not describe officer-issued alerts as integrated government alerts.

### 2.6 Administrative officer accreditation

**Purpose:** Manage municipal officer requests and account provisioning.

**[CODE-OBSERVED]** `backend/controllers/adminController.js` supports request listing, approval, rejection, officer listing, officer update and direct officer creation. Approval/creation generates a temporary password and creates a municipal officer account.

**Integration rule:** Keep privileged municipal administration separate from ordinary consumer travel/weather permissions. Reuse the workflow only if the combined product retains a municipal authority product surface.

### 2.7 Shakti (शक्ति) conversational assistant

**Purpose:** A citizen-facing heat-health conversational assistant that uses application context, weather telemetry, and selected tools to answer relevant questions.

**[README-DOCUMENTED]** Shakti is described as a bilingual English/Hindi assistant for heat-health precautions, outdoor work, commuting, festival/pandal planning, and other climate-health use cases. The README describes speech playback via browser Web Speech API.

**[CODE-OBSERVED]** The inspected backend includes:

- `backend/controllers/shaktiController.js`: request validation, guest/optional-auth handling, rate limiting, history truncation, context enrichment, provider invocation, and verified-weather fallback response construction.
- `backend/services/shaktiContextService.js`: intent classification and a five-level location-resolution order.
- `backend/services/shaktiSystemPrompt.js`: assistant role and safety/data-integrity instructions.
- `backend/services/shaktiTools.js`: explicit tool definitions and server-side allowlisted tool execution.
- `backend/services/aiProvider.js`: provider adapter for Ollama and Groq.

#### Shakti location resolution order

1. Explicit place in the latest query.
2. Currently selected location in the client context.
3. Authenticated user's profile location.
4. Browser coordinates, reverse-geocoded.
5. No location: ask the user; do not guess.

#### Shakti context and safety behaviours

- Intent classification distinguishes weather, temperature, rain, heat risk, travel, comparison, and festival/evening-style queries.
- For relevant intents it enriches the conversation with weather service data.
- The controller validates message objects, limits content length, retains a bounded conversation history, and applies an in-memory per-IP rate limiter.
- The system prompt says not to invent weather or personal risk scores, distinguishes weather from physiological heat risk, and says the assistant is not a doctor.
- The assistant has a verified-weather response path when generation times out or is incomplete.

**Integration opportunity:** Shakti is the strongest existing conversational foundation for a unified assistant, but its current role and prompt are heat-health-specific. Do not simply replace its system prompt with a broad travel persona. Introduce domain-specific intent routing and bounded tools for general weather, itinerary, packing, crowd and verified travel disruption only after the underlying data services exist.

**Provider discrepancy:** The README describes Groq using Llama 3.3 70B. The current inspected `aiProvider.js` sets a different default Groq model (`qwen/qwen3.8-27b`) unless overridden by `GROQ_MODEL`. The code chooses provider based on `AI_PROVIDER`; the inspected dispatcher does not automatically switch from Ollama to Groq when Ollama fails. Verify the actual configured environment and test failure behaviour before describing a live automatic fallback.

---

## 3. Existing user interface and navigation

**[CODE-OBSERVED]** `frontend/src/App.jsx` uses React Router and defines these routes:

| Route | Main component | Access pattern observed |
|---|---|---|
| `/` | `PersonalRiskCalculator` | Citizen/guest path; officer/admin redirected to their own route |
| `/travel` | `TravelRiskAnalyzer` | Citizen/guest path |
| `/what-if` | `WhatIfPlanner` | Citizen/guest path |
| `/authority` | `MunicipalDashboard` | Municipal Officer only |
| `/admin` | `AdminPortal` | System Admin only |

The root application imports `AuthProvider`, `ThemeProvider`, `ShaktiProvider`, a navbar, a Shakti assistant component, footer and scroll/accessibility components.

**[README-DOCUMENTED]** The README lists reusable UI components for the risk calculator, What-If planner, travel analyser, municipal dashboard, admin portal, authentication, place search, and Shakti chat UI.

**[NOT VERIFIED]** Visual quality, accessibility, mobile responsiveness, performance, route edge cases, and functional correctness have not been tested in a running browser during this review.

---

## 4. Current technical architecture

### 4.1 Architecture summary

Taap Chetna is currently described and structured as a three-service local development setup:

1. React/Vite frontend.
2. Node.js/Express REST API and MongoDB persistence.
3. Python/FastAPI ML inference service.

Shakti also connects the Node backend to a configured local Ollama or cloud Groq provider.

### 4.2 Stack evidenced by README and inspected manifests

| Layer | Current technology / evidence | Notes |
|---|---|---|
| Frontend | React, Vite, Tailwind CSS | README badges and `frontend/package.json` |
| Frontend routing | React Router | `frontend/package.json` and `App.jsx` |
| Maps/charts UI dependencies | Leaflet, React-Leaflet, Recharts | Present in frontend dependencies; dependency presence does not prove a production navigation or crowd feature |
| Backend | Node.js, Express (CommonJS) | `backend/package.json`, `backend/index.js` |
| Persistence | MongoDB via Mongoose | README and backend model imports |
| HTTP client | Axios | Backend/frontend manifests |
| Authentication | JWT and bcryptjs | User model and auth middleware |
| ML API | Python, FastAPI, Uvicorn | `ml/serve.py` and root scripts |
| ML libraries | XGBoost, scikit-learn, pandas, NumPy, joblib | README setup and ML report |
| Conversational AI | Ollama and Groq SDK | `aiProvider.js` |
| Geocoding/weather | OSM Nominatim, Open-Meteo | `weatherService.js` |
| Local orchestration | `concurrently` | root `package.json` script |

The README's badges say Node.js 20 LTS and React 19. The inspected frontend manifest specifies React `^19.2.8`, Vite `^8.3.0`, Tailwind CSS `^4.3.3`, React Router `^7.18.4`, Leaflet `^1.9.4`, React-Leaflet `^5.0.0`, and Recharts `^3.10.1`. Backend manifest specifies Express `^4.19.2`, Mongoose `^8.5.2`, Axios, bcryptjs, jsonwebtoken, groq-sdk, helmet and morgan. Confirm actual installed versions from lockfiles in the local checkout before changes.

### 4.3 Main repository areas

**[README-DOCUMENTED]** The repository layout is presented as:

```text
taap-chetna/
├── frontend/
│   └── src/
│       ├── components/
│       ├── context/
│       ├── data/
│       ├── services/
│       ├── App.jsx
│       └── main.jsx
├── backend/
│   ├── config/
│   ├── controllers/
│   ├── middleware/
│   ├── models/
│   ├── routes/
│   ├── services/
│   └── index.js
├── ml/
│   ├── data/
│   ├── models/
│   ├── scripts/
│   ├── utils/
│   ├── train_pipeline.py
│   └── serve.py
├── ML_REPORT.md
├── README.md
├── package.json
└── start-all.bat
```

This is a README-described structure, not a verified exhaustive tree. The source files inspected include `backend/models/CitizenProfile.js`, which is not shown in the README's listed model files. The coding agent must inspect the real local tree before relying on this map.

### 4.4 Runtime ports and startup

**[README-DOCUMENTED / CODE-OBSERVED]** The root development script starts:

- Frontend Vite dev server: port `5173` (README).
- Express backend: port `5000` (README and backend entrypoint default).
- FastAPI ML service: `127.0.0.1:5001` (root script and ML entrypoint).

Root `package.json` has a `dev` script that runs backend, frontend, and ML service concurrently. It also defines install and model-training/ML-serving scripts.

**Not a production deployment design:** Do not assume the development orchestration, ports, local Ollama, or localhost service URLs are production-ready.

---

## 5. Existing backend API surface

The following is the API surface documented in the README and/or confirmed by route/controller files. Confirm exact request/response schemas in the local code before wiring a new client.

| Method | Endpoint | Purpose | Access evidenced/documented |
|---|---|---|---|
| `POST` | `/api/auth/register` | Citizen registration | Public |
| `POST` | `/api/auth/login` | Login and JWT | Public |
| `GET` | `/api/auth/me` | Current user/profile | Authenticated |
| `GET` | `/api/citizen/profile` | Read citizen profile | Authenticated |
| `PUT` | `/api/citizen/profile` | Update citizen profile | Authenticated |
| `POST` | `/api/citizen/calculate-risk` | Calculate heat vulnerability estimate | Public |
| `GET` | `/api/weather/search` | Geocode/search places | Public; controller expects query parameter `q` |
| `GET` | `/api/weather/reverse` | Reverse geocode coordinates | Public |
| `GET` | `/api/weather/current` | Current weather/heat metrics | Public |
| `GET` | `/api/weather/forecast` | Hourly forecast series | Public |
| `POST` | `/api/travel/check` | Origin/destination thermal comparison | Public |
| `POST` | `/api/whatif/compare` | Compare candidate activity time slots | Public |
| `GET` | `/api/shakti/status` | Assistant provider status | Public |
| `POST` | `/api/shakti/chat` | Context-enriched assistant conversation | Public with optional JWT profile context |
| `GET` | `/api/authority/dashboard` | Municipal dashboard payload | Municipal Officer |
| `GET` | `/api/authority/wards` | Ward list and calculated summaries | Municipal Officer |
| `GET` | `/api/authority/alerts` | Alert history | Municipal Officer |
| `POST` | `/api/authority/alerts` | Create/broadcast stored municipal alert | Municipal Officer |
| `PATCH` | `/api/authority/alerts/:id` | Update alert status/actions | Municipal Officer |
| `GET` | `/api/authority/recommendations` | Rule-based operational suggestions | Municipal Officer |
| `GET` | `/api/authority/heat-health-burden` | Query macro heat-health ML burden | Municipal Officer |
| `GET` | `/api/admin/requests` | Officer accreditation requests | System Admin |
| `POST` | `/api/admin/requests/:id/approve` | Approve officer request | System Admin |
| `POST` | `/api/admin/requests/:id/reject` | Reject officer request | System Admin |
| `GET` | `/api/admin/authorities` | List officers | System Admin |
| `PATCH` | `/api/admin/authorities/:id` | Update officer | System Admin |
| `POST` | `/api/admin/authorities` | Create officer | System Admin |
| `GET` | `:5001/health` | ML service health | Internal service |
| `GET` | `:5001/model-info` | Model metadata | Internal service |
| `POST` | `:5001/predict` | State-level heat-health burden prediction | Internal service |
| `GET` | `:5001/state-burden/{state}` | State baseline lookup | Internal service |

### API documentation discrepancy

The supplied README describes the weather search query parameter as `query=...` in its API reference, while the inspected `weatherController.js` reads `req.query.q`. The live request contract should be read from the controller and tested; update the README or API implementation only after the intended contract is agreed.

---

## 6. Data model and roles

### 6.1 Roles

**[CODE-OBSERVED]** `backend/models/User.js` defines roles:

- `CITIZEN`
- `MUNICIPAL_OFFICER`
- `SYSTEM_ADMIN`

The User model includes name, email, password hash, role, citizen-related fields such as age band/home location, and officer-related municipality/ward fields.

### 6.2 Main records

**[CODE-OBSERVED]** Models inspected or imported include:

- `User`
- `CitizenProfile`
- `Ward`
- `Alert`
- `AuthorityRequest`

`CitizenProfile` is a separate profile document related one-to-one to a User. It contains heat-risk-related information. `Alert` stores ward, municipality, risk level, status, issuer, message, and actions.

**Important:** README structure does not list `CitizenProfile`, while the inspected `citizenController.js` imports it. Reconcile the repository tree and README rather than relying on the stale structure block.

### 6.3 RBAC

The README's RBAC matrix distinguishes citizen access to personal heat risk, What-If, travel thermal analysis, weather and Shakti from municipal officer access to ward and alert functions and System Admin access to accreditation and account management. Route middleware confirms role-gating on authority and admin route groups.

Preserve this separation when building the combined platform. Consumer travel access must not grant municipal alert-authoring or administrative privileges.

---

## 7. Macro heat-health ML subsystem

### 7.1 Intended purpose

**[README-DOCUMENTED]** The ML subsystem estimates population-level, state-year heat-health burden for municipal preparedness and resource prioritisation. It is explicitly not intended to predict an individual citizen's survival or clinical outcome.

### 7.2 Data and model

The README and `ML_REPORT.md` describe:

- NCRB heatstroke mortality history for 2001–2014.
- NASA POWER environmental reanalysis.
- State-year aggregation, with 336 state-year observations described in the report.
- A chronological train/validation/test split: 2001–2010 training, 2011–2012 validation, 2013–2014 held-out test.
- An XGBoost primary model with a temporally valid expanding historical baseline feature.
- A Decision Tree baseline and an XGBoost ablation model.
- A held-out test R² of approximately 0.46 for the selected XGBoost model, as reported by the project.

### 7.3 Interpretation boundary

The ML report explicitly warns that the result is a **macro-level prioritisation signal**, not a precise clinical model. The dataset is small, historical and affected by administrative reporting heterogeneity. The estimate must not be labelled as an individual risk score or presented as a validated forecast of actual current casualties.

**[CODE-OBSERVED]** `ml/serve.py` loads serialized model/schema artifacts and exposes FastAPI endpoints. `heatBurdenService.js` calls the Python API and falls back to local schema/baseline information when the service is unavailable.

### 7.4 Time/currentness caveats

- The ML report's target data range is historical (2001–2014).
- `heatBurdenService.js` defaults the year parameter to 2024.
- The inspected municipal dashboard controller calls the burden service with a hard-coded year of 2024.
- Do not describe this as a model trained on current 2026 observations or as a live casualty forecast.
- The dashboard passes a weather object into `heatBurdenService`; the service checks for `weatherData.temp` when mapping summer temperature, while the inspected weather service returns `temperature`. This may mean the live temperature field is not forwarded to that ML request; verify and test the mapping.
- Before continued use, the product owner and ML owner must approve how outputs are labelled, what years the model supports, whether re-training is planned, and how uncertainty is communicated.

---

## 8. Current external data providers and provenance

| Provider/data | Use evidenced in Taap Chetna | Not established by this inspection |
|---|---|---|
| Open-Meteo | Weather/forecast endpoint | Official government warning source; route closure authority; crowd data |
| OpenStreetMap Nominatim | Forward/reverse geocoding | Guaranteed real-time road accessibility or routing safety |
| NCRB historical records | Historical heatstroke mortality data for ML | Current real-time health surveillance |
| NASA POWER | Historical/reanalysis environmental features for ML | Real-time neighbourhood sensor network |
| Ollama | Local LLM inference | Product-wide production LLM operations |
| Groq | Cloud LLM inference option | Automatic failover unless verified in current code/configuration |

Do not infer IMD, NDMA, SDMA, DDMA, traffic, emergency-service or live crowd integrations from the README's framework-alignment statements. Those may be product goals or standards references, but the inspected current weather source code uses Open-Meteo and Nominatim.

---

## 9. High-priority verification and risk notes

These are not optional footnotes. They should be reviewed before any Taap Chetna code is reused for safety-critical decisions.

| ID | Observation | Why it matters | Required action |
|---|---|---|---|
| TC-V01 | Unknown geocoding result can fall back to Kolkata coordinates in `weatherService.js`. | Could associate the wrong city's weather with a requested place. | Reject unresolved locations or return an explicit location error; add regression tests. |
| TC-V02 | Weather outage path returns simulated data. | Users may confuse simulation with live weather if UI/provenance is lost. | Preserve `isFallback`/source; visibly label simulation; disable safety decisions based on simulated data. |
| TC-V03 | Out-of-range target dates may use deterministic date-seeded temperature/humidity shifts while result metadata can still say `isLive: true`. | A generated approximation could be mistaken for a genuine forecast. | Remove this behaviour for product forecasts or mark unavailable/estimated; test forecast-range boundaries. |
| TC-V04 | Ward weather values are adjusted from city weather using heuristic canopy/index offsets. | Not independent ward observations; false precision risk. | Label as heuristic estimate or integrate validated ward-level data. |
| TC-V05 | Citizen risk calculation uses heuristic scoring and request defaults. | Could be mistaken for a clinically validated or live-weather risk assessment. | Require explicit verified inputs; obtain clinical/public-health review; use advisory disclaimer. |
| TC-V06 | README describes eight comorbidities; inspected score code represents a single `healthCondition` input and a smaller set of scoring branches. | Product documentation and implementation scope differ. | Inspect UI, tools and schema; reconcile supported condition set. |
| TC-V07 | README says Groq Llama 3.3 70B; inspected code default is `qwen/qwen3.8-27b` unless overridden. | Model/runtime documentation may be stale. | Check environment, pin actual model, update docs and add provider tests. |
| TC-V08 | README implies automatic local-to-cloud AI fallback; provider dispatcher is selected by `AI_PROVIDER`, and Ollama failures throw an error in inspected path. | Availability expectation may be inaccurate. | Decide and implement explicit failover policy or update docs. |
| TC-V09 | `shaktiController.js` contains a fallback JWT verification secret, while auth middleware expects `JWT_SECRET`. | Weak fallback secret is a security concern. | Remove insecure defaults; require strong secret configuration; test guest/auth paths. |
| TC-V10 | Demo credentials are documented and seed code includes sample accounts. | Public demo accounts must never be production credentials. | Gate seeding to explicit non-production command; rotate or disable demo credentials in any deployed environment. |
| TC-V11 | Backend entrypoint seeds data when `NODE_ENV !== 'production'` or explicit seed flag is set. | An incorrectly configured environment could seed demo records. | Require explicit seed command/flag in deployment and validate environment configuration. |
| TC-V12 | Search query parameter differs between README and controller (`query` vs `q`). | Integrations can silently fail. | Make contract explicit and cover with API tests. |
| TC-V13 | Macro ML uses old state-year data and dashboard year 2024. | Not a current high-resolution risk forecast. | Label as historical-pattern estimate; review supported year and deployment intent. |
| TC-V14 | Dashboard passes weather object to `heatBurdenService`, which checks `weatherData.temp`; weather service returns `temperature`. | Current temperature may not be sent to the ML inference payload as intended. | Verify field mapping and add a controller/service integration test. |
| TC-V15 | Travel controller accepts mode/duration but does not pass them into the thermal comparison calculation. | Users may believe mode/duration influence the result when the inspected calculation does not show that. | Clarify UX/API semantics or implement and test mode/duration effects. |
| TC-V16 | What-If controller accepts duration but the inspected slot evaluation ranks candidate hours without duration-aware window simulation. | The feature may overstate continuous work-shift optimisation. | Align label/UX with current capability or implement duration-aware logic and validate it. |

---

## 10. What Taap Chetna does not currently prove it can do

Unless further source inspection, tests, or integrations establish otherwise, do **not** claim that current Taap Chetna already provides:

- Full trip creation, itinerary generation, accommodation discovery or booking.
- Turn-by-turn navigation or multi-route selection.
- Verified road closure, landslide, flood or access-condition feeds.
- Automatic dynamic rerouting based on official disruption data.
- Real-time crowd-density measurement or predictive crowd movement.
- Official IMD/NDMA emergency alert ingestion.
- A verified sensor network for ward-level microclimate telemetry.
- Clinically validated individual heatstroke prediction.
- A real-time epidemiological case/death surveillance system.

These can be future capabilities of the combined platform, but must be built or integrated with verified providers and explicit data quality controls.

---

## 11. Integration principles for the combined platform

1. **Preserve the heat-health domain as a distinct capability.** Do not flatten it into generic weather cards.
2. **Reuse only after verification.** Audit current formulas, fallback behaviour, security, tests, and data provenance before moving code.
3. **Keep weather facts separate from computed heat-health estimates.** Make raw observations, forecast values, derived indices, heuristic estimates and simulations distinguishable.
4. **Keep citizen and municipal roles separate.** Public trip planning must not gain municipal authority functions.
5. **Keep the macro ML model in its proper scope.** It is not a crowd model, route model, personal health model, or short-term weather model.
6. **Treat Shakti as a domain-grounded assistant foundation.** The LLM must explain trusted data; it must not create missing data or decide safety from unsupported assumptions.
7. **Do not confuse travel thermal analysis with travel navigation.** The former is an existing feature; the latter is a new Weatherise requirement.
8. **Make provenance visible.** Every weather/alert/crowd/road fact must include source, timestamp, geographic scope and status where the source supports it.
9. **Fail closed for safety-sensitive uncertainty.** If the system cannot verify whether a route is open/safe, say that it cannot verify it and direct users to official instructions; do not suggest it as safe.
10. **Do not change Taap Chetna behaviour as collateral work.** Use small, testable integration steps and preserve existing behaviour unless an approved change request says otherwise.

---

## 12. Repository references inspected

The following public repository files were used as source evidence. The local coding agent should inspect these files again in the actual checkout because `main` can change.

### Repository and manifests

- Repository: <https://github.com/Aadityasingh0709/taap-chetna>
- README: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/README.md>
- Root package: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/package.json>
- Backend package: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/package.json>
- Frontend package: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/frontend/package.json>
- ML report: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/ML_REPORT.md>

### Backend entry points, controllers and routes

- Backend entrypoint: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/index.js>
- Citizen controller: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/controllers/citizenController.js>
- Weather controller: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/controllers/weatherController.js>
- Travel controller: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/controllers/travelController.js>
- What-If controller: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/controllers/whatIfController.js>
- Authority controller: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/controllers/authorityController.js>
- Admin controller: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/controllers/adminController.js>
- Shakti controller: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/controllers/shaktiController.js>
- Citizen route: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/routes/citizen.js>
- Weather route: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/routes/weather.js>
- Authority route: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/routes/authority.js>
- Admin route: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/routes/admin.js>
- Shakti route: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/routes/shakti.js>

### Backend services and models

- Weather service: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/services/weatherService.js>
- Shakti context: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/services/shaktiContextService.js>
- Shakti AI provider: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/services/aiProvider.js>
- Shakti system prompt: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/services/shaktiSystemPrompt.js>
- Shakti tools: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/services/shaktiTools.js>
- Heat-burden service: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/services/heatBurdenService.js>
- User model: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/models/User.js>
- Citizen profile model: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/models/CitizenProfile.js>
- Alert model: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/models/Alert.js>
- Auth middleware: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/middleware/auth.js>
- Seed script: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/backend/config/seed.js>

### Frontend and ML

- Frontend app routes: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/frontend/src/App.jsx>
- ML inference service: <https://github.com/Aadityasingh0709/taap-chetna/blob/main/ml/serve.py>

---

## 13. Outstanding information needed from the product owner/team

The coding agent must list these as open questions rather than answering them by guesswork:

1. Is Taap Chetna intended to remain a separately accessible municipal/heat-health product inside the unified platform, or is it being absorbed as a domain module?
2. Should the name **Shakti** remain the heat-health assistant, become the overall unified assistant, or be replaced by a new brand/persona?
3. Which current Taap Chetna screens and workflows are mandatory to preserve for the first combined release?
4. Are municipal officer dashboards and public alert broadcasting in the combined product's MVP?
5. Are there official IMD/NDMA/SDMA/DDMA API credentials, data-sharing agreements, or operational contacts not documented in the repository?
6. Are there validated ward boundary, canopy, cooling-centre, water-tanker, hospital or sensor datasets available outside the repository?
7. Has a qualified clinical/public-health reviewer approved the current personal-risk scoring formula and hydration advice?
8. Is the ML model expected to remain in the product, and who owns model governance and re-training?
9. Which user data is allowed to migrate, and what consent/retention rules apply?
10. Is the integration expected to occur in the existing Taap Chetna repository, a new monorepo, or a new Weatherise repository?

---

**End of Taap Chetna Existing Product Context.**
