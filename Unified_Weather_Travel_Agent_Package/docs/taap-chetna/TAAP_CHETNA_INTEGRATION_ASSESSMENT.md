# Taap Chetna + Weatherise — Integration Assessment

> **Purpose:** Define a cautious, evidence-based approach for combining the existing Taap Chetna product with the Weatherise vision. This is an integration recommendation and decision record draft, not authorisation to change code.
>
> **Assessment date:** 26 December 2026  
> **Existing product repository:** <https://github.com/Aadityasingh0709/taap-chetna> (`main`)  
> **Inputs:** Taap Chetna README supplied by the product owner, targeted source inspection of the public repository, and the unified-platform PRD/plan/system-design documents in this project.
>
> **Inspection limitation:** The repository was inspected through README and selected raw source files on GitHub. A local clone/build/test suite was not run. Findings below are explicitly marked as documented, code-observed, inferred, or proposed.

---

## 1. Executive recommendation

### 1.1 Recommendation in one sentence

**Do not merge Taap Chetna and Weatherise as two complete applications or rewrite Taap Chetna wholesale; preserve Taap Chetna's validated domain capabilities as a distinct heat-health/resilience module and build Weatherise's broader everyday-weather and travel capabilities around shared, trustworthy location, weather, alert, activity and recommendation services.**

### 1.2 What Taap Chetna contributes

Taap Chetna's differentiated value is its heat-health domain:

- Heat-index and wet-bulb calculations from weather inputs.
- Personal heat-vulnerability estimates using profile/exposure inputs.
- Activity time-window comparison for heat exposure.
- Origin/destination thermal transition analysis.
- Municipal ward dashboard and officer-issued heat alerts.
- State-level historical heat-health burden ML support.
- Shakti, a contextual heat-health conversational assistant.

### 1.3 What Weatherise adds

The Weatherise concept expands beyond heat into a daily-life and travel companion:

- General weather summaries and forecasts.
- Daily planning based on weather and user activities.
- Travel discovery and itinerary planning.
- Crowd-aware timing and recommendations.
- Dynamic itinerary adaptation.
- Road/route disruption and hazard-awareness workflows.
- Smart packing based on destination, dates, weather and activities.
- Everyday recommendations when the user is not travelling.

Most of these are new capabilities, not existing Taap Chetna functions.

### 1.4 Recommended product model

Build one product experience with shared platform services and clearly separated domain modules:

1. **Shared Context & Location Layer** — location selection, profile location, GPS, trip locations, timezone, geocoding and consent.
2. **Weather Intelligence** — observations, forecasts, weather source provenance and weather quality/freshness.
3. **Heat-Health Intelligence (Taap Chetna domain)** — heat index, wet-bulb estimate, personal heat risk and activity exposure advice.
4. **Everyday Planner** — work/commute/outdoor activity planning and weather-aware suggestions.
5. **Travel Planner (Weatherise domain)** — destination discovery, itineraries, travel legs and activity scheduling.
6. **Travel Conditions & Safety** — verified warnings, official alerts, road/access disruptions and safe fallback messaging.
7. **Crowd Intelligence** — observed or estimated crowd signals with clear source/confidence labels.
8. **Packing Assistant** — weather/destination/activity-specific checklist.
9. **Conversational Assistant** — Shakti-derived context-grounded conversational interface with domain routing and allowlisted actions.
10. **Municipal Operations (optional product surface)** — officer role, ward overview, public heat alerts and municipal action workflows.

Do not build these as tightly coupled screens that directly call one another's controllers. They should exchange data through explicit backend service contracts.

---

## 2. Evidence and confidence convention

- **[DOCUMENTED]** Described in Taap Chetna README or PRD.
- **[CODE-OBSERVED]** Confirmed in selected source files on repository `main` at the assessment date.
- **[INFERENCE]** Reasonable conclusion, not a verified product requirement or code fact.
- **[PROPOSED]** Recommended future design; requires product/engineering approval.
- **[OPEN]** Requires owner, domain expert, data provider or repository-level verification.

No proposed capability should be described as already implemented.

---

## 3. Capability inventory and integration decision

