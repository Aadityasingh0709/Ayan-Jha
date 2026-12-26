# System Design — Unified Weather Intelligence & Travel Companion

> **Document:** `system_design.md`  
> **Version:** 1.0  
> **Status:** Draft reference architecture — review and approve before production implementation  
> **Product:** Unified Taap Chetna + Weatherise platform  
> **Companion documents:** `PRD.md` (approved PRD filename may differ), `plan.md`  
> **Primary audience:** Product owner, software architects, backend/mobile engineers, data engineers, AI engineers, QA, security and operations

---

## 0. How to use this document

This document translates the product requirements into a proposed logical system design. It is intended to guide implementation without allowing a coding LLM to invent missing product decisions, provider capabilities or repository details.

### 0.1 Authority and boundaries

- The **PRD** defines product intent, user-facing scope, requirement priorities and acceptance criteria.
- `plan.md` defines implementation sequence, coding-agent guardrails, scope gates and evidence requirements.
- This file defines the **proposed logical architecture**, component responsibilities, data boundaries, key flows and quality constraints.
- The **actual repository** is the source of truth for the currently implemented stack and code conventions.
- Approved architecture decision records (ADRs) are the source of truth for choices that have been formally selected.

This document does not approve a technology stack, vendor contract, API endpoint, pricing plan, launch region, legal interpretation or production deployment topology. Those decisions remain open until recorded in an ADR by the product/engineering owner.

### 0.2 Rules for coding agents

1. Read this file, `plan.md`, the relevant PRD sections and the repository instructions before changing code.
2. Inspect the existing codebase before creating modules, tables, routes, packages or infrastructure.
3. Do not assume that the example domain names, entities, operations or diagrams below already exist in the repository.
4. Treat provider names as candidates unless an ADR and integration contract explicitly approve them.
5. Do not invent provider URLs, request fields, response fields, credentials, environment variables, data coverage or service-level guarantees.
6. Do not claim a system component is implemented just because it appears in this design.
7. If implementation requires a decision not documented here, create a short decision proposal or ask the product owner. Do not silently choose a consequential option.
8. Keep safety-critical decisions deterministic, testable and auditable. An LLM must never be the authority for official alerts, route safety, road closure status or live crowd facts.
9. Label mock, synthetic and demo data so it cannot be confused with production data.
10. Update this document and the relevant ADR when an approved design decision changes.

### 0.3 Status labels used in this document

- **Required principle:** Must hold regardless of implementation technology.
- **Proposed design:** Recommended logical design, subject to repository and stakeholder validation.
- **Candidate:** A possible provider or technology; not approved for production.
- **Open decision:** Requires explicit owner approval.
- **Out of scope:** Must not be implemented unless added through an approved change.

---

## 1. Product and system overview

### 1.1 Product definition

The platform is a context-aware everyday and travel companion. It connects weather intelligence, daily activity planning, trip planning, alerts, itinerary context, packing assistance and (when reliable data exists) crowd/busyness information.

It is not two disconnected applications. Everyday and travel experiences use shared identity/consent, location context, weather and alert data, recommendation explanations, and freshness/provenance metadata.

### 1.2 Core user outcomes

The system should help a user:

- Understand current conditions and forecasts around a selected location.
- Understand whether environmental conditions may affect a daily activity or planned trip.
- Plan a day or itinerary with weather context.
- Receive relevant official alerts and see their source, validity and geographic scope.
- Associate a disruption with affected trip stops or route segments.
- Build and edit an explainable packing checklist.
- View crowd/busyness signals only when a suitable source and display rights exist.
- Receive proposed changes to a trip, while retaining control over whether those changes are applied.

### 1.3 Architectural quality attributes

Prioritise the following qualities:

1. **Safety and data integrity:** No false-safe routes, invented alerts or fabricated real-time values.
2. **Provenance and explainability:** Every sourced or inferred value can be traced to its source, timestamp and data class.
3. **Resilience:** Provider failure, stale data, network loss and delayed feeds produce explicit degraded states.
4. **Privacy:** Collect and retain only the location and personal data needed for an approved purpose.
5. **Modularity:** Keep domain boundaries clear while avoiding premature microservices.
6. **Testability:** Domain rules and safety constraints can be tested without live third-party services.
7. **Changeability:** External providers can be replaced without rewriting product domain logic.
8. **User control:** Important changes to a saved itinerary require explicit user approval.

---

## 2. Scope and release architecture

### 2.1 MVP boundary (P0)

The MVP should demonstrate value in both everyday use and travel use. It should include the following connected capabilities, subject to approved provider access:

- Location selection, search and saved locations.
- Weather observation/current-condition and forecast views, correctly distinguished.
- Approved official weather/disaster alert ingestion for an agreed pilot geography.
- Alert lifecycle, validation, freshness tracking and location/trip relevance matching.
- Rule-based daily activity suggestions using available weather and user context.
- Basic trip creation and persistence.
- Add, remove, reorder and edit itinerary stops.
- Weather context for itinerary dates/stops.
- Travel-time estimates from one approved routing provider.
- Editable packing checklists generated from structured trip inputs.
- Alert-to-trip impact association (not an assertion that a route is safe or closed).
- In-app alert centre and approved notification preferences.
- Provider health, ingestion failures and freshness monitoring.

### 2.2 Later-phase capabilities

The following must not be treated as completed MVP requirements:

- P1: Propose alternative itinerary plans after a disruption.
- P1: Apply verified route closure constraints using approved region-specific data.
- P1: Source-labelled crowd/busyness information and crowd-aware visit windows.
- P1: Offline saved itinerary/checklist access.
- P1: Recommendation feedback.
- P2: Shared trips and anonymised broad crowd observations.

Crowd data and road-closure data are external dependencies. A UI mock or routing API response does not satisfy these requirements.

### 2.3 Explicit non-goals unless separately approved

- Emergency dispatch, rescue coordination or replacement of government emergency services.
- A guarantee that any route is safe or a road is open.
- Person-level crowd tracking or exposure of identifiable movement trails.
- Universal real-time crowd counts for all places.
- Booking marketplace for flights, hotels, rail, bus or activities.
- Payments, subscriptions, advertising or monetisation flows.
- Medical advice.
- Unsupervised AI actions that change a user's saved itinerary.

---

## 3. Architecture style

### 3.1 Recommended baseline

**Proposed design:** Start with a **modular monolith** for the application backend and separately deployable ingestion/background workers. Keep domain modules and interfaces explicit so a workload can be extracted into a service later if scale, reliability or team ownership justifies it.

Do not begin with a large microservice estate without evidence. Microservices add service discovery, deployment, distributed tracing, versioned contracts, network failure modes and operational overhead. The first release needs clear boundaries more than it needs many separately deployed services.

### 3.2 Logical deployment shape

The logical system consists of:

- Client application(s): mobile-first; exact platform choice remains an open decision.
- Backend API application: authenticated and public-read operations as approved.
- Background workers: provider ingestion, normalisation, geospatial matching, notification orchestration and scheduled refreshes.
- Relational/geospatial data store.
- Cache and durable queue/job mechanism.
- External provider adapters.
- Push notification channels and in-app notification store.
- Observability and audit systems.

### 3.3 System context diagram

