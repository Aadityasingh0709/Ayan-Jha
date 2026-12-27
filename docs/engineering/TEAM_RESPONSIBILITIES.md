# Team Responsibilities & Ownership

This project is executed by **exactly three primary owners** working strictly phase by phase as defined in [`TEAM_WORK_BREAKDOWN.md`](TEAM_WORK_BREAKDOWN.md).

---

## 1. Primary Owners

### 1. Frontend Developer (FE)
- **Owns:** All client/frontend implementation, navigation, UI/UX, responsive design, accessibility, client-side state, offline display, and API consumption **solely from the Node.js backend**.
- **Does NOT own:** Backend APIs, database schemas, external secret-bearing provider calls, ML training/serving, or calling the internal FastAPI ML service directly.
- **Key quality bar:** Every data-driven screen implements loading, empty, error, offline, stale-data, and permission-denied states, with clear provenance/freshness labels.

### 2. Backend Developer (BE)
- **Owns:** Node.js APIs, databases and migrations, external provider adapters (weather, geocoding, alerts, maps/routing, places, crowd when licensed), authentication, RBAC, application logic, background workers, caching/queues, infrastructure, observability, and **proxying requests to the Python FastAPI ML service**.
- **Does NOT own:** Client UI implementation or ML model development/evaluation.
- **Key quality bar:** Deterministic safety/alert/packing/heat logic, strict input validation, zero silent fallbacks, no leaked secrets/coordinates in logs, and explicit provenance metadata on every response.

### 3. ML Developer (ML) — *Project Owner for the ML Workstream*
- **Owns:** Python FastAPI ML service (`ml/`), data pipelines, feature engineering, model development, evaluation, reproducibility, model serving, internal ML API contract, ML integration specs with the backend, and AI/Shakti grounding evaluation.
- **Authority:** Holds project-owner authority over ML methodology, model retention/retirement recommendations, dataset validity, evaluation standards, and whether a problem warrants ML vs. transparent deterministic rules.
- **Key guardrails:**
  - Do **not** train a separate weather forecasting model without documented evidence it is needed and owner approval.
  - Do **not** present historical macro heat-health predictions as individual medical/health predictions.
  - Do **not** invent datasets, labels, or model metrics.
  - Start recommendations with transparent rules when adequate training data does not exist.

---

## 2. Responsibility Matrix (RACI)

`R` = Responsible | `A` = Accountable | `C` = Consulted | `I` = Informed

| Area | FE | BE | ML |
|---|---|---|---|
| UI/UX, client routing, accessibility & provenance badges | **R / A** | C | I |
| Node.js REST API, auth, RBAC & DB migrations | C | **R / A** | C |
| External weather/alert/maps/routing adapters | I | **R / A** | C |
| Deterministic heat-index / packing / activity rules | I | **R / A** | C |
| Python FastAPI ML service, pipelines & model serving | I | C | **R / A** |
| Backend ↔ ML contract & proxy integration | I | R | **A** (ML contract) |
| Shakti prompt/tool plumbing & rate limiting | C | **R / A** | C |
| Shakti grounding & anti-hallucination evaluation | I | C | **R / A** |
| Phase gate joint sign-off | **R** | **R** | **R** |

*(Product Owner remains final approver for product scope, ADRs, licensing, clinical sign-off, and phase progression.)*