| Taap Chetna capability | Current evidence | Recommended treatment | Reason / integration notes |
|---|---|---|---|
| Weather search and location resolution | [CODE-OBSERVED] OSM Nominatim with Open-Meteo geocoding fallback | **Retain and harden** | Useful shared base. Fix silent Kolkata coordinate fallback and define a provider-neutral location contract. |
| Current weather and forecast retrieval | [CODE-OBSERVED] Open-Meteo-backed service with five-minute in-memory cache | **Retain and refactor** | Reuse provider adapter concepts, but make source, timestamp, freshness, forecast horizon, fallback and units explicit. |
| Heat-index and wet-bulb calculations | [CODE-OBSERVED] deterministic functions in `weatherService.js` | **Retain after domain review** | Valuable Taap Chetna domain logic. Add unit/bounds tests and review scientific applicability before safety-critical reuse. |
| Personal heat-risk score | [CODE-OBSERVED] rule-based scoring in `citizenController.js` | **Retain behind heat-health domain; validate** | Do not turn into a general “health score.” Make the formula/version/input provenance explicit and obtain clinical/public-health review. |
| What-If time-window planner | [CODE-OBSERVED] evaluates candidate hours and chooses lower heat-index slot | **Retain and generalise carefully** | Reuse the idea for weather-aware activity timing; add activity duration/constraints and explain whether results are provider forecast, heuristic or simulated. |
| Travel thermal transition analyser | [CODE-OBSERVED] compares origin/destination heat conditions | **Retain as a travel sub-feature** | Useful for heat acclimatisation. It is not routing, navigation, itinerary planning or access verification. |
| Municipal ward dashboard | [CODE-OBSERVED] officer dashboard, ward data and heuristic city-weather enrichment | **Retain as separate optional module; label estimates** | Valuable B2G/municipal capability, but not necessarily a consumer MVP requirement. Avoid treating heuristic ward values as measured data. |
| Officer-authored heat alerts | [CODE-OBSERVED] CRUD-style alert creation/update in database under officer RBAC | **Retain if municipal module remains** | Keep authorisation, audit history and alert scope separate from external official alerts. Clearly distinguish official alert vs locally authored advisory. |
| Municipal action recommendations | [CODE-OBSERVED] rule-based recommendation arrays | **Retain and review** | Useful as municipal playbook suggestions; must not be presented as automatic authority decisions. |
| Macro heat-health ML | [CODE-OBSERVED] FastAPI/XGBoost inference and offline fallback; [DOCUMENTED] 2001–2014 data and limited held-out results | **Retain only for approved municipal scope; do not expand use** | Keep macro population-level only. Not a personal model, crowd model, travel model or current weather forecast. Revalidate model and year handling. |
| Shakti assistant | [CODE-OBSERVED] context enrichment, location resolver, tool allowlist, Ollama/Groq adapter | **Retain the architecture; expand by bounded domains** | Reuse data-grounded assistant pattern. Keep heat-health safeguards and add weather/travel/packing tools only after those services exist. |
| Shakti voice playback | [README-DOCUMENTED] browser TTS | **Retain if accessibility-tested** | Check current frontend implementation, voice availability and Hindi/English behaviour. |
| General trip planner | Not evidenced in inspected code | **Build new** | Requires destination discovery, itinerary model, timing, transport and user preference logic. |
| Map-based route guidance | Leaflet dependencies exist, but no route engine evidenced in inspected Taap Chetna endpoints | **Build/integrate new** | A map library is not a routing provider. Choose route services and licensing separately. |
| Official disaster alert ingestion | Not evidenced in inspected service code | **Build/integrate new after provider validation** | Requires source registry, official feed verification, timestamps, geography and alert semantics. |
| Road closure / landslide / flood route validation | Not evidenced in inspected code | **Build/integrate new** | Do not infer road safety from rainfall or map routing alone. Requires authoritative incident/closure data. |
| Crowd density and crowd movement | Not evidenced in inspected code | **Build/integrate new / validate data access** | Need provider coverage, privacy, freshness and observed-vs-predicted labels. |
| Smart packing | Not evidenced in inspected code | **Build new** | Can begin with deterministic rules using trip dates, forecast and planned activities. |
| Daily activity planner | Partially adjacent to What-If planner; no full everyday planner evidenced | **Build new, reuse time-window concept** | Requires personal preferences, schedule/context and notifications. |

---

## 4. The most important product boundary: thermal travel risk is not travel planning

Taap Chetna's existing `/api/travel/check` and `TravelRiskAnalyzer` compare thermal conditions between an origin and destination. The endpoint takes origin, destination, date/mode/duration information and returns thermal differences and precautions.