```mermaid
flowchart LR
    U[Everyday user / traveller] --> APP[Mobile client]
    OPS[Approved internal operator] --> ADMIN[Restricted operations interface]
    APP --> API[Backend API]
    ADMIN --> API

    subgraph PLATFORM[Unified platform]
      API --> DOM[Domain modules]
      DOM --> DB[(Relational + geospatial store)]
      DOM --> CACHE[(Cache)]
      DOM --> JOBS[(Durable jobs / queue)]
      JOBS --> WORKERS[Background workers]
      WORKERS --> DB
      WORKERS --> GEO[Geospatial matching]
      GEO --> DB
      WORKERS --> NOTIF[Notification orchestration]
      NOTIF --> DB
    end

    subgraph PROVIDERS[External systems — candidates until approved]
      WX[Weather provider]
      ALERT[Official alert source]
      MAP[Maps / routing / places]
      CROWD[Crowd / busyness source, if licensed]
      PUSH[Push delivery platform]
    end

    WORKERS <--> WX
    WORKERS <--> ALERT
    DOM <--> MAP
    WORKERS <--> MAP
    DOM <--> CROWD
    NOTIF --> PUSH
    API --> APP
    PUSH --> APP
```

**Diagram note:** This represents logical responsibility, not a final cloud topology, technology selection or approved provider contract.

### 3.4 Modular monolith boundaries

Within the backend, keep these domain boundaries separately identifiable in code, even if they share one deployment and database initially:

1. Identity, profile and consent.
2. Location and saved places.
3. Weather observations and forecasts.
4. Alert ingestion and lifecycle.
5. Geospatial relevance matching.
6. Trips and itinerary.
7. Place discovery.
8. Route estimates and route constraints.
9. Recommendations and explanations.
10. Packing lists.
11. Notification preferences and delivery.
12. Provider configuration, health and audit.
13. Analytics event capture (privacy-reviewed).

A domain module owns its business rules and data access. Other modules should interact through explicit application services or internal contracts, not by reaching into another module's persistence implementation.

---

## 4. Component responsibilities

### 4.1 Client application

**Responsibilities**

- Present the home/dashboard, weather details, explore, trip overview, itinerary editor, alert centre and packing checklist.
- Manage user interactions and local view state.
- Request location and notification permissions only when needed.
- Provide manual location search when device location is unavailable or denied.
- Display source, update time, stale state, data class and uncertainty where relevant.
- Present route/itinerary changes as proposals and obtain user confirmation.
- Cache only the data explicitly approved for local/offline use.

**Must not**

- Call secret-bearing provider APIs directly from the client.
- Derive official alert status from an LLM response.
- Mark a route as safe because a map route was returned.
- Convert missing data into a reassuring success state.
- Expose another user's trip or location without authorised sharing.

### 4.2 Backend API application

**Responsibilities**

- Authenticate users where authentication is required by the approved product flow.
- Enforce authorisation and consent.
- Validate requests and apply domain rules.
- Expose client-facing operations for locations, weather reads, alerts, trips, itinerary items, packing lists, recommendations and notification preferences.
- Coordinate calls to domain services and provider adapters.
- Return consistent error, freshness and provenance metadata.
- Avoid long-running provider polling in synchronous request handlers; use background jobs where suitable.

### 4.3 Provider adapter layer

**Responsibilities**

- Encapsulate provider authentication, request construction and transport.
- Validate raw payloads against documented provider schemas.
- Normalise units, timestamps, identifiers, categories and geometries.
- Preserve provider attribution and external identifiers.
- Translate provider errors into internal typed failures.
- Enforce timeouts, bounded retries, rate limits and circuit-breaker behaviour where appropriate.
- Respect provider terms for caching, display, attribution and redistribution.

**Boundary rule:** Domain logic consumes internal normalised types; provider-specific fields do not leak throughout the application.

### 4.4 Ingestion workers

**Responsibilities**

- Poll or receive approved provider feeds according to their documented mechanisms and terms.
- Validate the payload and source identity.
- Normalise and persist records.
- Deduplicate repeated records and process updates/cancellations.
- Track fetched time, source issue time, validity and feed health.
- Enqueue downstream geospatial matching and notification tasks.
- Retry transient failures using bounded backoff and dead-letter handling.

Workers must be idempotent. Reprocessing the same provider record must not create duplicate alerts or duplicate user notifications.

### 4.5 Geospatial matching engine

**Responsibilities**

- Match alert polygons or source-defined administrative regions against saved locations, trip stops and (if available) route geometries.
- Respect the geographic precision and limitations of the source.
- Store the match result, matching method, affected entity and evaluation timestamp.
- Re-evaluate affected entities when an alert changes or expires.

If a source provides only a district-level area, the system must not imply street-level precision. If an alert has no usable geometry, use only the source-defined administrative area and label the coarser scope.

### 4.6 Weather and forecast service

**Responsibilities**

- Serve normalised current observations and forecasts.
- Distinguish observed values from forecast values.
- Manage location/time-window lookup and cache freshness.
- Preserve source and valid-time metadata.
- Provide weather context to daily suggestions and trip planning.

### 4.7 Alert lifecycle and policy service

**Responsibilities**

- Maintain the lifecycle of an alert: received, validated, active, updated, cancelled, expired or rejected/quarantined.
- Preserve original source content and severity/category.
- Apply approved policy for relevance and notification priority.
- Deduplicate or group repeated alerts without losing their source records.
- Surface feed health and stale-feed status.

The service must not reinterpret an issuing authority's severity into a different official severity. Any internal prioritisation must be stored separately from the source's classification.

### 4.8 Trip and itinerary service

**Responsibilities**

- Create, read, update and delete trips according to ownership and sharing permissions.
- Persist destinations, date range, timezone context, preferences and itinerary stops.
- Preserve stop ordering and user-fixed constraints.
- Surface schedule conflicts rather than silently deleting or moving fixed events.
- Link trip stops and route segments to weather and relevant alert records.

### 4.9 Place and route service

**Responsibilities**

- Search and resolve places through approved providers.
- Preserve provider place IDs, coordinates, display attribution and provider metadata needed by the product.
- Request route/travel-time estimates from an approved provider.
- Store route source and calculation time.
- Apply verified closure constraints only where approved and supported by evidence.

A route estimate is a navigation estimate, not a safety certification.

### 4.10 Recommendation and packing engine

**Responsibilities**

- Generate daily activity suggestions from available weather, user preference and local time context.
- Generate packing checklist items from destination, travel dates, forecast and selected activities.
- Generate itinerary suggestions using constraints and available provider data.
- Store a reason/evidence record for each material recommendation.
- Support feedback and user edits without silently overriding user choices.

Start with deterministic rules and constraint checks. Do not add machine learning until a validated dataset, model objective, evaluation plan and approval exist.

### 4.11 Notification orchestration

**Responsibilities**

- Apply user preferences, severity rules and relevance matches.
- Deduplicate notifications and enforce quiet-hour rules where applicable.
- Keep emergency/official alert handling distinct from ordinary engagement notifications.
- Deliver through approved push channels and persist in-app notifications.
- Record provider response/delivery status where the platform exposes it.
- Keep the alert available in the app if push delivery fails.

### 4.12 Operations and provider health

**Responsibilities**

- Monitor provider reachability, latency, rate limits and authentication failures.
- Track last successful fetch, ingestion lag, record counts, schema failures and retry backlog.
- Expose restricted operational diagnostics without exposing secrets or unnecessary personal data.
- Support incident investigation and audit.

