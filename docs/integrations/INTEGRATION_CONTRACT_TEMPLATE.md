# Integration Contract: [Provider / Integration Name]

- **Integration Name:** [e.g., IMD Weather Warnings]
- **Purpose:** [Which PRD requirement(s) / user value it serves, e.g., `FR-004`]
- **Current Status:** `CANDIDATE` | `UNDER REVIEW` | `APPROVED` | `IMPLEMENTED` | `DEPRECATED`
- **Provider:** [Official vendor / government agency name]
- **Last Verified Date:** YYYY-MM-DD
- **Owner:** [Assigned engineer / team]

> **Rule:** Never copy real API keys, tokens, passwords, or private credentials into this document. Do not mark `APPROVED` without licensing, security, and product-owner sign-off.

---

## 1. Data Consumed
[Exact endpoints/feeds, API versions, parameters, and documented response fields. Never invent undocumented fields.]

## 2. Data Produced (Internal Normalised Contract)
[Mapping from provider fields/units/timezones/geometries to internal types and `dataClass` values per `docs/data/DATA_PROVENANCE_AND_FRESHNESS.md`.]

## 3. Authentication
[Mechanism (e.g., API key header, OAuth, IP allowlist, public unauthenticated feed) and secret-storage location — names only, no values.]

## 4. API Limits & Quotas
[Documented rate limits, daily/monthly quotas, payload size limits, and burst restrictions.]

## 5. Cost & Licensing Considerations
[Free/commercial tiers, written commercial-use rights, attribution requirements, caching/storage/redistribution restrictions, and billing owner.]

## 6. Failure Modes
[Timeouts, HTTP 429, HTTP 5xx, schema changes, empty/partial results, stale feeds, outage behaviour, and how errors map to internal error categories.]

## 7. Timeout & Retry Policy
[Request timeout, bounded exponential backoff with jitter, max retries, circuit breaker, and dead-letter handling.]

## 8. Caching Policy
[Whether provider terms permit caching, TTL per data class, cache-key design, and stale-data handling.]

## 9. Data Freshness
[Expected upstream update frequency, polling interval, and approved staleness threshold.]

## 10. Fallback Strategy
[Approved secondary provider or explicit `UNAVAILABLE` / degraded UI state. Note: never silently substitute simulated data as live.]

## 11. Privacy Implications
[Whether user coordinates, IP addresses, health data, or identifiers are sent to the provider, and the provider's retention/privacy terms.]

## 12. Security Implications
[Server-side key isolation, TLS verification, payload/XML/JSON validation, untrusted-data handling, and prompt-injection exposure.]

## 13. Testing Requirements
[Contract test fixtures (labelled synthetic or sanitized documented samples), error/timeout tests, stale-feed tests, and geospatial boundary tests.]

## 14. Monitoring & Observability Requirements
[Metrics to track: latency, error rate, quota consumption, last successful fetch, schema failure count, and alerting thresholds.]

## 15. Verification References
[Official documentation URLs, API specs, RTI/terms references, sandbox test evidence, and ADR links.]
