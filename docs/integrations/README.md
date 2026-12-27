# External Integrations Registry

This folder stores verified external provider contracts for the **Unified Weather & Travel Platform (Taap Chetna + Weatherise)**.

Use [`INTEGRATION_CONTRACT_TEMPLATE.md`](INTEGRATION_CONTRACT_TEMPLATE.md) for every approved or under-review integration.

> **Important:** None of the candidate providers below are approved or connected in this repository. Snapshot references to Taap Chetna come from `Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_CONTEXT.md` and have **not** been locally executed or verified. `[README-DOCUMENTED]` / `[NOT VERIFIED]`

---

## Integrations Requiring Investigation

| Category | Candidate Providers / Notes | Current Status | Key Verification Needed |
|---|---|---|---|
| **Weather data & forecasting** | Open-Meteo (snapshot-observed in Taap Chetna); IMD API platform; OpenWeather One Call | `CANDIDATE` / `NOT VERIFIED` | Commercial terms (IMD 2025 RTI noted free access was non-commercial), accuracy, coverage, SLAs, freshness, and fallback policy (`ADR-0010`). |
| **Geocoding & reverse geocoding** | OpenStreetMap Nominatim (snapshot-observed in Taap Chetna, `countrycodes=in`); Open-Meteo geocoder; Mappls; Google Geocoding | `CANDIDATE` / `NOT VERIFIED` | Nominatim rate limits forbid heavy production autocomplete; fix silent Kolkata fallback (`TC-V01`). |
| **Maps & routing / ETAs** | Google Maps Routes API; Mappls Routing API | `NOT STARTED` | Billing, regional coverage, caching/display terms, traffic quality (`ADR-0012`). Remember: route ≠ safety proof. |
| **Official weather alerts** | IMD warnings / nowcasts / highway warnings | `NOT STARTED` | Portal access, commercial rights, schemas, update frequency, polygon precision (`ADR-0011`). |
| **Government disaster alerts** | NDMA Sachet RSS / CAP XML feeds | `NOT STARTED` | Feed format, IDs, update/cancel semantics, geographic precision, latency, terms (`ADR-0011`). |
| **Road disruption & closures** | Official highway / state / local authority sources and approved partners | `NOT STARTED` | No single national feed confirmed; region-by-region registry required before P1 (`FR-015`, `ADR-0013`). |
| **Places & destination discovery** | Google Places API; Mappls Nearby API | `NOT STARTED` | Coverage, opening hours availability, place ID stability, attribution & caching terms (`ADR-0012`). |
| **Crowd & busyness information** | Provider-supported busyness displays; licensed partner datasets; future anonymised community observations | `NOT STARTED` | Raw API availability vs. UI-only, live vs. historical distinction, licensing, privacy (`FR-016`, `ADR-0014`). |
| **Notifications & push delivery** | Firebase Cloud Messaging (FCM); Apple Push Notification service (APNs); managed service | `NOT STARTED` | Depends on client platform choice (`ADR-0002`); delivery telemetry, quiet-hour bypass policy. |
| **AI / LLM providers** | Ollama (local) & Groq (snapshot-observed in Taap Chetna); hosted LLM APIs | `CANDIDATE` / `NOT VERIFIED` | Model pinning (`TC-V07`: README Llama 3.3 70B vs. code `qwen/qwen3.8-27b`), failover (`TC-V08`), privacy/data-sharing terms, prompt-injection controls. |

---

## Ground Rules

- Never copy secrets, API keys, or credentials into this folder.
- Keep all external providers behind backend adapter interfaces so vendors can be replaced without rewriting domain logic.
- Do not claim an integration is live, verified, or commercially permitted until its contract is completed and signed off.