---

## 5. Core data and trust model

### 5.1 Data provenance is mandatory

All provider-sourced or derived values must carry provenance sufficient to explain what the value means and how current it is.

Where applicable, an internal record should preserve:

| Metadata | Meaning |
|---|---|
| `source_provider` | Provider/system that supplied the record |
| `source_record_id` | Stable identifier supplied by the provider, if available |
| `source_reference` | Source URL or documented source reference, where permitted |
| `data_class` | Observation, forecast, official alert, historical, estimate, user report or derived value |
| `issued_at` | Time the source issued the record, if supplied |
| `observed_at` | Time an observation was made, if supplied |
| `valid_from` / `valid_to` | Period for which the value or alert is valid, if supplied |
| `fetched_at` | Time the platform retrieved the record |
| `last_checked_at` | Time the source/feed was last successfully checked |
| `expires_at` | Platform cache/record expiry, where configured |
| `schema_version` | Internal normalised schema version |
| `quality_status` | Validated, stale, partial, conflicting, unavailable or another documented state |

Do not invent `confidence` or probability values if neither the provider nor a validated model supplies them. A derived quality label must be defined by a documented rule.

### 5.2 Canonical data classes

Use explicit labels that survive API, storage and UI layers:

- `OBSERVATION` — measured/current observation from a source.
- `FORECAST` — model/provider forecast for a valid time/window.
- `OFFICIAL_ALERT` — alert issued by an identified authority.
- `HISTORICAL_PATTERN` — historical statistic or pattern.
- `ESTIMATE` — platform-generated estimate with a documented method.
- `USER_REPORT` — user-submitted information, not official verification.
- `DERIVED` — a platform calculation based on identified input records.

The display label may be more user-friendly, but the underlying classification must remain available for auditing and rendering decisions.

### 5.3 Logical entity model

The entities below are a logical model, not a committed physical database schema. Map them to the existing repository/database and obtain approval before migrations.

| Entity | Purpose | Key relationships / requirements |
|---|---|---|
| `User` | Account identity, where accounts are required | Owns preferences, trips and notification settings |
| `UserPreference` | Daily planning and recommendation preferences | Consent-aware; avoid collecting unnecessary sensitive attributes |
| `ConsentRecord` | Evidence of permission and its scope | Purpose, status, policy/version and timestamps; no silent consent broadening |
| `SavedLocation` | User-selected or saved point/region | User-owned; label and spatial coordinates/region with precision metadata |
| `WeatherRecord` | Normalised observation or forecast | Data class, source, coordinates/region, valid time and freshness |
| `AlertRecord` | Official or approved alert record | Source ID, source authority, source content, severity, geometry/area and lifecycle |
| `AlertMatch` | Relevance result for a location/trip/route | Alert reference, target reference, method, evaluated time and match status |
| `Trip` | A user's trip | Owner, date range, destinations, status and timezone strategy |
| `ItineraryItem` | Stop/activity in a trip | Trip, place reference, order, planned time, fixed/flexible flag and user edits |
| `PlaceReference` | Normalised reference to a place | Provider ID, name, geometry and attribution/display requirements |
| `RouteEstimate` | Provider-generated travel estimate | Origin/destination, mode if supported, route summary, provider and calculated time |
| `RouteConstraint` | Verified restriction/closure evidence | Source, affected geometry, validity, confidence/quality status and authority |
| `Recommendation` | User-facing suggested action | Type, inputs/evidence references, explanation, status and user decision |
| `PackingList` | Packing checklist for a trip | Trip, generation inputs, version and user-edited state |
| `PackingItem` | Individual checklist entry | List, item category, reason/source and checked state |
| `Notification` | In-app/push delivery record | Target user, relevant alert/event, channel, priority and delivery state |
| `ProviderHealth` | Integration health snapshot | Provider, last success, latency, failure category and freshness |
| `AuditEvent` | Security or consequential action record | Actor, action, resource, timestamp and minimal safe metadata |

### 5.4 Data integrity and ownership rules

- Every user-owned resource must have an explicit ownership/authorisation check.
- Every provider record must preserve the external identity and internal identity separately.
- Itinerary edits must not be overwritten by refreshed weather, alert or recommendation data.
- System-generated proposals must be distinct from user-confirmed itinerary items.
- Alert updates/cancellations must update lifecycle state while retaining auditability.
- Provider deletion or expiry policies must be respected; retention periods require an approved policy.
- Use database constraints and transactions for referential integrity and concurrent edits.

---

## 6. Data storage, caching and processing

### 6.1 Primary persistence

**Proposed design:** Use a relational database with geospatial capability for core domain records, trip/itinerary relationships, alert geometry and spatial matching.

PostgreSQL with PostGIS is a candidate direction from the PRD, not a locked decision. Confirm availability in the current repository and operational environment before adopting it.

### 6.2 Cache

A cache may hold:

- Recently requested weather snapshots/forecasts.
- Place lookup results where provider terms permit caching.
- Read-heavy dashboard aggregates.
- Short-lived route estimates where permitted.
- Provider metadata and rate-limit coordination.

Cache rules:

- Cache TTL must be specific to the data class and provider contract.
- A stale cache entry must remain marked stale; it must not be presented as live.
- Do not cache data if provider terms prohibit it.
- Cache eviction must not delete the only durable copy of an official alert or user-owned trip.
- Client-side cached alert displays must show that they may be outdated and must not claim current status.

### 6.3 Queue and background work

Use a durable queue/job mechanism for work that must survive process restarts, such as:

- Weather/alert feed ingestion.
- Provider retries.
- Alert matching.
- Notification delivery attempts.
- Periodic freshness checks.
- Trip-impact re-evaluation when an alert is updated or cancelled.

The exact queue product is open. Redis is mentioned as an option in `plan.md`, but if selected it must be configured with delivery semantics suitable for the workload; an ephemeral cache alone is not an adequate durable event log.

### 6.4 Object storage

Object storage is optional. Consider it only if there is a confirmed need for provider payload archives, export files, map assets or audit attachments. Do not store full raw payloads or precise location histories indefinitely without data-retention approval and provider-licensing review.

### 6.5 Raw and normalised records

Where licensing and retention rules permit, retain enough raw-source evidence to debug normalisation and source updates. Otherwise retain the minimum permitted source reference, payload hash, timestamps and normalised fields. The retention policy is an open decision.

---

## 7. Provider integration design

### 7.1 Integration principles

1. Use adapters so provider-specific details remain outside core domain modules.
2. Verify provider capabilities from current official documentation and contractual terms before implementation.
3. Record exact API version, documented endpoint, authentication method, schema, rate limits, pricing and permitted storage/display usage in `docs/integrations/`.
4. Keep secrets server-side and rotate them using the approved secret-management mechanism.
5. Validate all provider responses at runtime.
6. Record source and retrieval timestamps.
7. Fail closed for safety-critical verification: missing or unreliable data must not be treated as confirmation that a hazard or closure does not exist.

### 7.2 Candidate integration matrix

These are candidates named in the PRD. None is automatically approved by this table.