The new Weatherise travel module must solve a different and broader problem:

- Create and edit trips.
- Discover and save destinations/points of interest.
- Build day-by-day itineraries.
- Order places by geography, opening hours, travel time and user preference.
- Use weather to schedule suitable activities.
- Use crowd signals to improve timing.
- Detect disruptions and identify affected itinerary legs.
- Suggest an alternative only when route/access status is sufficiently verified.
- Re-plan the remainder of the day with user approval.

**Required implementation rule:** Keep Taap Chetna's thermal transition analyser as an optional heat-risk check attached to a trip leg or destination change. Do not rename it to “dynamic rerouting” or claim it provides road navigation.

---

## 5. Target combined product architecture

### 5.1 Recommended logical modules

```mermaid
flowchart TB
  subgraph Client[Unified Consumer App]
    Home[Everyday Home]
    Weather[Weather View]
    Trip[Travel Planner]
    Pack[Packing Assistant]
    Alerts[Alerts Centre]
    Chat[Shakti / Unified Assistant]
  end

  subgraph Shared[Shared Platform Services]
    Identity[Identity, Roles & Preferences]
    Location[Location & Context Resolver]
    Notify[Notification Service]
    Provenance[Data Provenance & Freshness]
    Explain[Recommendation / Explanation Service]
  end

  subgraph Domains[Domain Services]
    WeatherSvc[Weather Intelligence]
    Heat[Taap Chetna Heat-Health]
    Daily[Everyday Activity Planner]
    Itinerary[Travel & Itinerary]
    Routes[Route & Travel Conditions]
    Crowd[Crowd Intelligence]
    Packing[Smart Packing]
    Municipal[Municipal Operations - Optional]
  end

  subgraph Providers[External / Internal Providers]
    WeatherAPI[Weather Providers]
    Geo[Geocoding / Places / Maps]
    Official[Official Hazard & Alert Sources]
    CrowdData[Crowd / Popularity Sources]
    LLM[LLM Provider Adapter]
    ML[Existing Heat-Burden ML Service]
    DB[(Platform Database)]
  end

  Home --> WeatherSvc
  Weather --> WeatherSvc
  Trip --> Itinerary
  Trip --> Routes
  Pack --> Packing
  Alerts --> Notify
  Chat --> Location
  Chat --> Explain
  Chat --> WeatherSvc
  Chat --> Heat
  Chat --> Itinerary
  Chat --> Packing
  Identity --> DB
  Location --> Geo
  Location --> DB
  WeatherSvc --> WeatherAPI
  WeatherSvc --> Provenance
  Heat --> WeatherSvc
  Itinerary --> WeatherSvc
  Itinerary --> Crowd
  Itinerary --> Routes
  Routes --> Official
  Routes --> Geo
  Crowd --> CrowdData
  Packing --> WeatherSvc
  Packing --> Itinerary
  Municipal --> Heat
  Municipal --> Official
  Municipal --> ML
  Municipal --> DB
  Notify --> Official
  Explain --> LLM
  WeatherSvc --> DB
  Heat --> DB
  Itinerary --> DB
  Routes --> DB
  Crowd --> DB
  Packing --> DB
```

This is a logical proposal, not a commitment to a microservice for every box. For the first release, use a **modular monolith** for the main product API unless scale/team/deployment evidence justifies service extraction. Keep the existing Python ML process isolated because it already has a separate runtime and model lifecycle.

### 5.2 Shared platform contracts

All domains should use common objects rather than independently inventing incompatible schemas.

#### Location reference

Minimum conceptual fields:

- `locationId` (internal ID where persisted)
- `displayName`
- `latitude`, `longitude`
- `countryCode`, `region`, `district`, `locality` when known
- `timezone`
- `resolutionSource` (explicit query, selected location, saved profile, GPS, provider result)
- `resolvedAt`
- `accuracy/precision` if available

Do not fabricate missing precision or admin boundaries.

#### Weather datum

Minimum conceptual fields:

- `location`
- `variable` and numeric `value`
- `unit`
- `observationTime` or `forecastValidTime`
- `retrievedAt`
- `provider`
- `dataKind` (`observation`, `forecast`, `historical`, `estimate`, `simulation`)
- `isFallback`
- `quality/freshness` metadata

Do not allow a simulated or stale datum to masquerade as a provider observation.

#### Alert / incident

