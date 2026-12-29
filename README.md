# Unified Weather & Travel Platform (Taap Chetna + Weatherise)

This repository is the **documentation and engineering foundation** for combining the existing **Taap Chetna** heat-health intelligence platform (`https://github.com/Aadityasingh0709/taap-chetna`) with the proposed **Weatherise** everyday weather, activity-planning, and travel-planning vision.

> **Current stage:** Phase 0 — Documentation & Engineering Foundation (`BLOCKED` on local Taap Chetna checkout and unresolved stack/provider decisions). **No executable application source code exists in this repository yet.** `[CODE-OBSERVED]`  
> See **[`STATUS.md`](STATUS.md)** for live project status and blockers, and **[`IMPLEMENTATION_READINESS_REPORT.md`](Unified_Weather_Travel_Agent_Package/docs/discovery/IMPLEMENTATION_READINESS_REPORT.md)** for the discovery audit.

---

## Implemented vs. Planned

| Domain | Status | Notes |
|---|---|---|
| **Taap Chetna** (heat-health, What-If, thermal transition, Shakti, municipal/ML) | Exists externally — `[NOT VERIFIED locally]` | Hosted at `https://github.com/Aadityasingh0709/taap-chetna`. Documented via dated snapshot (`26 Dec 2026`); **not** checked out or executed here. |
| **Unified engineering foundation** (`AGENTS.md`, `STATUS.md`, `docs/`, `.gitignore`) | `COMPLETED` | Repository standards, templates, policies, and readiness audit. |
| **Weatherise** (everyday planner, trips, itineraries, packing, official alert ingestion, routing, disruptions, crowd insights) | `NOT STARTED` / `[PROPOSED]` | Product requirements defined in `PRD.md`; implementation has **not** started. |

> **Important boundary:** Taap Chetna's travel thermal transition analyser (`/api/travel/check`) is a heat acclimatisation comparison between two locations — **not** a trip planner, navigation engine, road-closure verifier, or dynamic rerouter. `[README-DOCUMENTED]`

---

## How Future Coding Agents Should Start

1. Read **[`AGENTS.md`](AGENTS.md)** first — it is the permanent instruction manual for this repository.
2. Check **[`STATUS.md`](STATUS.md)** for current blockers, risks, and pending decisions.
3. Follow the reading order below before proposing or making any change.
4. Do not edit, delete, migrate, or scaffold application code until the audit and owner-decision gates in [`AGENT_ONBOARDING_PROMPT.md`](Unified_Weather_Travel_Agent_Package/AGENT_ONBOARDING_PROMPT.md) and [`IMPLEMENTATION_READINESS_REPORT.md`](Unified_Weather_Travel_Agent_Package/docs/discovery/IMPLEMENTATION_READINESS_REPORT.md) are resolved.
5. Never commit directly to `main`, never invent APIs/env vars/capabilities, and never mark a feature complete without executed tests.

---

## Documentation Reading Order

### 1. Repository Control & Status
1. [`AGENTS.md`](AGENTS.md) — Permanent coding-agent rules, evidence standards, and hard prohibitions
2. [`STATUS.md`](STATUS.md) — Current stage, risks, blockers, and pending decisions

### 2. Product, Architecture & Existing Context (`Unified_Weather_Travel_Agent_Package/`)
3. [`Unified_Weather_Travel_Agent_Package/README.md`](Unified_Weather_Travel_Agent_Package/README.md) — Package authority rules and conflict handling
4. [`Unified_Weather_Travel_Agent_Package/AGENT_ONBOARDING_PROMPT.md`](Unified_Weather_Travel_Agent_Package/AGENT_ONBOARDING_PROMPT.md) — Mandatory read-only audit prompt
5. [`Unified_Weather_Travel_Agent_Package/PRD.md`](Unified_Weather_Travel_Agent_Package/PRD.md) — Product requirements (`FR-001`–`FR-022`) and acceptance criteria
6. [`Unified_Weather_Travel_Agent_Package/plan.md`](Unified_Weather_Travel_Agent_Package/plan.md) — Phased build plan and LLM guardrails
7. [`Unified_Weather_Travel_Agent_Package/system_design.md`](Unified_Weather_Travel_Agent_Package/system_design.md) — Proposed logical architecture (not yet approved as final stack)
8. [`Unified_Weather_Travel_Agent_Package/system_architecture.png`](Unified_Weather_Travel_Agent_Package/system_architecture.png) — Logical architecture diagram referenced by `PRD.md`
9. [`Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_CONTEXT.md`](Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_CONTEXT.md) — Snapshot-based Taap Chetna context and risks (`TC-V01`–`TC-V16`)
10. [`Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_INTEGRATION_ASSESSMENT.md`](Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_INTEGRATION_ASSESSMENT.md) — Retain/adapt/build recommendations
11. [`Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_REPOSITORY_README.md`](Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_REPOSITORY_README.md) — Original Taap Chetna README (reference only)
12. [`Unified_Weather_Travel_Agent_Package/docs/taap-chetna/SOURCE_NOTE.md`](Unified_Weather_Travel_Agent_Package/docs/taap-chetna/SOURCE_NOTE.md) — Snapshot inspection limits
13. [`Unified_Weather_Travel_Agent_Package/docs/discovery/IMPLEMENTATION_READINESS_REPORT.md`](Unified_Weather_Travel_Agent_Package/docs/discovery/IMPLEMENTATION_READINESS_REPORT.md) — Workspace audit & readiness report
14. [`Unified_Weather_Travel_Agent_Package/PACKAGE_MANIFEST.md`](Unified_Weather_Travel_Agent_Package/PACKAGE_MANIFEST.md) — Package file index