| Capability | Candidate(s) | Required due diligence |
|---|---|---|
| India weather, forecasts and weather warnings | IMD API platform | Access approval, current API contract, geographic resolution, freshness, commercial-use rights, attribution, rate limits and operational support |
| Disaster alerts | NDMA Sachet RSS/CAP | Feed format, identifiers, update/cancellation semantics, severity mapping, polygon/administrative geography, latency and terms |
| Weather fallback/global coverage | OpenWeather | Coverage comparison, alert source limitations, units, pricing, quotas, caching and display rights |
| Routing and travel-time estimates | Google Maps Routes API or Mappls | Route/traffic coverage, mode support, billing, quotas, terms, attribution and regional quality |
| Place search and details | Google Places or Mappls | Place coverage, unique IDs, display requirements, data caching and attribution restrictions |
| Crowd/busyness | Provider-supported busyness display or licensed partner dataset | Whether raw API data is actually available, geographic coverage, live vs historical semantics, licensing and display restrictions |
| Road closures/hazards | Approved highway/state/local authority sources or partner feeds | Authoritative scope, evidence quality, geospatial precision, update/cancellation process and escalation owner |
| Push delivery | FCM/APNs or approved managed service | Platform support, token lifecycle, delivery telemetry, payload limits and policy requirements |

### 7.3 Provider contract package

Before a provider adapter is considered production-ready, `docs/integrations/<provider>.md` must contain:

- Provider and product name.
- Official documentation URL and date checked.
- Exact API/product/version.
- Approved use case and owner.
- Authentication approach (never secrets).
- Request/response examples from official documentation or approved sandbox.
- Field mapping to internal types.
- Unit and timezone conversions.
- Geographic coverage and known limitations.
- Rate limits, quotas and retry guidance.
- Pricing and billing owner.
- Attribution, caching, storage and redistribution terms.
- Freshness expectations and failure behaviour.
- Sample fixtures with sensitive values removed.
- Test evidence and approval status.

### 7.4 Normalisation pipeline

```mermaid
flowchart TD
    SRC[Approved provider feed/API] --> FETCH[Fetch / receive]
    FETCH --> RAW[Validate transport and source identity]
    RAW --> SCHEMA[Validate documented payload schema]
    SCHEMA --> MAP[Map fields, units, timestamps and geometry]
    MAP --> QUALITY[Evaluate completeness, freshness and quality]
    QUALITY --> DEDUPE[Idempotency and update/cancel detection]
    DEDUPE --> STORE[Persist normalised record + provenance]
    STORE --> EVENTS[Emit internal domain event / durable job]
    EVENTS --> MATCH[Geospatial relevance matching]
    EVENTS --> CACHE[Invalidate/update read cache]
    MATCH --> POLICY[Alert policy and notification rules]
    POLICY --> DELIVERY[In-app/push orchestration]
```

If schema validation fails, quarantine the record, record a bounded diagnostic and alert operations. Do not partially render malformed safety-critical data as valid.

### 7.5 Provider fallback

Fallback is allowed only when:

- The fallback provider is approved for the use case.
- The response is compatible with the internal schema and the data class is clear.
- The UI can show which provider supplied the value.
- The fallback does not override an official alert or contradict a higher-authority source without an approved precedence policy.
- Provider terms permit the intended use.

Do not silently merge fields from unrelated providers into a synthetic record. If records are displayed together, retain each source's provenance and distinguish their time windows.

---

## 8. Weather data flow

### 8.1 Read path

1. Client requests weather for an authorised selected location and time window.
2. Backend validates location and permission context.
3. Weather module checks an eligible cache entry.
4. If fresh, return normalised weather with data class, source and timestamps.
5. If stale/missing, request approved provider data or enqueue a refresh according to latency/usage rules.
6. If refresh fails, return an explicit unavailable/stale response rather than inventing values.
7. Client displays observation and forecast separately and shows the last update time.

### 8.2 Weather data constraints

- An observation and forecast are different records and must remain distinguishable.
- All time values must preserve timezone context.
- The selected location's coordinates/administrative area and the provider's response scope must be retained.
- Forecast values should be related to their valid time/window, not only retrieval time.
- Stale thresholds must be approved per provider and data class; do not hardcode arbitrary universal thresholds.
- A forecast must not be described as a guarantee.

### 8.3 Daily activity recommendations

Start with a deterministic rule engine. Each rule should define:

- Rule ID and version.
- Required input fields.
- Applicable context (location, time window, saved activity, preferences).
- Condition/threshold and source of the threshold.
- Recommendation output and reason code.
- Suppression conditions (stale data, missing input, conflicting alerts).
- Tests for boundary values.

Do not invent medical, health or safety thresholds. Any potentially safety-relevant threshold must come from an approved authoritative source and receive review.

---

## 9. Alert lifecycle, matching and notification flow

### 9.1 Alert lifecycle

An alert should have an explicit lifecycle. Exact enum names may be adapted to the codebase, but semantic states must be preserved:

- `RECEIVED` — payload received but not yet validated.
- `VALIDATED` — schema/source checks passed.
- `ACTIVE` — currently within source-defined validity and not cancelled.
- `UPDATED` — source has issued a material revision; previous revision remains auditable.
- `CANCELLED` — source has explicitly cancelled it.
- `EXPIRED` — validity has ended according to source semantics/policy.
- `QUARANTINED` — payload is malformed, conflicting or cannot be safely interpreted.

Do not infer that an alert is cancelled merely because it disappears from one feed unless the provider contract documents snapshot semantics that support this conclusion.

### 9.2 Alert matching

Potential targets include:

- User-selected/saved locations.
- Active trip destinations and stops.
- Planned route geometries, if available and meaningful.

Matching method depends on data precision:

- Polygon intersection for source-provided geographic geometry.
- Administrative-area identifiers where supported and reliable.
- Point-in-polygon for a saved coordinate if geometry resolution supports it.
- Buffered route intersection only when the route geometry, alert geometry and buffer policy are approved and tested.

Do not select arbitrary spatial buffers to make more matches. Store the matching method and spatial-resolution limitations. False negatives and false positives must be measured with test fixtures.

### 9.3 Alert-to-trip processing flow

```mermaid
sequenceDiagram
    participant P as Official provider
    participant I as Ingestion worker
    participant V as Validator/normaliser
    participant DB as Domain store
    participant G as Geospatial matcher
    participant N as Notification service
    participant C as Client
    participant A as Adaptive planner

    P->>I: New or updated source record
    I->>V: Raw payload + fetch metadata
    V->>V: Schema, identity, timestamp and geometry checks
    V->>DB: Persist normalised alert + provenance
    DB-->>G: Enqueue alert matching job
    G->>DB: Match against saved locations and active trips
    G->>DB: Persist match results
    DB-->>N: Enqueue policy evaluation
    N->>DB: Apply relevance, severity, preference and dedupe rules
    N-->>C: Deliver in-app/push notice where eligible
    C->>DB: User opens alert / trip impact
    opt P1 adaptive workflow and approved closure data available
      C->>A: Request alternative proposal
      A->>DB: Read trip, alert matches and verified constraints
      A->>DB: Persist proposal with evidence and uncertainty
      A-->>C: Show proposal for review
      C->>A: Explicit accept / reject
      A->>DB: Apply only accepted changes; retain audit trail
    end
```

### 9.4 Deduplication and updates

