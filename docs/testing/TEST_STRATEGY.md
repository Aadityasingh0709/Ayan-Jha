# Test Strategy

**Status:** Draft Foundation Standard (`[PROPOSED]`)  
**Current test execution status:** **No automated tests exist or have been executed in this repository** because this repository contains documentation only and the Taap Chetna repository is not checked out locally. `[CODE-OBSERVED]` / `[NOT VERIFIED]`

---

## 1. Guiding Principle

A feature is **never** complete until its relevant automated tests have been written, executed, and passed with observed output. Never claim tests pass based on code reading or documentation alone.

---

## 2. Test Layers

| Layer | Scope | Key Expectations |
|---|---|---|
| **Unit tests** | Pure calculations, normalisation, validation, rules, timezone math | Heat Index & wet-bulb bounds (`TC` domain), packing rules, activity suggestions, severity mapping, freshness evaluation, input validation. |
| **Contract tests** | Provider adapters & internal API envelopes | Validate parsing against documented provider schemas and labelled synthetic fixtures; catch renamed/missing fields, unit mismatches, and malformed payloads. |
| **Integration tests** | Persistence, cache, queue, geospatial matching, notification orchestration | DB transactions, optimistic concurrency, idempotent alert ingestion, polygon/point/admin-area intersection, deduplication, retry/dead-letter behaviour. |
| **API tests** | HTTP endpoints, auth, RBAC, error envelopes | Status codes, parameter names (e.g., `TC-V12` `query` vs `q`), ownership checks, rate limits, safe error messages without stack traces. |
| **Frontend tests** | Components, hooks, state handling | Loading, empty, error, offline, stale-data, partial-data, and permission-denied states; clear source/timestamp/data-class badges. |
| **Backend tests** | Domain services & controllers | Service boundaries, no silent coordinate/weather defaults (`TC-V01`, `TC-V05`), proper provenance propagation. |
| **Database tests** | Schema constraints, indexes, migrations | Reversible migrations where practical, spatial index queries, referential integrity, rollback checks on non-production data. |
| **End-to-end (E2E) tests** | Critical user journeys across UI + API + DB | Everyday mode, trip planning, packing, alert-to-trip matching, and permission-denied manual search. |
| **Security tests** | AuthN/AuthZ, secrets, injection, privacy | Cross-user trip isolation, RBAC separation (`CITIZEN` vs `MUNICIPAL_OFFICER` vs `SYSTEM_ADMIN`), no fallback JWT secrets (`TC-V09`), prompt-injection resistance, no PII/coordinates in logs. |
| **Performance tests** | Latency & throughput under target load | Measure cached dashboard p95 (PRD target < 2.5s) and cached read API p95 (PRD target < 1s) — do **not** claim targets are met until measured. |
| **Accessibility tests** | Screen readers, contrast, text scaling, keyboard/touch | Focus order, contrast ratios, semantic labels, minimum touch targets, readable alert severity without relying solely on color. |

---

## 3. Domain-Specific Verification Suites

### 3.1 Weather Data Validation & Freshness Testing
- Verify units, timezone identifiers, and forecast valid-time windows (including midnight/DST transitions).
- Verify observations (`OBSERVATION`) are never labelled as forecasts (`FORECAST`), and vice versa.
- Verify stale records past their approved freshness threshold display stale indicators and never claim current status.
- Verify out-of-range forecast requests fail or return `UNAVAILABLE` — never deterministic shifts labelled `isLive: true` (`TC-V03`).

### 3.2 External API Failure & Fallback Testing
- Simulate timeouts, HTTP 429 rate limits, HTTP 5xx errors, DNS failures, and malformed JSON/XML payloads.
- Verify bounded retries, circuit-breaker behavior, and dead-letter routing for ingestion jobs.
- Verify fallback/simulated data (`TC-V02`) carries `isFallback: true` and `dataClass: SIMULATION` (or `ESTIMATE`), is visibly labelled, and **never** drives safety-critical recommendations.
- Verify unresolved geocoding returns an explicit error — never silently resolves to Kolkata (`TC-V01`).