Minimum conceptual fields:

- `sourceType` (`official`, `municipal`, `provider`, `internal_estimate`)
- `sourceName` and source reference
- `severity` as supplied or mapped under a documented mapping
- `issuedAt`, `updatedAt`, `expiresAt` when source provides them
- `geometry/geographicScope`
- `eventType`
- `message`
- `verificationStatus`
- `confidence` only if a defined method exists
- `affectedRoute/POI/trip` references where computed

Keep “official emergency warning,” “municipal advisory,” and “app-generated recommendation” visually and semantically distinct.

#### Crowd signal

Minimum conceptual fields:

- `placeId`
- `signalType` (`observed`, `provider_estimate`, `historical_pattern`, `model_prediction`)
- `crowdLevel` or metric with unit/scale definition
- `validAt` / `windowStart` / `windowEnd`
- `provider`
- `retrievedAt`
- coverage/quality limitations

Do not say “live crowd” unless the data source is genuinely live and documented.

---

## 6. Proposed mapping from current Taap Chetna into the combined product

| Existing Taap Chetna area | Target domain | Integration action |
|---|---|---|
| `weatherService.js` | Weather Intelligence + Location | Extract provider clients, calculation utilities and cache logic behind stable interfaces; correct location fallback and forecast-provenance defects first. |
| `computeHeatIndex`, `computeWetBulb`, `getRiskLevel` | Heat-Health Intelligence | Move to a dedicated heat-health calculation module with versioned formulas, units and deterministic tests. |
| Citizen profile fields | Identity/Profile + Heat-Health Profile | Separate general profile/preferences from optional sensitive heat-health profile; obtain consent and define retention. |
| `calculate-risk` | Heat-Health Assessment | Keep as explicit assessment endpoint; require clearly sourced weather values and return formula/version/input provenance. |
| `evaluateTimeSlots` / `/api/whatif/compare` | Everyday Planner + Activity Scheduler | Reuse the candidate-window approach; add duration, user constraints and activity-specific scoring. |
| `compareLocations` / `/api/travel/check` | Travel Thermal Assessment | Keep as submodule of trip/destination context, not as navigation. |
| `authorityController` / `Ward` / `Alert` | Municipal Operations | Keep separate RBAC/data boundary; distinguish human-issued local alerts from official provider alerts. |
| `heatBurdenService.js` + `ml/` | Municipal Heat-Burden Analytics | Retain only for the municipal/public-health context, subject to model governance and validity review. |
| Shakti context, tools, provider adapter | Unified Assistant | Preserve the grounded-context and allowlisted-tool pattern; add domain modules only when underlying service contracts are ready. |
| Admin officer approval | Municipal Identity Administration | Keep separate from consumer account onboarding. |

---

## 7. Major gaps to build for Weatherise

These should be treated as new product capabilities with their own PRD requirements and acceptance criteria.

### 7.1 Everyday weather experience

- Saved places and current location.
- Current conditions, hourly and daily forecast presentation.
- Weather-aware daily activity suggestions.
- User preference controls (commute, outdoor work, exercise, school run, etc.).
- Weather-related reminders and notification preferences.
- Clothing/what-to-carry suggestions.

### 7.2 Travel planning

- Trip creation and edit lifecycle.
- Destination/place discovery.
- Multi-day itinerary and daily timeline.
- Time and travel-distance estimates.
- Activity scheduling and rescheduling.
- Saved places and favourites.
- Budget/preferences only as approved PRD scope.
- Group travel only when an explicit MVP decision is made.

### 7.3 Adaptive trip intelligence

- Re-check relevant weather and alert sources during a trip.
- Match alerts/incidents to destination and route geometry.
- Identify affected itinerary items.
- Offer alternatives only when availability/accessibility is sufficiently sourced.
- Reorder activities based on weather, crowd, travel time and user constraints.
- Require user approval for material itinerary changes.
- Keep an audit/explanation of why a recommendation changed.

### 7.4 Smart packing

- Destination/date/duration input.
- Weather forecast at destination and across multi-stop trips.
- Activity-specific checklist generation.
- User-owned reusable packing templates.
- Completion tracking and forecast-change reminders.
- Clear separation of essential safety items from optional convenience items.

### 7.5 Crowd intelligence

- Provider/source discovery and licensing review.
- Observed versus predictive signal separation.
- Historical patterns where real-time coverage is absent.
- User-facing confidence/freshness explanation.
- Privacy-safe aggregation; no tracking or exposing individuals.