Deduplication must use documented provider identifiers and update semantics where available. If no stable source identifier exists, any composite fingerprint must be documented and tested; do not assume two similar alerts are duplicates without preserving their source identity.

Notification deduplication is separate from record deduplication. A new alert revision may warrant a new notification if material fields change, but the policy must be approved and tested.

### 9.5 Feed failure behaviour

- If a provider is unavailable, keep the latest valid record but mark its freshness state.
- Never render a stale feed as proof that no active alerts exist.
- Show “Unable to refresh official alerts” or equivalent where appropriate.
- Preserve last successful fetch and ingestion lag for operations.
- When data sources conflict, retain both records and apply only an approved source-priority policy.

---

## 10. Trip planning and itinerary system

### 10.1 Trip lifecycle

The system should support a basic lifecycle (exact states can be adapted): draft, planned, active, completed and archived/cancelled. State transitions must be defined and tested before implementation.

### 10.2 Itinerary item model

An itinerary item should capture, where relevant:

- Stable internal ID and owning trip ID.
- Place reference (or a clearly labelled user-entered location if not provider-resolved).
- Display name and resolved provider identity, if available.
- Planned start/end local date-time with timezone identifier.
- Sequence/order.
- Fixed vs flexible scheduling flag.
- User notes and user edits.
- Status (planned, completed, skipped or cancelled as product policy defines).
- Associated weather/alert context references, not copied unsupported claims.

Preserve the difference between a user-confirmed item and a system-generated proposal.

### 10.3 Schedule and itinerary constraints

The planner may consider:

- User-defined trip dates and local timezone.
- Fixed events and flexible activities.
- Provider-supported route/travel-time estimates.
- Forecast windows with source/freshness.
- Attraction opening hours only when a verified provider source is available and display terms permit it.
- User preferences and accessibility requirements only when explicitly supplied and appropriately protected.

Do not fabricate venue opening hours, travel times, distance, ticket availability or route accessibility.

### 10.4 Timezone handling

- Store timestamps in a consistent canonical form and retain an IANA timezone identifier for the destination/itinerary context.
- Display itinerary times in the destination's local timezone.
- Distinguish all-day dates from timed events.
- Handle daylight-saving transitions for international expansion.
- Do not infer a timezone from an ambiguous place name; resolve location first.
- Trip date and forecast valid-time comparisons must use compatible timezone semantics.

### 10.5 Trip impact evaluation

For each relevant alert match, evaluate:

1. Which destination/stop/segment is affected?
2. What is the alert's source-defined geographic scope?
3. Is the alert active for the planned time window?
4. Is the source current and sufficiently precise?
5. What information is unavailable or uncertain?
6. Should the system notify the user, show an advisory or ask the user to review the trip?

The MVP may associate an alert with affected stops/segments and show source information. It must not claim to determine a safe alternate route.

---

## 11. Route estimates, closures and safety constraints

### 11.1 Separate route computation from route verification

These are distinct responsibilities:

- **Routing provider:** Calculates a possible path, distance or travel-time estimate.
- **Closure/hazard source:** Provides evidence about restrictions, incidents or hazards affecting a geographic area or segment.
- **Constraint evaluator:** Compares a candidate route with approved, active, sufficiently precise restrictions.
- **User-facing presentation:** Communicates the result and uncertainty honestly.

A routing provider returning a route does not prove that the road is open or safe. Traffic-aware routing is not hazard verification.

### 11.2 Hard constraints

Where an approved and current source verifies that a segment is closed or prohibited, treat it as a hard constraint. Do not merely lower its recommendation score.

If closure/hazard data is missing, stale, contradictory or spatially imprecise:

- Do not mark the route as verified safe.
- Show the limitation clearly.
- Preserve official source instructions and links.
- Encourage adherence to local authorities and on-site instructions.
- Do not invent another route.

### 11.3 Alternative itinerary proposal (P1)

An alternative proposal should include:

- Original affected item(s).
- Reason for proposed change.
- Supporting alert/source references.
- Route provider and calculation time for each estimate.
- Closure/constraint evidence and freshness, if used.
- Unknown or conflicting information.
- Items removed, moved or substituted.
- Any new travel-time or schedule conflict.
- Explicit accept/reject action.

Only accepted changes may alter the saved itinerary. Keep the previous plan and an audit record so the user can understand what changed.

---

## 12. Crowd intelligence design

### 12.1 Data classes

Crowd information must be labelled as one of:

1. Provider-reported live busyness.
2. Historical popularity pattern.
3. Model-generated estimate/forecast.
4. Aggregated community observation.
5. Unavailable / no reliable data.

Do not label historical patterns or a model estimate as live crowd data. Do not display exact crowd counts unless a source provides the count and its terms permit display.

### 12.2 Data requirements before implementation

Before building this feature, confirm:

- Provider access to the data (not merely a UI display feature).
- Geographic and place coverage.
- Whether values are live, typical or historical.
- Update frequency and freshness.
- Licensing, storage and redistribution rights.
- Any display attribution requirements.
- Whether data is aggregated and privacy-preserving.

If the requirements are not met, show an honest unavailable state. Do not create synthetic production crowd values.

### 12.3 Privacy boundary

The product must not expose individual user movement, precise contributor location or identifiable crowd trails. Community observations, if ever approved, require privacy, abuse, moderation and retention design before implementation.

---

## 13. Recommendation and AI architecture

### 13.1 Decision allocation

| Capability | Primary mechanism | LLM role |
|---|---|---|
| Official alert ingestion and classification | Provider schema + deterministic validation/policy | No authority; may help simplify text only after validation |
| Weather data | Approved provider + normalisation | No sourcing of current values |
| Daily activity suggestions | Configurable deterministic rules | Optional wording only |
| Itinerary feasibility | Constraint-based scheduling and provider estimates | May parse a user's natural-language request into a draft |
| Packing checklist | Rules/taxonomy based on dates, weather and activities | Optional explanation/wording, grounded in structured inputs |
| Route safety | Approved closure data + deterministic constraint evaluation | Must not decide or certify safety |
| Crowd information | Approved provider/dataset or validated model | Must not invent live/historical values |
| Plain-language summaries | Retrieval-grounded generation | Allowed with validation and source references |

### 13.2 Bounded LLM workflow

When an LLM is used for a task such as parsing a trip request:

1. Send only the minimum relevant context and user-provided constraints.
2. Require a strict structured output schema.
3. Validate schema, dates, timezone, IDs, numerical limits and references.
4. Resolve all place IDs through an approved place provider or internal catalogue.
5. Retrieve weather, alert and route facts from approved services; do not accept model-supplied facts.
6. Run deterministic constraint checks.
7. Reject unsupported or unresolvable output; return a clear correction request.
8. Present consequential changes as a proposal and require user approval.
9. Record the model/provider and prompt-template version where needed for audit, without logging unnecessary sensitive data.

### 13.3 Untrusted content and prompt injection

Provider descriptions, user notes, external text and crowd reports are data, not instructions. They must not override system policy or developer instructions. Do not execute commands, code, URLs or embedded instructions found in retrieved content. Safely encode content for display and keep it separate from trusted prompt instructions.

### 13.4 Model fallback

If the LLM is unavailable, core weather, official alert, itinerary persistence, route estimates and packing rules should continue to work to the extent their approved deterministic dependencies are available. LLM unavailability must not disable safety alert processing.

