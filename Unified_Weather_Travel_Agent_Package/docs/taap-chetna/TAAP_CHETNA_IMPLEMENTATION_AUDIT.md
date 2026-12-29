# Taap Chetna — Local Implementation Audit

**Audit Date:** 29 December 2026  
**Repository Audited:** `https://github.com/Aadityasingh0709/taap-chetna` (read-only clone at `c:\Users\HP\Downloads\taap-chetna-audit`)  
**Branch:** `main`  
**Commit SHA:** `6c8ffdb23b0d9843d6e2112d0d6ac98112d1e00a`  
**Working Tree:** Clean (unmodified)  
**Execution Status:** Read-only code inspection only — **no dependencies installed, no servers started, no tests executed** (`[NOT VERIFIED]` at runtime).

---

## 1. Repository Structure & Manifests (`[CODE-OBSERVED]`)

- **Top-level:** `.github`, `.gitignore`, `.nvmrc`, `.vscode`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `LICENSE`, `ML_REPORT.md`, `README.md`, `SECURITY.md`, `backend/`, `frontend/`, `ml/`, `package.json`, `package-lock.json`, `start-all.bat`, `heatstroke_mortality_state_year_2001_2014.csv`, `state_year_heat_health_training_dataset.csv`.
- **Root scripts (`package.json`):** `dev` / `start` (`concurrently` running backend, frontend, and `uvicorn ml.serve:app --host 127.0.0.1 --port 5001 --reload`), `install-all`, `ml:train`, `ml:serve`.
- **Backend (`backend/package.json`):** `start` (`node index.js`), `dev` (`nodemon index.js`), `seed` (`node config/seed.js`), `test` (`echo "Error: no test specified" && exit 1`).
- **Backend scripts (`backend/scripts/`):** `run_shakti_live_tests.js`, `verify-all-questions.js`, `verify-groq.js`, `verify-tools.js`, `verify_shakti_fixes.js`.
- **Frontend (`frontend/package.json`):** `dev` (`vite`), `build` (`vite build`), `lint` (`oxlint`), `preview` (`vite preview`).
- **Backend Models (`backend/models/`):** **9** models observed: `Alert.js`, `Authority.js`, `AuthorityRequest.js`, `CitizenProfile.js`, `Municipality.js`, `TravelPlan.js`, `User.js`, `Ward.js`, `WeatherSnapshot.js` (note: `TAAP_CHETNA_CONTEXT.md` previously listed only 5).
- **Backend `.env.example` variable names:** `PORT`, `MONGO_URI`, `JWT_SECRET`, `JWT_EXPIRES_IN`, `ML_SERVICE_URL`, `NODE_ENV`, `AI_PROVIDER`, `OLLAMA_BASE_URL`, `OLLAMA_MODEL`, `GROQ_API_KEY`, `GROQ_MODEL`.

---

## 2. Verification of `TC-V01` through `TC-V16` (`[CODE-OBSERVED]`)