### 3. Engineering Foundation Standards (`docs/`)
- **Decisions:** [`docs/decisions/README.md`](docs/decisions/README.md) & [`docs/decisions/ADR_TEMPLATE.md`](docs/decisions/ADR_TEMPLATE.md) — Pending decision register & ADR format
- **Data Provenance:** [`docs/data/DATA_PROVENANCE_AND_FRESHNESS.md`](docs/data/DATA_PROVENANCE_AND_FRESHNESS.md) — Data classifications, metadata envelope & staleness rules
- **Security & Privacy:** [`docs/security/SECURITY_AND_PRIVACY.md`](docs/security/SECURITY_AND_PRIVACY.md) — RBAC, health/location data protection, secrets & AI prompt-injection rules
- **Testing:** [`docs/testing/TEST_STRATEGY.md`](docs/testing/TEST_STRATEGY.md) — Test layers, safety regression & journey acceptance criteria
- **Integrations:** [`docs/integrations/README.md`](docs/integrations/README.md) & [`docs/integrations/INTEGRATION_CONTRACT_TEMPLATE.md`](docs/integrations/INTEGRATION_CONTRACT_TEMPLATE.md) — Candidate provider list & contract template
- **Environment Config:** [`docs/engineering/ENVIRONMENT_CONFIGURATION.md`](docs/engineering/ENVIRONMENT_CONFIGURATION.md) — Configuration policy (no `.env.example` until stack exists)
- **CI & Release:** [`docs/engineering/CI_AND_RELEASE_STRATEGY.md`](docs/engineering/CI_AND_RELEASE_STRATEGY.md) — Proposed CI pipeline, quality gates & branching strategy
- **ML Workspace (Shakti):** [`ml/README.md`](ml/README.md), [`ml/phase_plan.md`](ml/phase_plan.md), [`ml/execution.md`](ml/execution.md), [`ml/phase_verification.md`](ml/phase_verification.md) — Domain-specific NLP/ML workspace (documentation only; not started)
- **Team Execution Plan (3-Person, Phase-Wise):**
  - [`docs/engineering/TEAM_WORK_BREAKDOWN.md`](docs/engineering/TEAM_WORK_BREAKDOWN.md) — Strictly sequential Phase 0–6 assignments (FE / BE / ML)
  - [`docs/engineering/TEAM_RESPONSIBILITIES.md`](docs/engineering/TEAM_RESPONSIBILITIES.md) — Ownership boundaries & RACI matrix
  - [`docs/engineering/INTEGRATION_WORKFLOW.md`](docs/engineering/INTEGRATION_WORKFLOW.md) — Frontend ↔ Node.js Backend ↔ Python FastAPI ML integration rules
  - [`docs/engineering/PHASE_ACCEPTANCE_TEMPLATE.md`](docs/engineering/PHASE_ACCEPTANCE_TEMPLATE.md) — Joint phase-gate sign-off template

---

## Repository Structure

This repository currently preserves `Unified_Weather_Travel_Agent_Package/` as supplied, alongside root-level engineering foundation documents. Application directories (`frontend/`, `backend/`, `ml/`) are **not** created yet and should only be added once `ADR-0001` (repository strategy) and `ADR-0002`–`ADR-0004` (stack/database) are approved.

```text
.
├── AGENTS.md
├── README.md
├── STATUS.md
├── .gitignore
├── docs/
│   ├── data/DATA_PROVENANCE_AND_FRESHNESS.md
│   ├── decisions/
│   │   ├── README.md
│   │   └── ADR_TEMPLATE.md
│   ├── engineering/
│   │   ├── CI_AND_RELEASE_STRATEGY.md
│   │   ├── ENVIRONMENT_CONFIGURATION.md
│   │   ├── INTEGRATION_WORKFLOW.md
│   │   ├── PHASE_ACCEPTANCE_TEMPLATE.md
│   │   ├── TEAM_RESPONSIBILITIES.md
│   │   └── TEAM_WORK_BREAKDOWN.md
│   ├── integrations/
│   │   ├── README.md
│   │   └── INTEGRATION_CONTRACT_TEMPLATE.md
│   ├── security/SECURITY_AND_PRIVACY.md
│   └── testing/TEST_STRATEGY.md
└── Unified_Weather_Travel_Agent_Package/   # Supplied documentation pack & discovery report
```