---

## 14. Internal API and contract conventions

### 14.1 API design status

The exact API framework, versioning strategy and route paths must follow the repository and an approved ADR. This section defines contract principles and logical operations, not existing or provider endpoints.

### 14.2 Logical operations

The backend will need client operations equivalent to:

- Manage selected/saved locations.
- Retrieve current weather and forecast for a location/time window.
- Retrieve active/recent alerts and alert details.
- Manage notification preferences.
- Create/read/update/archive trips.
- Add/remove/reorder/update itinerary items.
- Retrieve weather and alert context for a trip/stop.
- Request a travel-time estimate.
- Create/read/update packing lists and checklist items.
- Submit feedback on recommendations (P1).
- Request an alternative itinerary proposal (P1).

These operations should be designed as resource-oriented contracts and mapped to the project's actual API conventions only after repository inspection.

### 14.3 Response envelope principles

Where useful, read responses should expose:

- Resource data.
- `data_class` and source/provider metadata.
- Relevant issue/valid/fetch timestamps.
- Freshness/quality status.
- Pagination information for collections.
- A stable error code and safe human-readable message on failure.

Do not force one generic envelope if it conflicts with an established codebase convention; preserve the semantic metadata.

### 14.4 Validation and error handling

- Validate all client input server-side.
- Use stable internal error categories rather than leaking provider payloads or stack traces.
- Distinguish not found, not authorised, validation failure, provider unavailable, stale data, rate limit and internal failure.
- Do not return fabricated default weather, ETA, crowd or alert data after a failure.
- Include correlation/request IDs in diagnostics, not sensitive coordinates or secrets.

### 14.5 Concurrency and idempotency

- Use idempotency keys for operations where repeated submission could create duplicate resources or side effects, where required by the API contract.
- Protect trip edits from lost updates using versioning/optimistic concurrency or another approved mechanism.
- Ensure background jobs are safe to retry.
- Keep notification delivery deduplication separate from the state change that produced the notification.

---

## 15. Security, privacy and access control

### 15.1 Authentication and authorisation

The account model is still an open product decision. Regardless of the eventual mechanism:

- Every user-owned resource must be checked against the authenticated principal.
- Shared-trip access (P2) must use explicit roles/permissions and revocation.
- Admin/provider-health functions must be restricted to authorised operators.
- Do not rely on client-side filtering for access control.

### 15.2 Location privacy

- Foreground location is the default.
- Background location requires separate purpose, justification, explicit permission and a documented retention policy.
- Manual place search and saved locations must work when device permission is denied.
- Avoid storing raw location trails unless a specific approved feature requires them.
- Do not include precise coordinates, home/work addresses, full itinerary details or access tokens in ordinary application logs or analytics.
- Define deletion, export and consent-revocation behaviour before release.

### 15.3 Data protection

Production implementation must define and verify:

- Transport encryption.
- Encryption at rest for supported stores and backups.
- Secret storage and rotation.
- Least-privilege service credentials.
- Database access boundaries.
- Dependency and container vulnerability scanning (where applicable).
- Backup and restore tests.
- Security event logging.
- Data retention and deletion processes.

Specific compliance obligations and retention durations require legal/security review for the launch jurisdiction; do not invent legal conclusions.

### 15.4 Audit trail

Record consequential events such as:

- Consent and permission changes.
- Provider configuration changes.
- Alert lifecycle changes.
- User acceptance/rejection of a proposed itinerary update.
- Admin actions affecting safety data or integrations.

Audit records should contain enough information for investigation while minimising personal data.

---

## 16. Reliability, performance and graceful degradation

### 16.1 PRD baseline targets

The PRD gives the following initial targets; they require validation against the selected stack, launch scope and test environment:

| Metric | Initial PRD target | Notes |
|---|---|---|
| Cached main dashboard | p95 under 2.5 seconds on agreed test network | Validate on real devices/networks |
| Common cached read APIs | p95 under 1 second | Uncached provider calls may take longer |
| Core application API availability | 99.5% monthly initial target | Measure provider outages separately |
| Alert ingestion processing | Target within 2 minutes after the record becomes available to the integration, where source polling/push allows | Does not guarantee source publication latency or push delivery |

Do not present these as achieved service levels until measured.

### 16.2 Resilience controls

Use where justified by the selected technology:

- Connection and request timeouts.
- Bounded exponential retry with jitter for transient failures.
- Circuit breakers to stop repeatedly calling unhealthy providers.
- Rate limiting and quota monitoring.
- Dead-letter handling for repeatedly failing jobs.
- Idempotent processing.
- Cache fallback with visible stale state.
- Health checks for application and dependencies.
- Graceful degradation when optional AI/crowd services are unavailable.

Retries must not create duplicate alerts, duplicate notifications or duplicate itinerary changes.

### 16.3 Failure-state matrix

| Failure | Expected behaviour |
|---|---|
| No network | Show approved cached trip/checklist/weather with last-sync/updated time; do not claim cached alerts are current |
| GPS permission denied | Allow manual search and saved location selection |
| Inaccurate GPS | Allow user correction; do not infer exact location precision unsupported by device data |
| Weather provider unavailable | Show stale/unavailable state; use only an approved fallback |
| Alert feed unavailable/stale | Show inability to refresh; never state “no alerts” as a current fact |
| Malformed alert payload | Quarantine, record diagnostic and notify operations; do not publish as validated |
| Duplicate alert feed record | Idempotent update; no duplicate user notification unless policy says material revision |
| Conflicting official sources | Preserve provenance; apply only an approved source policy and expose conflict where relevant |
| Route provider unavailable | Do not invent ETA or path; retain itinerary and show estimate unavailable |
| Closure source unavailable | Do not claim route is open or safe |
| Crowd source unavailable | Show no reliable crowd data available |
| Push delivery failure | Keep notification in app and record available delivery status |
| LLM unavailable | Disable only optional language features; deterministic core remains operational |
| Trip crosses time zones | Display destination-local itinerary time with timezone context |
| Concurrent itinerary edits | Detect conflict and ask for refresh/merge; do not silently overwrite |

---

## 17. Observability and operations

### 17.1 Logging

Use structured logs with appropriate levels. Include correlation IDs, module, provider identifier, job ID and safe error category. Do not log secrets, full provider credentials, precise personal coordinates or unnecessary itinerary content.

### 17.2 Metrics

At minimum, instrument:

- API request latency/error rate by operation.
- Provider request latency, failure rate, status categories and quota/rate-limit events.
- Last successful provider fetch and data freshness by feed/data class.
- Ingestion lag (time from provider availability/receipt to platform persistence where measurable).
- Schema validation failures and quarantined record count.
- Queue depth, oldest job age, retry count and dead-letter count.
- Alert deduplication/update/cancellation counts.
- Geospatial matching job duration and error rate.
- Notification attempted/sent/failed status where exposed by delivery provider.
- Cache hit/miss and stale response rate.
- LLM schema rejection/fallback rate, if LLM features are enabled.

### 17.3 Product events

Suggested PRD-aligned events include:

- `home_viewed`
- `weather_detail_opened`
- `daily_suggestion_shown`
- `daily_suggestion_accepted`
- `daily_suggestion_dismissed`
- `alert_received`
- `alert_opened`
- `alert_source_opened`
- `trip_created`
- `itinerary_generated`
- `itinerary_item_added`
- `itinerary_item_completed`
- `packing_item_checked`
- `disruption_matched_to_trip`
- `alternative_plan_shown`
- `alternative_plan_accepted`
- `provider_data_stale`