### 3.3 Alert Verification Testing
- Verify official alert lifecycle transitions: `RECEIVED` → `VALIDATED` → `ACTIVE` → `UPDATED` / `CANCELLED` / `EXPIRED` / `QUARANTINED`.
- Verify duplicate external IDs do not create duplicate alert records or duplicate user notifications.
- Verify alerts **inside** vs. **outside** a polygon or administrative region produce expected relevance matches.
- Verify stale or unreachable alert feeds display *"Unable to refresh official alerts"* — never *"No active alerts"*.
- Verify malformed official alerts are quarantined and never published as validated.
- Verify officer-authored municipal alerts are visually and semantically separated from official IMD/NDMA feeds.

### 3.4 Travel & Route Disruption Testing
- Verify route API failure returns ETA unavailable rather than an invented estimate.
- Verify a route returned by a mapping API alone **never** sets `safety_verified = true`.
- Verify a known verified closure intersecting a route is treated as a hard constraint.
- Verify missing or conflicting closure information triggers an explicit caution/uncertainty state.
- Verify material itinerary changes are stored as proposals and **never** applied without explicit user confirmation.
- Verify user-fixed itinerary items are never silently moved or deleted.

### 3.5 AI Response Evaluation (Shakti / Unified Assistant)
- Verify every numeric weather value, alert detail, place ID, and ETA cited by the LLM matches retrieved tool/backend outputs.
- Verify hallucinated place IDs, unverified opening hours, fabricated live crowd counts, and ungrounded safety claims are rejected.
- Verify prompt-injection payloads inside external descriptions or user notes cannot override system policies or trigger unauthorized tools.
- Verify LLM unavailability leaves deterministic weather, alert, itinerary, and packing flows fully functional.

### 3.6 Regression Testing (Including Taap Chetna Baseline)
Once `taap-chetna` is checked out locally, maintain regression coverage for:
- `TC-V01` (no silent Kolkata fallback) through `TC-V16` (duration-aware What-If and travel inputs).
- Heat-index and wet-bulb formula known test vectors.
- `heatBurdenService` temperature field mapping (`temperature` vs `temp`, `TC-V14`).
- `/api/weather/search` query parameter contract (`TC-V12`).
- Shakti provider selection, timeout handling, and strict JWT secret requirement (`TC-V07`–`TC-V09`).

---

## 4. Critical User Journey Acceptance Criteria

1. **Everyday Home (`FR-001`–`FR-003`, `FR-007`):**
   - Denying GPS permission still allows manual city search and shows accurate sourced weather with timestamp.
   - Daily suggestion appears only when supported data exists; neutral state shown otherwise.
2. **Official Alert Matching (`FR-004`–`FR-006`):**
   - Test alert overlapping a saved location surfaces with source, severity, validity period, and original wording.
   - Expired or cancelled alert is no longer shown as active.
3. **Trip Creation & Itinerary (`FR-008`–`FR-011`):**
   - Created trip and reordered stops persist across restarts.
   - Fixed items remain pinned; schedule conflicts and unavailable ETAs are surfaced honestly.
4. **Smart Packing (`FR-012`):**
   - Checklist reflects destination, dates, forecast, and activities; users can edit/check items; weather-sensitive reasons are shown.
5. **Disruption-to-Trip Impact (`FR-013`, `FR-014`–`FR-015` P1):**
   - Overlapping disruption flags the affected stop/segment with source and uncertainty.
   - Proposed changes require explicit user approval before modifying the saved itinerary.
6. **Crowd Intelligence (`FR-016`–`FR-017` P1):**
   - Historical or estimated busyness never renders with a "Live" label.
   - Unavailable crowd data renders an explicit unavailable state.

---

## 5. Test Data Policy

- All synthetic/mock fixtures must be clearly labelled and isolated from production configuration.
- Never use real user location trails, private itineraries, or health profiles as test fixtures.
- Never store API keys or secrets inside fixtures.