### 7.6 Official warnings and route conditions

- Official source ingestion and source validation.
- Geographic alert matching.
- Incident and road closure lifecycle.
- Route impact evaluation.
- Source timestamp and expiration handling.
- Fallback when no authoritative road-access information exists.

**Safety rule:** A route engine's fastest route is not proof that a route is open or safe. Rainfall forecasts are not proof of a landslide or flood closure. Never label an alternative “safe” without appropriate verified evidence.

---

## 8. Data-source and integration policy

### 8.1 Existing Taap Chetna providers

- Open-Meteo for weather/forecast data.
- OpenStreetMap Nominatim for geocoding/reverse geocoding.
- NCRB historical data and NASA POWER reanalysis in the ML training lineage.
- Ollama or Groq as Shakti inference providers.

These are the existing integration facts observed in README/code. They do not imply the existence of official warning ingestion, road closure data, navigation, crowd density or bookings.

### 8.2 New provider categories requiring research/approval

| Provider category | Needed for | Approval checks |
|---|---|---|
| Official weather warnings | Severe weather notifications and alert context | Authority, API/feed format, update frequency, geographic precision, terms |
| Disaster management alerts | Flood/landslide/cyclone/other event warnings | Official source, alert identifiers, CAP/RSS/API schema, updates/expiry |
| Roads/closures/traffic | Route choices and disruption impact | Coverage, road status freshness, routing/traffic licence, attribution |
| Places/POI | Sightseeing/destination discovery | Data quality, opening hours, duplication, usage rights |
| Crowd/busyness | Avoiding peak crowd windows | Real-time vs historical status, coverage, privacy, provider licensing |
| Notifications | Timely alerts and reminders | Platform support, delivery status, user consent and alert escalation |
| Accommodation/transport (optional) | Booking/discovery | Commercial partnership, transaction model, cancellation terms, security |

For each candidate service, document API capability, geography, costs, rate limits, freshness, licensing, fallbacks and operational owner. Do not select a vendor solely because a library is installed.

---

## 9. Security, privacy, safety and governance requirements

### 9.1 Preserve the existing role boundary

- Citizen: personal weather, activity and travel functions; optional heat-health features.
- Municipal Officer: only assigned municipal/ward data and authorised municipal alert actions.
- System Admin: authority accreditation and privileged account management.

If municipal functions are not in the consumer product MVP, keep them out of the consumer navigation and deploy behind a distinct feature/role boundary. Do not remove existing officer features without product-owner approval.

### 9.2 Sensitive heat-health profile

Taap Chetna's personal profile can contain age, health condition, exposure and hydration information. The combined platform should:

- Request only the data needed for an explicitly enabled heat-health feature.
- Explain why each sensitive field is requested.
- Support optional participation where possible.
- Define retention, deletion, export and consent revocation.
- Avoid sending unnecessary health data to third-party LLMs.
- Use server-side deterministic computation for risk scoring.
- Never use health profile fields for advertising or unrelated travel recommendations.

### 9.3 Security findings requiring remediation review

The inspected source shows a fallback JWT secret in Shakti's optional authentication path (`process.env.JWT_SECRET || ...`), while the primary auth middleware calls `jwt.verify` with `process.env.JWT_SECRET`. Remove insecure code defaults and fail safely when server secret configuration is missing.

The README and seed script disclose sample demo accounts. Ensure they are development-only, rotate/disable them outside local evaluation and do not reuse the sample password values in any real environment. Review whether automatic seeding is disabled in every deployed environment.

Review admin updates, officer scope enforcement, alert authorisation, password lifecycle, request validation, CORS configuration, rate-limiting strategy and audit logging before production.

### 9.4 AI safety rules

The unified assistant must:

- Use backend tools/services as the source of truth for weather, itinerary state, crowd signals and alerts.
- Never generate temperatures, alert IDs, crowd levels, route conditions, operating hours or safety claims from model memory.
- Never say a route is safe because a model recommends it.
- Explain when data is unavailable, simulated, historical, stale or estimated.
- Not diagnose medical conditions or claim that heat-risk formulas guarantee safety.
- Trigger emergency guidance from validated deterministic policies, not free-form LLM inference alone.
- Keep Shakti's heat-health boundaries when responding to health-related user questions.

---

## 10. Recommended migration and implementation sequence