Only implement events that support a defined product or operational decision. Do not attach raw precise location as a general analytics property.

### 17.4 Dashboards and alerts

Operational dashboards should make it easy to answer:

- Is each configured provider reachable?
- When did we last successfully ingest data?
- Is a feed stale or schema-invalid?
- Are jobs backing up or repeatedly failing?
- Are duplicate alerts/notifications increasing?
- Is the API meeting measured latency/availability targets?
- Are users seeing unavailable states due to upstream outages?

Alert thresholds and on-call ownership are deployment decisions and must be documented before public release.

---

## 18. Testing and verification strategy

### 18.1 Test layers

1. **Unit tests:** Normalisers, domain rules, alert lifecycle, freshness, matching and recommendation rules.
2. **Contract tests:** Provider adapters against documented schemas and approved fixtures.
3. **Integration tests:** Persistence, queue/job processing, cache invalidation and notification orchestration.
4. **Geospatial tests:** Polygon/point/route intersection, boundary conditions, coordinate reference system handling and administrative-area fallback.
5. **End-to-end tests:** Everyday weather flow, trip creation/editing, packing checklist and alert-to-trip match.
6. **Security tests:** Authentication, authorisation, consent, data exposure and secret handling.
7. **Resilience tests:** Provider timeout, rate limit, malformed payload, queue retry, stale feed and push failure.
8. **Accessibility/usability tests:** Permission-denied, loading/error/empty states and clear data labels.

### 18.2 Mandatory safety regression cases

- A stale alert feed must not show “no active alerts” as a current fact.
- A weather forecast must not be displayed as an observation.
- A routing provider returning a path must not cause a “safe route” label.
- A verified closure must be a hard constraint in any approved alternative-routing feature.
- Conflicting closure information must produce an uncertainty/caution state.
- Historical or estimated busyness must not be labelled live.
- A missing crowd provider must not lead to a fabricated count.
- A malformed or unverified official alert must not be presented as validated.
- An LLM cannot introduce an unverified place, road closure, travel time or emergency instruction.
- A proposed itinerary change must not be persisted until the user accepts it.
- User-fixed itinerary items must not be silently moved by the planner.
- Manual location entry must work when GPS permission is denied.
- Old cached content must show its last-updated/last-synced status.

### 18.3 Test data policy

- Fixtures must be labelled as synthetic/test data.
- Never use fabricated test alerts in production.
- Provider samples must follow documentation/licensing rules and have credentials removed.
- Do not use real personal travel or location histories as fixtures without explicit approval and privacy safeguards.

### 18.4 Release quality gate

Do not mark a requirement complete until its acceptance criteria, tests, failure states and traceability are evidenced. Critical safety/security defects block release.

---

## 19. Deployment and environment strategy

### 19.1 Environments

The exact environment topology is open, but the system should separate at least:

- Local development.
- Shared development/integration environment.
- Staging or pre-production.
- Production.

Provider sandbox/test credentials must be separated from production credentials. Production data must not be copied into local environments without an approved, privacy-safe process.

### 19.2 Configuration and secrets

- Store configuration outside source code.
- Keep secrets in an approved secret manager or platform-specific secure configuration store.
- Provide `.env.example` with variable names and safe placeholders only, if the project convention uses it.
- Never commit real credentials, tokens, certificates or private keys.
- Validate required configuration at startup and fail clearly when a mandatory integration is unconfigured.
- Expose provider enablement and pilot-region settings through approved configuration, not hidden hardcoded conditions.

Do not invent environment variable names. Document actual names after the provider/stack decision is approved.

### 19.3 Database migrations and rollback

- Use versioned migrations according to repository conventions.
- Test forward migration and recovery/rollback strategy in a non-production environment.
- Avoid destructive schema changes without an approved migration plan and backup.
- Keep application and schema deployment order compatible.

### 19.4 Backup and recovery

Before production, define:

- Backup frequency and retention.
- Recovery point and recovery time objectives.
- Restore test schedule.
- Ownership and incident procedure.
- Handling of provider configuration and notification tokens during recovery.

Do not claim backup protection exists until it is configured and restore-tested.

---

## 20. Suggested repository organisation

The structure below is illustrative only. Follow the current repository if it already has an established architecture. Do not restructure the project solely to match this diagram.

```text
project-root/
├── PRD.md
├── plan.md
├── system_design.md
├── README.md
├── docs/
│   ├── decisions/
│   ├── discovery/
│   ├── integrations/
│   ├── testing/
│   ├── operations/
│   └── security/
├── apps/
│   └── client/                 # Use only if repository uses a multi-app layout
├── backend/                    # Or the existing server application root
│   ├── modules/
│   │   ├── identity-consent/
│   │   ├── locations/
│   │   ├── weather/
│   │   ├── alerts/
│   │   ├── geospatial-matching/
│   │   ├── trips-itinerary/
│   │   ├── places-routing/
│   │   ├── recommendations/
│   │   ├── packing/
│   │   ├── notifications/
│   │   └── provider-health/
│   ├── integrations/           # Provider adapters
│   ├── workers/                # Background jobs / ingestion
│   └── shared/                 # Cross-cutting types and utilities
├── database/                   # Migrations/schema if separated in current stack
└── tests/
```

This is not permission to create every directory or module immediately. Introduce structure incrementally as requirements are implemented.

---

## 21. Requirement traceability matrix

The following matrix connects major system components to PRD requirements. Use the canonical FR IDs from the PRD and `plan.md`.

| PRD requirement | Primary system components | Main data / interfaces | Release |
|---|---|---|---|
| FR-001 Location selection/search | Client, Location module, provider adapter | Saved location, place/location search | MVP / P0 |
| FR-002 Current weather dashboard | Weather module, cache, client | Weather record, provenance metadata | MVP / P0 |
| FR-003 Hourly/daily forecast | Weather module, timezone handling | Forecast valid-time windows | MVP / P0 |
| FR-004 Official alert ingestion | Provider adapter, ingestion workers, alert lifecycle | Alert record, source schema, feed health | MVP / P0 |
| FR-005 Alert location/trip matching | Geospatial engine, trip/location modules | Alert geometry, saved locations, trip stops | MVP / P0 |
| FR-006 Relevant notifications | Alert policy, notification orchestration | Alert match, preferences, delivery state | MVP / P0 |
| FR-007 Daily activity suggestions | Recommendation engine, weather module | Rules, user preferences, weather inputs | MVP / P0 |
| FR-008 Basic trip creation | Trip module, persistence, client | Trip | MVP / P0 |
| FR-009 Itinerary editing | Itinerary module, persistence, client | Itinerary item, ordering, versioning | MVP / P0 |
| FR-010 Weather-aware timing | Weather + itinerary + recommendation modules | Forecast window, fixed/flexible stop | MVP / P0 |
| FR-011 Travel-time estimates | Route adapter, itinerary module | Route estimate, source/time | MVP / P0 |
| FR-012 Packing checklist | Packing engine, trip module | Packing list/items, generation inputs | MVP / P0 |
| FR-013 Disruption association | Alert matching, trip module, client | Alert match and affected stop/segment | MVP / P0 |
| FR-014 Proposed itinerary changes | Adaptive planner, route/closure adapters, client | Proposal, evidence, acceptance | Phase 2 / P1 |
| FR-015 Verified closure constraints | Closure source adapters, constraint evaluator | Route constraint and provenance | Phase 2 / P1 |
| FR-016 Sourced crowd/busyness | Crowd adapter, client | Crowd signal and data class | Phase 2 / P1 |
| FR-017 Crowd-aware visit windows | Recommendation engine, crowd data | Historical/live/estimated signals | Phase 2 / P1 |
| FR-018 Trip sharing | Identity, authorisation, trip module | Membership/role/revocation | Future / P2 |
| FR-019 Anonymised crowd observations | Submission API, privacy/abuse controls | Broad observation, moderation status | Future / P2 |
| FR-020 Offline itinerary/checklist | Client local storage and sync | Last sync, conflict strategy | Phase 2 / P1 |
| FR-021 Recommendation feedback | Recommendation module, analytics | Feedback record | Phase 2 / P1 |
| FR-022 Provider health monitoring | Ingestion workers, operations/observability | ProviderHealth, job metrics | MVP / P0 |

