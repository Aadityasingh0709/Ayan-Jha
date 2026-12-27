# Environment Configuration Policy

**Status:** Draft Foundation Policy (`[PROPOSED]`)  
**Why there is no `.env.example` in this repository yet:** This repository currently holds documentation and engineering standards only — there is no executable application code or approved runtime stack here. `[CODE-OBSERVED]` Creating an `.env.example` with invented variable names would violate project anti-hallucination rules (`AGENTS.md` Section 4).

---

## 1. Snapshot-Observed Variables in Taap Chetna (Not Locally Verified)

Only the following environment variable names were explicitly referenced in the dated snapshot (`Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_CONTEXT.md`):

| Variable | Evidence | Note |
|---|---|---|
| `JWT_SECRET` | `[README-DOCUMENTED]` (`auth.js`, `shaktiController.js`) | Required signing secret; `TC-V09` notes a fallback secret in `shaktiController.js` must be removed. |
| `NODE_ENV` | `[README-DOCUMENTED]` (`backend/index.js`) | Used to gate auto-seeding (`TC-V11`); seeding must be changed to an explicit manual flag/command. |
| `AI_PROVIDER` | `[README-DOCUMENTED]` (`aiProvider.js`) | Selects `ollama` vs `groq` dispatcher (`TC-V08`). |
| `GROQ_MODEL` | `[README-DOCUMENTED]` (`aiProvider.js`) | Overrides default Groq model (`qwen/qwen3.8-27b` in snapshot vs. Llama 3.3 70B in README, `TC-V07`). |

Other variables used by Taap Chetna (e.g., MongoDB connection URI, server ports, Ollama host, Groq API key) were **not** inspected locally and are therefore `[NOT VERIFIED]`. Do **not** guess their exact names until `taap-chetna` is checked out and `backend/.env.example` is inspected directly.

---

## 2. Configuration Decisions Required Before Creating `.env.example`

Once `ADR-0001`–`ADR-0005` and provider contracts (`docs/integrations/`) are approved, define and document:

1. **Runtime & server:** Host, port, environment name, CORS origin allowlist, log level.
2. **Database & cache/queue:** Connection strings, TLS options, pool sizes (MongoDB vs. PostgreSQL+PostGIS; Redis/queue if adopted).
3. **Authentication & security:** JWT/session secrets, token TTLs, rate-limit parameters, encryption keys.
4. **Approved external providers:** Base URLs, credentials, timeouts, polling intervals, and freshness thresholds for selected weather, alert, geocoding, maps/routing, places, crowd, notification, and LLM providers.
5. **Feature flags & pilot scope:** Pilot geography bounds, municipal module enablement, simulation/mock isolation flag (must never be enabled in production).

---

## 3. Mandatory Rules for Future Configuration

- **Fail fast on startup:** Validate required environment variables with a schema validator at startup; refuse to boot if security-critical values (like signing secrets) are missing.
- **No insecure defaults:** Never fall back to hardcoded secrets, default passwords, or live-looking mock weather data.
- **Server-side only:** Never expose private provider keys in frontend/mobile bundles (`VITE_*`, `EXPO_PUBLIC_*`, etc.).
- **Separate environments:** Use distinct credentials and databases for local, dev, staging, and production.
- **Never commit real `.env` files:** Only commit `.env.example` containing safe placeholders once the executable stack is in place.
