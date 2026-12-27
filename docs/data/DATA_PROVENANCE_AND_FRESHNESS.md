# Data Provenance and Freshness Policy

**Status:** Draft Foundation Standard (`[PROPOSED]`)  
**Purpose:** Ensure every user, developer, and AI agent can distinguish authoritative measured data from forecasts, caches, estimates, historical patterns, simulations, and unavailable states.

---

## 1. Core Principle

> **A simulated, cached, historical, estimated, or fallback value must never be presented as live verified information.**

This platform does not invent precision, certainty, or coverage beyond what the upstream provider actually documents and returns.

---

## 2. Canonical Data Classifications

Every important datum returned by backend services, stored in databases/caches, passed to LLMs, or rendered in the UI must carry an explicit `dataClass`:

| `dataClass` | Definition | UI Labelling Requirement | May Drive Safety Claims? |
|---|---|---|---|
| `LIVE_OBSERVATION` | Measured/current observation returned by an approved provider/sensor | Label as observed/current with source & observation timestamp | Yes (subject to freshness) |
| `FORECAST` | Modelled future condition for a specified valid-time window | Label as forecast with valid time, source, and retrieval time | Guidance only (never guarantee) |
| `CACHED` | Previously retrieved record served from cache; preserves its original `dataClass` | Show original timestamp + "Cached" / "Last updated" indicator | Only if within freshness TTL |
| `HISTORICAL` | Past observations or typical patterns (e.g., historical crowd popularity, 2001–2014 NCRB ML lineage) | Clearly label time window / "Typical pattern" / "Historical" | No |
| `ESTIMATE` | Platform-calculated or heuristic value (e.g., Heat Index, wet-bulb, ward canopy offset, model prediction) | Label as "Estimate" / "Calculated" with method/version | Only with documented domain review |
| `SIMULATION` | Synthetic, deterministic, or fallback placeholder generated when an upstream source is unavailable | Must clearly display "Simulated / Not Live" | **Never** |
| `USER_REPORT` | User-submitted observation or note (e.g., future P2 crowd report) | Label as unverified community report with timestamp | **Never** alone |
| `OFFICIAL_ALERT` | Warning or disaster alert issued by a recognised authority (e.g., IMD, NDMA Sachet) | Preserve source authority, original wording, severity, issue & expiry times | Yes (authoritative reference) |
| `THIRD_PARTY_DATA` | Non-government commercial/community provider data (e.g., POIs, routes, crowd) | Display required attribution and retrieval time | No (route ≠ safety proof) |
| `UNAVAILABLE` | Requested data could not be retrieved or does not exist for the target location/time | Explicitly state unavailable + reason/last successful check | **Never** |

---

## 3. Required Metadata Envelope

Where technically supported by the source, every important record must preserve:

| Field | Description | Required When |
|---|---|---|
| `source` | Provider/system name and external record ID if available | Always |
| `retrievedAt` | ISO-8601 UTC timestamp when the platform fetched the record | Always |
| `observedAt` / `forecastValidAt` | When the observation occurred or forecast period applies | Weather / crowd / ML |
| `validityPeriod` | `validFrom` / `validTo` / `expiresAt` | Alerts, forecasts, closures |
| `location` | Coordinates and/or admin area + spatial precision note (and timezone IANA ID) | Location-bound data |
| `confidenceOrQuality` | Provider-supplied confidence or documented internal quality status (`VALIDATED`, `STALE`, `PARTIAL`, `CONFLICTING`, `UNAVAILABLE`) — **never invented probabilities** | Always |
| `isFallback` | Boolean (`true` if fallback provider or simulation was used) | Always |
| `dataClass` | Canonical classification from Section 2 | Always |

---

## 4. Known Provenance Defects to Remediate in Taap Chetna

Before reusing Taap Chetna services (`Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_CONTEXT.md`):

1. **`TC-V01`:** Unknown geocode silently defaults to Kolkata (`22.57, 88.36`) — must return an explicit location-resolution error.
2. **`TC-V02`:** `getSimulatedWeather()` must be marked `SIMULATION` / `isFallback: true` and blocked from driving safety advice.
3. **`TC-V03`:** Out-of-range forecast dates apply deterministic shifts while returning `isLive: true` — must return `UNAVAILABLE` (or explicitly labelled `ESTIMATE` if separately approved).
4. **`TC-V04`:** Ward weather uses heuristic `treeCanopy` / index offsets — must be labelled `ESTIMATE`, not measured ward sensors.
5. **`TC-V05`:** Citizen risk calculation defaults to `temp=32, humidity=65` if omitted — must require explicit sourced inputs or clearly flag defaults.
6. **`TC-V13`:** Macro ML model (2001–2014 data) is queried with hardcoded year `2024` — must carry training-window and `HISTORICAL` / `ESTIMATE` metadata.

---

## 5. Freshness & Stale-Data Rules

- Freshness thresholds must be configured **per provider and per data class** (exact values are **Open / Pending** provider contracts in `docs/integrations/`).
- When data exceeds its freshness threshold:
  - Mark `qualityStatus: STALE` and display the age/timestamp clearly.
  - **Alerts:** Never render a stale or failed alert feed as *"No active alerts."* Display *"Unable to refresh official alerts"* with the last successful check time.
  - **Routes/Closures:** Never treat stale or missing closure data as proof a road is open.
  - **Crowd:** Never extrapolate old observations into "live" crowd claims.
  - **Offline caches:** Clearly display *"Last synced at [time]"* and warn that cached alerts may be outdated.

---

## 6. Provider Accuracy Disclaimer

This platform does not guarantee accuracy, completeness, or timeliness beyond each external provider's documented terms and SLA. When official sources conflict, preserve both records with provenance and apply an approved source-priority policy (`ADR-0011`) rather than silently averaging warnings.