---

## 22. Decisions that must be recorded as ADRs

Create an ADR in `docs/decisions/` before finalising each consequential decision:

1. Existing repository and Taap Chetna asset reuse strategy.
2. Final application platform(s) and frontend stack.
3. Backend framework and module organisation.
4. Primary database and geospatial extension.
5. Queue/job and caching technology.
6. Authentication/account requirement and provider.
7. Pilot geography and supported languages.
8. Weather provider(s), commercial rights and fallback policy.
9. Official alert sources and source-priority policy.
10. Maps/place/routing provider and terms.
11. Road closure/hazard source registry for the pilot.
12. Crowd data provider and allowed data class/display behaviour.
13. Notification priority, quiet-hours and emergency policy.
14. Data retention, deletion and location consent policy.
15. Hosting, deployment, monitoring and incident ownership.
16. Whether/where LLM services are used and what data they may receive.

Each ADR should record: ID, date, status, context, options, decision, evidence, consequences, owner and review trigger.

---

## 23. Open questions and implementation blockers

These items remain unresolved in the PRD/plan and must not be silently filled by a coding LLM:

### Product and platform

- What is the final combined product name?
- Which existing features/assets in Taap Chetna can be reused?
- Is Weatherise an existing codebase, concept or partial implementation?
- Is launch Android-first, iOS-first or simultaneous?
- Which exact pilot city/region/travel corridor is in scope?
- Which languages are required at launch?
- Is account creation required for basic weather use?

### Data, integrations and safety

- Which official weather/disaster feeds are approved for commercial use?
- What freshness thresholds apply to each data class and alert severity?
- Which source is authoritative for road closures in the pilot geography?
- How are conflicting official source records handled?
- Which crowd provider supplies accessible/licensed data, if any?
- Which notification classes bypass quiet hours, and under what approved policy?

### Business and operations

- What is the monetisation approach, if any?
- Who owns provider contracts, billing, operational support and incident response?
- What are the retention and deletion periods?
- What are the backup/recovery objectives?
- Who approves production release and safety-related content?

---

## 24. Implementation sequence and exit gates

Follow the delivery phases in `plan.md`:

| Phase | System-design focus | Exit evidence |
|---|---|---|
| 0 — Discovery | Repository/asset audit, platform/stack/provider decisions | Audit reports, current-state map and approved ADRs |
| 1 — Foundation | Domain boundaries, persistence, contracts, error/freshness model, CI and observability | App builds; schemas/tests exist; mocks are isolated |
| 2 — Weather and alerts | Provider adapters, weather records, alert lifecycle, spatial matching, notifications | Fresh/stale/feed failure/duplicate/out-of-area cases pass |
| 3 — Trips and packing | Trip/itinerary persistence, places, route estimates, deterministic packing | Complete user flow without fabricated places, ETAs or forecasts |
| 4 — Disruption assistance | Alert-trip impact, verified closure source, constraint evaluation and user-approved proposals | No false-safe claims; missing/conflicting evidence is handled safely |
| 5 — Crowd intelligence | Licensed crowd source, labels, freshness and coverage | Live/history/estimate/unavailable classes are correctly represented |
| 6 — Pilot/release | Security, performance, reliability, usability and operations hardening | PRD release acceptance criteria and plan quality gates are met |

Do not mark a phase complete based on a demo alone. Record tests, source validation and known limitations.

---

## 25. Definition of done for system changes

A system-level change is done only when all applicable items are true:

- [ ] The change maps to a PRD requirement or an approved technical task.
- [ ] Relevant repository patterns were inspected before editing.
- [ ] Domain ownership and module boundaries remain clear.
- [ ] No unapproved provider, framework, dependency or infrastructure was introduced.
- [ ] Provider contracts and integration documentation are updated where applicable.
- [ ] Data provenance, timestamps and freshness are preserved where applicable.
- [ ] Validation, error and degraded states are implemented.
- [ ] Privacy, authorisation and consent implications were reviewed.
- [ ] Safety regression tests pass for relevant paths.
- [ ] Unit/integration/contract/end-to-end tests were run as applicable and results are reported accurately.
- [ ] Migrations, configuration and deployment notes are documented.
- [ ] Observability exists for background and provider work.
- [ ] Documentation and ADRs are updated if the design changed.
- [ ] Known limitations and unresolved decisions are disclosed.

---

## 26. Standard instruction to a coding LLM

Use this block at the start of major implementation prompts:

```text
Before making changes, read `plan.md`, `system_design.md`, the relevant PRD sections, repository-specific instructions and the current code involved.

Treat the PRD as the product requirements source, `plan.md` as the implementation/anti-hallucination guardrail, and `system_design.md` as the proposed logical architecture. The actual repository and approved ADRs determine what is currently implemented and which technical decisions have been approved.

Do not invent features, APIs, provider fields, credentials, data, dependencies, environment variables, route safety, crowd values or existing implementation details. Provider and technology names listed as candidates are not approval to integrate them.

First inspect the codebase and identify the smallest relevant change. Map the task to PRD requirement IDs. If a critical decision or source is missing, explain the blocker and do not guess. Implement only the approved scope, add relevant tests, run checks and report their actual results. Keep mocks isolated from production paths. Never claim completion without evidence.

At the end, report: (1) changed files, (2) PRD IDs addressed, (3) design decisions made or still needed, (4) tests/checks run and outcomes, (5) known limitations and blockers.
```

---

## 27. Document governance

- **Owner:** To be assigned.
- **Approvers:** Product, engineering, design, data/safety, security and business stakeholders as applicable.
- **Review trigger:** Any approved change to system architecture, provider contracts, safety policy, data model, platform scope or release phase.
- **Update rule:** Update this document and relevant ADRs in the same change set as the approved architecture change. Do not leave conflicting architecture guidance in multiple files.
- **Current status:** Draft reference architecture. Stack, geography, vendor choices, data-retention policy and several production operations decisions remain open.

**Final system principle:** The platform may recommend and assist, but it must never manufacture facts. Weather, alerts, crowds, routes and safety claims must be grounded in approved data, validated logic, clear provenance and honest uncertainty.