This sequence is a proposal. It should be mapped to the approved project plan and actual repository state before execution.

### Phase 0 — Baseline audit and integrity fixes

**Goal:** Know exactly what exists and prevent existing data-integrity/safety issues from carrying into the unified app.

Tasks:

1. Clone and inspect the current repository; pin the commit SHA in `docs/taap-chetna/`.
2. Build and run frontend, backend and ML service locally.
3. Run existing lint/build/tests; add missing tests for critical calculations and APIs.
4. Reconcile README structure, API parameter names, package versions and Shakti provider model/failover claims with source.
5. Fix unknown-geocode-to-Kolkata fallback.
6. Fix simulated/out-of-range forecast metadata; do not return invented values as live forecast.
7. Label ward UHI outputs as heuristic estimates or replace with validated data.
8. Remove insecure JWT fallbacks and harden seed/demo account behaviour.
9. Review personal heat-risk formulas and advice with an appropriately qualified expert.
10. Review ML model year handling and output wording.

**Exit criteria:** A reviewed baseline report, passing test/build evidence, approved list of retained functionality, and a documented set of defects not yet resolved.

### Phase 1 — Shared foundations

**Goal:** Introduce a common context/data layer without breaking Taap Chetna functionality.

Tasks:

- Define shared Location, WeatherDatum, AlertSource and Provenance contracts.
- Create a provider adapter around Open-Meteo and Nominatim.
- Keep existing routes working through adapters or versioned API wrappers.
- Add explicit source/quality/fallback fields end-to-end.
- Establish user preferences and saved location model only after privacy review.
- Preserve roles and existing municipal route guards.

**Exit criteria:** Existing Taap Chetna screens still function and use the new shared contracts; integration tests confirm no silent location substitutions or false-live values.

### Phase 2 — Everyday weather and activity experience

**Goal:** Make the platform useful even when the user is not travelling.

Tasks:

- Build a personalised everyday dashboard.
- Reuse weather intelligence and, where approved, heat-health context.
- Adapt What-If time-window comparison into an activity planner.
- Add basic weather-aware daily suggestions using deterministic rules first.
- Add notification preferences and a carefully scoped reminder system.

**Exit criteria:** Users can view sourced weather, plan a daily activity and understand the freshness/limitations of every recommendation.

### Phase 3 — Travel planning foundation

**Goal:** Build the travel capabilities Taap Chetna does not currently provide.

Tasks:

- Add trip and itinerary data models.
- Add place discovery and mapping provider adapter.
- Build daily itinerary create/edit/reorder flows.
- Use weather forecasts to suggest activity times.
- Attach Taap Chetna's thermal transition analysis to relevant trip legs/destination changes.
- Add packing checklist generation from destination, date and itinerary.

**Exit criteria:** An end-to-end itinerary can be created and revised, and all displayed weather values have valid provenance and forecast horizon.

### Phase 4 — Crowd and disruption intelligence

**Goal:** Improve travel decisions with reliable crowd/incident context.

Tasks:

- Select crowd and official alert providers after coverage/licensing review.
- Store source, timestamp, geography and confidence/quality.
- Match alerts to the user's trip/itinerary geometry.
- Implement affected-stop detection and alternatives.
- Require user approval before material itinerary re-planning.
- Add a safe fallback when route accessibility cannot be verified.

**Exit criteria:** Simulated tests cover alerts and closures; live sources are only labelled “live/official” when that classification is supported by the provider.

### Phase 5 — Expand Shakti into the unified assistant

**Goal:** Reuse Taap Chetna's context-enrichment pattern across the broader app.

Tasks:

- Define assistant domains and an allowlisted tool per capability.
- Reuse location resolution with explicit user preference precedence.
- Add tools for trip search, itinerary read/update, packing list, weather and verified alert lookup.
- Keep health-risk computation deterministic and isolated.
- Require user confirmation for itinerary modifications.
- Add automated grounding tests to catch fabricated data.

**Exit criteria:** Assistant responses can be traced to tool results or clearly labelled general advice; no action occurs without required confirmation.

### Phase 6 — Municipal module decision

**Goal:** Decide if the municipal command centre remains part of the unified product and how it is operated.

Tasks:

- Confirm target buyer/user and deployment expectations.
- Review ward data, officer roles, alert audit trail, cooling centre and resource data.
- Decide whether to retain as a separate module, product tier or separate deployment.
- Define official alert source integration and human authorisation policies.