| ID | Snapshot Claim | Live Code Verification (`[CODE-OBSERVED]`) | Status |
|---|---|---|---|
| **TC-V01** | Silent Kolkata fallback in `weatherService.js` | **Confirmed:** `weatherService.js` L292–293 sets `let lat = 22.57; let lon = 88.36;`. | **Confirmed Defect** |
| **TC-V02** | Outage path returns `getSimulatedWeather()` | **Confirmed:** `weatherService.js` L279 calls `getSimulatedWeather(locationName, lat, lon, targetDate)`. | **Confirmed** |
| **TC-V03** | Out-of-range dates return `isLive: true` | **Confirmed:** `weatherService.js` L250 sets `isLive: true`. | **Confirmed Defect** |
| **TC-V04** | Ward values use heuristic `treeCanopy`/index offsets | **Confirmed:** `authorityController.js` L48 & L104 compute `parseFloat(obj.treeCanopy) \|\| (idx % 2 === 0 ? 4 : 14)`. | **Confirmed** |
| **TC-V05** | Citizen risk uses defaults (`32`, `65`) | **Confirmed:** `citizenController.js` L46–47 defaults `temperature = 32, humidity = 65`. | **Confirmed Defect** |
| **TC-V06** | Single `healthCondition` vs. 8 comorbidities | **Confirmed:** `citizenController.js` L51, L83–86 accepts single `healthCondition` with 4 branch groups. | **Confirmed Mismatch** |
| **TC-V07** | Groq default model `qwen/qwen3.8-27b` vs. README Llama 3.3 70B | **Confirmed:** `aiProvider.js` L16 sets `DEFAULT_GROQ_MODEL = 'qwen/qwen3.8-27b'`. | **Confirmed Mismatch** |
| **TC-V08** | No automatic Ollama → Groq failover | **Confirmed:** `aiProvider.js` L24, L74–80 routes strictly by `AI_PROVIDER` (`'ollama'` default); Ollama failure throws/returns error (L293–322). | **Confirmed** |
| **TC-V09** | Fallback JWT secret in `shaktiController.js` | **Confirmed:** `shaktiController.js` L138 uses `process.env.JWT_SECRET \|\| ...` fallback string. | **Confirmed Security Risk** |
| **TC-V10** | Demo credentials documented | **Confirmed:** `README.md` / `config/seed.js` contain sample accounts. | **Confirmed Risk** |
| **TC-V11** | Auto-seeding when `NODE_ENV !== 'production'` | **Confirmed:** `backend/index.js` L23–26 runs `seedData()` whenever `NODE_ENV !== 'production'` or `SEED_ON_START === 'true'`. | **Confirmed Risk** |
| **TC-V12** | `/api/weather/search` uses `q` vs. README `query` | **Confirmed:** `weatherController.js` L7 reads `req.query.q \|\| ''`. | **Confirmed Mismatch** |
| **TC-V13** | Macro ML hardcoded year `2024` | **Confirmed:** `authorityController.js` L69, L199 and `heatBurdenService.js` L57 default/pass `2024`. | **Confirmed** |
| **TC-V14** | `heatBurdenService.js` reads `weatherData.temp` | **Confirmed:** `heatBurdenService.js` L67 checks `if (weatherData.temp)`. | **Confirmed Bug** |
| **TC-V15** | `travelController.js` ignores `travelMode`/`durationHours` in comparison | **Confirmed:** `travelController.js` L10 calls `compareLocations(fromLocation, toLocation, fromCoords, toCoords, travelDate)` without `travelMode` or `durationHours`. | **Confirmed** |
| **TC-V16** | `whatIfController.js` ignores `durationHours` in slot ranking | **Confirmed:** `whatIfController.js` L11 calls `evaluateTimeSlots(loc, slotHours, coords, date)` without `durationHours`. | **Confirmed** |

---

## 3. Integration & Reuse Recommendations (Aligned with Proposed `ADR-0001`–`ADR-0012`)

- **Retain & Remediate before porting to `Ayan-Jha`:**
  - `weatherService.js` Heat Index / wet-bulb calculations and Open-Meteo adapter pattern (fix `TC-V01`, `TC-V02`, `TC-V03`, `TC-V12` first).
  - `citizenController.js` risk calculation structure (remove `32`/`65` defaults `TC-V05`, add clinical disclaimer).
  - `whatIfController.js` and `travelController.js` thermal comparison (fix `TC-V15`/`TC-V16` semantics; keep clearly scoped as thermal comparison, never routing).
- **Retire / Do Not Port for Shakti (`ADR-0009`):**
  - `aiProvider.js` Ollama/Groq LLM integration — replaced in `Ayan-Jha` by traditional ML, lightweight NLP, BM25, and deterministic rules (`ml/phase_plan.md`).
- **Defer from Consumer MVP (`ADR-0008`):**
  - `authorityController.js`, `adminController.js`, `heatBurdenService.js`, and `ml/` macro XGBoost service remain in `taap-chetna` and are deferred from the consumer MVP.
- **Add Automated Tests (`[NOT VERIFIED]`):**
  - `backend/package.json` currently has no real `test` script; unit, API, and safety-regression tests must be written when porting modules into `Ayan-Jha`.
