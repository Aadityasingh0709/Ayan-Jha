# Unified Weather + Travel Platform — Repository Overview

This repository currently hosts the **documentation and discovery package** for combining **Taap Chetna** (existing heat-health platform) and **Weatherise** (proposed everyday weather and travel companion) into one unified platform.

> **Current status:** Documentation & discovery only — **no application source code is present in this repository.** See [IMPLEMENTATION_READINESS_REPORT.md](Unified_Weather_Travel_Agent_Package/docs/discovery/IMPLEMENTATION_READINESS_REPORT.md) for current readiness blockers before implementation begins.

## Repository layout

- `README.md` — this repository entry point.
- `Unified_Weather_Travel_Agent_Package/` — complete agent documentation pack:
  - [Package README](Unified_Weather_Travel_Agent_Package/README.md) — authority rules, conflict handling and reading order.
  - [PACKAGE_MANIFEST.md](Unified_Weather_Travel_Agent_Package/PACKAGE_MANIFEST.md) — index of all files in the package.
  - [AGENT_ONBOARDING_PROMPT.md](Unified_Weather_Travel_Agent_Package/AGENT_ONBOARDING_PROMPT.md) — mandatory read-only audit prompt for coding agents.
  - [PRD.md](Unified_Weather_Travel_Agent_Package/PRD.md) — Draft v1.0 Product Requirements Document.
  - [system_design.md](Unified_Weather_Travel_Agent_Package/system_design.md) — proposed logical system architecture (draft; not final stack/vendor approval).
  - [system_architecture.png](Unified_Weather_Travel_Agent_Package/system_architecture.png) — logical architecture diagram referenced by `PRD.md`.
  - [plan.md](Unified_Weather_Travel_Agent_Package/plan.md) — build plan, anti-hallucination rules and Definition of Done.
  - `docs/discovery/` — [IMPLEMENTATION_READINESS_REPORT.md](Unified_Weather_Travel_Agent_Package/docs/discovery/IMPLEMENTATION_READINESS_REPORT.md).
  - `docs/taap-chetna/` — evidence-labelled snapshot and integration assessment of the external `taap-chetna` repository:
    - [SOURCE_NOTE.md](Unified_Weather_Travel_Agent_Package/docs/taap-chetna/SOURCE_NOTE.md)
    - [TAAP_CHETNA_CONTEXT.md](Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_CONTEXT.md)
    - [TAAP_CHETNA_INTEGRATION_ASSESSMENT.md](Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_INTEGRATION_ASSESSMENT.md)
    - [TAAP_CHETNA_REPOSITORY_README.md](Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_REPOSITORY_README.md)
  - `docs/decisions/` — [decision-record guidance](Unified_Weather_Travel_Agent_Package/docs/decisions/README.md) (no ADRs recorded yet).
  - `docs/integrations/` — [provider-contract guidance](Unified_Weather_Travel_Agent_Package/docs/integrations/README.md) (no verified contracts yet).
  - `docs/testing/` — [testing-evidence guidance](Unified_Weather_Travel_Agent_Package/docs/testing/README.md) (no test reports yet).

## Start here

Follow the reading order in [Unified_Weather_Travel_Agent_Package/README.md](Unified_Weather_Travel_Agent_Package/README.md):

1. [AGENT_ONBOARDING_PROMPT.md](Unified_Weather_Travel_Agent_Package/AGENT_ONBOARDING_PROMPT.md)
2. [PRD.md](Unified_Weather_Travel_Agent_Package/PRD.md)
3. [TAAP_CHETNA_CONTEXT.md](Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_CONTEXT.md)
4. [TAAP_CHETNA_REPOSITORY_README.md](Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_REPOSITORY_README.md)
5. [TAAP_CHETNA_INTEGRATION_ASSESSMENT.md](Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_INTEGRATION_ASSESSMENT.md)
6. [system_design.md](Unified_Weather_Travel_Agent_Package/system_design.md)
7. [plan.md](Unified_Weather_Travel_Agent_Package/plan.md)

## Mandatory first step before coding

Do not edit, delete, migrate or scaffold application code until the read-only audit and owner-decision gates in [AGENT_ONBOARDING_PROMPT.md](Unified_Weather_Travel_Agent_Package/AGENT_ONBOARDING_PROMPT.md) and [IMPLEMENTATION_READINESS_REPORT.md](Unified_Weather_Travel_Agent_Package/docs/discovery/IMPLEMENTATION_READINESS_REPORT.md) are resolved.