**Exit criteria:** Product owner approves the commercial/product scope and security model. Do not silently fold B2G workflows into the consumer MVP.

---

## 11. Data model migration proposal

This is a conceptual mapping only. Do not write migrations until the local repository schema and current user data are inspected.

| Existing record | Proposed target concept | Migration considerations |
|---|---|---|
| `User` | `UserAccount` / `Identity` | Keep credentials/roles protected; preserve stable IDs if practical; do not merge municipal and citizen privileges. |
| `CitizenProfile` | `UserPreferences` + optional `HeatHealthProfile` | Split general home location/preferences from sensitive health/exposure details; consent and retention required. |
| `Ward` | `MunicipalArea` / `Ward` | Preserve official identifiers and jurisdiction; mark seed/fallback data clearly. |
| `Alert` | `PlatformAlert` with source type | Add source/provenance, geometry, issued/expiry timestamps, verification state and alert type; preserve issuer and audit history. |
| `AuthorityRequest` | `AuthorityCredentialRequest` | Keep in municipal identity domain; retain status/reviewer history. |
| Weather cache | `WeatherObservation` / `ForecastSnapshot` (if persistence is needed) | Persist only with clear cache policy and provider attribution; do not persist simulated data as observations. |
| ML artifacts/metadata | `ModelRegistry` / model version metadata | Track model version, training window, data lineage, inference year and limitations. |
| Shakti conversations | `AssistantConversation` (if persistence is approved) | Review consent, PII/health data retention, redaction, deletion and LLM-provider routing. |

Potential new entities for Weatherise: `Trip`, `TripStop`, `ItineraryItem`, `RouteLeg`, `Place`, `PackingList`, `PackingItem`, `CrowdSignal`, `DisruptionIncident`, `UserActivityPreference`, and `NotificationPreference`. These are proposals, not existing Taap Chetna schemas.

---

## 12. API evolution proposal

Do not break existing Taap Chetna endpoints as part of unrelated feature development.

A safe option is to preserve existing endpoints behind a compatibility layer and introduce versioned domain APIs, for example:

- `/api/v1/weather/*`
- `/api/v1/heat-health/*`
- `/api/v1/activities/*`
- `/api/v1/trips/*`
- `/api/v1/itineraries/*`
- `/api/v1/routes/*`
- `/api/v1/alerts/*`
- `/api/v1/crowd/*`
- `/api/v1/packing/*`
- `/api/v1/assistant/*`
- `/api/v1/municipal/*`

This route naming is **[PROPOSED]**, not approved. The coding agent must not implement it until API versioning and backward compatibility are agreed.

### Existing routes to preserve/test during migration

- `/api/citizen/profile`
- `/api/citizen/calculate-risk`
- `/api/weather/search`
- `/api/weather/reverse`
- `/api/weather/current`
- `/api/weather/forecast`
- `/api/travel/check`
- `/api/whatif/compare`
- `/api/shakti/status`
- `/api/shakti/chat`
- `/api/authority/*`
- `/api/admin/*`

---

## 13. Test strategy for safe integration

### 13.1 Existing Taap Chetna regression coverage

At minimum, add/verify tests for:

- Heat-index formula known input/output cases and valid bounds.
- Wet-bulb approximation and documented operating assumptions.
- Risk-score boundaries and missing/invalid profile data.
- No silent default temperature/humidity when live weather is required.
- Location resolution precedence and no arbitrary city fallback.
- Nominatim empty/error result behaviour.
- Open-Meteo timeout/error and simulated fallback metadata.
- Out-of-range date behaviour.
- What-If slot ordering and tie cases.
- Thermal transition comparison with both locations resolved correctly.
- Citizen/Officer/Admin RBAC boundary.
- Alert create/update permission and audit trail.
- ML model service online and offline fallback labelling.
- Shakti tool allowlist, tool input validation, grounding and provider failure behaviour.

### 13.2 New Weatherise tests

- Trip creation/edit/reorder and timezone handling.
- Forecast horizon and stale data handling.
- Crowd observation vs historical estimate/prediction presentation.
- Alert geometry matching and expired alert removal.
- Road closure cannot be inferred from weather alone.
- Reroute proposal must have an accessible route result and source status.
- Alternative itinerary must not be committed without user approval.
- Packing checklist changes when forecast/itinerary changes.
- Offline/low-connectivity behaviour with last-known data clearly labelled.
- LLM cannot invent an itinerary stop, opening hours, crowd level, road status or alert.

