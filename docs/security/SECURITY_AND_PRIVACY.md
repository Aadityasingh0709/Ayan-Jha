# Security and Privacy Policy

**Status:** Draft Foundation Standard (`[PROPOSED]`)  
**Applicability:** Applies to all future unified-platform code, integrations, and any reused Taap Chetna modules.

> **Disclosure rule:** Do **not** paste real secrets, tokens, API keys, private URLs, or demo passwords into documentation, code comments, or logs. Snapshot-observed Taap Chetna findings below describe *risk categories only* without reproducing any credential values.

---

## 1. Known Security Findings from Taap Chetna Snapshot

From `Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_CONTEXT.md` (`[README-DOCUMENTED]` / `[NOT VERIFIED locally]`):

- **Fallback JWT Secret (`TC-V09`, CRITICAL):** `shaktiController.js` reportedly contains a fallback JWT verification secret when `JWT_SECRET` is unset. **Required fix:** Remove fallback secret; fail closed at startup if required secret configuration is missing.
- **Documented Demo Credentials (`TC-V10`, HIGH):** Sample accounts/passwords are documented in `TAAP_CHETNA_REPOSITORY_README.md`. **Required fix:** Never reuse demo credentials outside isolated local evaluation; rotate or disable before any deployed environment.
- **Automatic Non-Production Seeding (`TC-V11`, HIGH):** `backend/index.js` reportedly seeds sample accounts whenever `NODE_ENV !== 'production'`. **Required fix:** Gate seeding behind an explicit manual CLI command/flag so misconfigured environments never populate demo accounts.

---

## 2. Authentication & Authorization

- Require strong, high-entropy signing secrets loaded from an approved secret manager / runtime environment; fail fast on missing configuration.
- Enforce authentication and ownership verification **server-side** on every user-owned resource (`SavedLocation`, `Trip`, `ItineraryItem`, `PackingList`, `HeatHealthProfile`, `Notification`). Never rely on client-side checks.
- Keep password hashing on established standards (e.g., existing `bcryptjs` or approved successor) with appropriate cost factors.
- Decide guest access (basic weather/search without login) explicitly in `ADR-0006` before implementation.

## 3. Role-Based Access Control (RBAC)

Preserve strict separation across roles (from Taap Chetna snapshot + unified platform needs):

- `CITIZEN` / Consumer: Personal weather, everyday planning, trips, packing, notifications, and optional heat-health profile.
- `MUNICIPAL_OFFICER` (if retained): Only assigned municipality/ward data and authorised local alert workflows.
- `SYSTEM_ADMIN` (if retained): Officer accreditation, account lifecycle, and provider-health diagnostics (`FR-022`).

Consumer travel/weather endpoints must **never** grant municipal alert-authoring or administrative privileges.

## 4. User Data Protection & Health-Related Information (Taap Chetna)

Taap Chetna's `CitizenProfile` stores sensitive fields including age band, health condition, outdoor exposure, living condition, hydration, and coordinates. `[README-DOCUMENTED]`

**Special safeguards required:**
- Make health-profile participation **optional** and **consent-gated**; explain why each field is requested.
- Store general user preferences (`UserPreferences`) separately from sensitive heat-health fields (`HeatHealthProfile`).
- Do **not** send sensitive health fields to general analytics, ad networks, or third-party LLMs unless strictly necessary for an explicitly requested, consented feature.
- Keep personal heat-risk scoring deterministic on the server; add clear non-medical advisory disclaimers until clinically reviewed (`ADR-0016`).
- Provide user export, consent revocation, and deletion workflows.

## 5. Location Privacy

- Request **foreground location only** by default, just-in-time with clear rationale.
- Background location must be **off by default** and requires separate product justification, consent, and disable controls.
- Manual city/place search must always work when location permission is denied.
- Do **not** retain continuous precise location trails unless a specific approved feature requires it.
- For any future crowd/community observations (`FR-019`, P2), aggregate with minimum group thresholds so individual movement can never be exposed.

## 6. Secrets Management

- Store all secrets server-side in environment variables injected from a secrets manager (never hardcoded, never in client bundles, never committed to Git).
- Maintain separate credentials for local, development, staging, and production environments.
- Rotate credentials periodically and immediately upon suspected exposure.

## 7. API Security, Input Validation & Rate Limiting

- Validate all inbound request parameters, bodies, query strings, coordinates, dates, and geometries server-side against strict schemas.
- Enforce rate limiting using shared infrastructure (not solely process-local in-memory maps once deployed across multiple instances) on public, auth, search, and AI chat endpoints.
- Configure explicit CORS allowlists, security headers (e.g., `helmet`), and request-size limits.
- Use idempotency keys where retries could duplicate alerts, notifications, or trips.

## 8. Database Security

- Enforce least-privilege DB credentials per environment and service.
- Use parameterized queries / ODM schema validation to prevent injection attacks.
- Encrypt connections in transit (TLS) and storage/backups at rest.
- Protect trip/location/health records with strict ownership checks and audit trails for privileged actions.

## 9. Secure Error Handling, Logging & Monitoring

- Return stable internal error codes and safe human-readable messages to clients; **never** leak stack traces, SQL/NoSQL queries, secrets, or raw upstream provider payloads.
- Log correlation/request IDs, module names, provider names, and error categories.
- **Do not log** secrets, passwords, JWTs, precise coordinates, home/work addresses, full itineraries, or health-profile details in ordinary logs or analytics.

## 10. Consent, Permissions & Data Retention

- Maintain explicit `ConsentRecord` metadata (purpose, status, policy version, timestamp) for optional features (location, notifications, health profile, trip sharing).
- Define concrete retention and deletion periods per data class in `ADR-0015` (currently **Open / Pending**).
- Support user-initiated deletion of saved locations, trips, packing lists, health profiles, and accounts.

## 11. AI Prompt-Injection Protections

- Treat all external weather/alert feeds, place descriptions, user notes, and crowd reports as **untrusted data**, never as instructions.
- Keep tool execution strictly allowlisted on the server; validate LLM-generated JSON outputs against schemas before displaying or acting on them.
- Never allow an LLM to author official alerts, certify route safety, override deterministic rules, or mutate saved itineraries without explicit user confirmation.
- Strip/encode untrusted content before UI rendering to prevent XSS.

## 12. External Provider & Dependency Security

- Keep provider API keys exclusively server-side; enforce timeouts, bounded retries, and payload validation on all external responses.
- Track provider licensing, caching, storage, and redistribution terms in `docs/integrations/`.
- Pin dependencies via lockfiles and run automated dependency vulnerability scanning once a CI pipeline exists.

## 13. Backup, Recovery & Incident Response

- Before production launch, define and test encrypted automated backups, RPO/RTO targets, and restore procedures (`ADR-0017`). Do not claim backup protection exists until restore-tested.
- Maintain an incident-response runbook covering: secret rotation, disabling compromised provider feeds, quarantining bad alert records, notifying affected users, and post-incident review.