### 13.3 Completion evidence

A task is not complete because the agent says it is complete. For each feature, require:

1. Requirement IDs covered.
2. Files changed.
3. Tests run and result.
4. Manual verification steps/screenshots where relevant.
5. Known limitations and unresolved issues.
6. Data provider and freshness assumptions.

---

## 14. Open decisions requiring explicit approval

The development agent must not decide these silently.

| Decision | Options / question | Why it matters |
|---|---|---|
| Repository strategy | Continue in Taap Chetna repo, create a new unified repo, or monorepo? | Determines migrations, release process and ownership. |
| Product name | Keep Taap Chetna, Weatherise, or create a new umbrella brand? | Product identity, navigation and existing municipal identity. |
| Shakti brand | Heat-health-only assistant or unified everyday/travel assistant? | Prompt, persona, tool scope and safety boundaries. |
| Municipal portal | MVP, later phase, separate module, or separate product? | Permissions, data governance and target customer. |
| Heat-health data | Which fields are optional and retained? | Sensitive-data minimisation and user consent. |
| Clinical validation | Who approves risk formulas, hydration targets and emergency advice? | Safety-critical health guidance. |
| Weather provider | Keep Open-Meteo or add/switch provider(s)? | Accuracy, costs, licensing and country coverage. |
| Official warning providers | Which official sources and regions are in scope? | Must not invent official alert integrations. |
| Road status | Which source verifies closures and route accessibility? | Required before claiming safe dynamic rerouting. |
| Crowd intelligence | Which data provider and coverage are acceptable? | Real-time vs historical signals and privacy. |
| ML model | Keep, retrain, retire or confine to municipal use? | Historical data limitations and governance. |
| Data migration | Migrate existing accounts/health profiles/alerts or start fresh? | User consent, data quality and backwards compatibility. |

---

## 15. Coding-agent instructions specific to this integration

Paste or keep these rules in the project-level agent instructions.

### Do not hallucinate existing capabilities

- Taap Chetna already has a travel **thermal transition analyser**; it is not a route planner.
- Taap Chetna has weather/geocoding integrations; it does not thereby have official hazard/road closure integrations.
- Taap Chetna's ward dashboard currently uses heuristic ward adjustments in inspected code; do not describe those as sensor measurements.
- Taap Chetna's ML model is a historical macro heat-health burden model; do not use it for crowd forecasts, individual medical predictions, trip risk or real-time casualty forecasts.
- Shakti is currently heat-health-oriented; general travel abilities are not implemented merely because a conversational endpoint exists.
- The existing README's “zero-hallucination” language is an objective, not a guarantee; retain deterministic checks and explicit uncertainty handling.
- Do not infer navigation or crowd features from Leaflet/React-Leaflet dependencies.

### Before every integration change

1. Read this file and `TAAP_CHETNA_CONTEXT.md`.
2. Read `PRD.md`, `plan.md`, and `system_design.md`.
3. Inspect the relevant local source files and tests.
4. State which capability is existing, which is new, and which is a proposed change.
5. Identify data sources and their provenance.
6. Identify privacy/safety implications.
7. Write or update tests before claiming the behaviour works.
8. Avoid unrelated refactors.

### If sources disagree

Use this order for implementation facts:

1. Current executable source and tests in the local checkout.
2. Versioned API schemas/contracts, if present and maintained.
3. Current repository documentation.
4. This assessment snapshot.
5. General assumptions or model knowledge.

For product scope, use the approved PRD and explicit product-owner decisions. If code and PRD conflict, do not choose one silently; report the conflict and ask for approval.

---

## 16. Immediate next actions

1. Have the coding agent clone the repository and pin the current commit SHA.
2. Ask it to perform a read-only local implementation audit against `TAAP_CHETNA_CONTEXT.md`.
3. Review high-priority verification items TC-V01 through TC-V16.
4. Approve which Taap Chetna modules must remain in the unified MVP.
5. Confirm whether the municipal module remains in scope.
6. Resolve provider, security, clinical and model-governance questions.
7. Update `system_design.md` only after these decisions are approved.
8. Begin implementation one module at a time with requirement IDs and regression tests.

---

**End of Taap Chetna + Weatherise Integration Assessment.**
