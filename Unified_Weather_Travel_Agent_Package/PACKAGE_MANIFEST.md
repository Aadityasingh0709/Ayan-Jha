# Package Manifest

This package intentionally keeps each project document separate.

## Original Package Files (`Unified_Weather_Travel_Agent_Package/`)

| Path | Description |
|---|---|
| `README.md` | Start-here guide, document order and authority rules |
| `AGENT_ONBOARDING_PROMPT.md` | Copy/paste prompt for the coding agent's first read-only audit |
| `PRD.md` | Unified product requirements document |
| `plan.md` | Build plan and anti-hallucination guardrails |
| `system_design.md` | Proposed logical system architecture |
| `system_architecture.png` | Architecture image referenced by `PRD.md` |
| `docs/discovery/IMPLEMENTATION_READINESS_REPORT.md` | Discovery/onboarding audit and MVP readiness assessment |
| `docs/taap-chetna/TAAP_CHETNA_CONTEXT.md` | Evidence-labelled existing Taap Chetna context |
| `docs/taap-chetna/TAAP_CHETNA_INTEGRATION_ASSESSMENT.md` | Integration recommendations and capability mapping |
| `docs/taap-chetna/TAAP_CHETNA_REPOSITORY_README.md` | Original Taap Chetna README supplied by the owner |
| `docs/taap-chetna/SOURCE_NOTE.md` | Source and inspection limitation note |
| `docs/decisions/README.md` | Decision-record pointer (see repository root `docs/decisions/`) |
| `docs/integrations/README.md` | Integrations pointer (see repository root `docs/integrations/`) |
| `docs/testing/README.md` | Testing pointer (see repository root `docs/testing/`) |

## Repository-Level Engineering Foundation (Repo Root)

| Path | Description |
|---|---|
| `../AGENTS.md` | Permanent coding-agent instructions |
| `../STATUS.md` | Current stage, risks, blockers and pending decisions |
| `../README.md` | Root repository overview and reading order |
| `../.gitignore` | Repository hygiene and secret-prevention rules |
| `../docs/decisions/README.md` | Authoritative ADR index and pending decision register |
| `../docs/decisions/ADR_TEMPLATE.md` | Reusable ADR template |
| `../docs/testing/TEST_STRATEGY.md` | Comprehensive test strategy & critical journey acceptance criteria |
| `../docs/security/SECURITY_AND_PRIVACY.md` | Security, RBAC, health/location privacy & AI prompt-injection policy |
| `../docs/data/DATA_PROVENANCE_AND_FRESHNESS.md` | Canonical data classes, metadata envelope & staleness rules |
| `../docs/integrations/README.md` | Candidate integrations investigation registry |
| `../docs/integrations/INTEGRATION_CONTRACT_TEMPLATE.md` | Reusable external provider contract template |
| `../docs/engineering/ENVIRONMENT_CONFIGURATION.md` | Environment & configuration policy |
| `../docs/engineering/CI_AND_RELEASE_STRATEGY.md` | Proposed CI pipeline, quality gates & branching strategy |
| `../docs/engineering/TEAM_WORK_BREAKDOWN.md` | 3-person strictly sequential Phase 0–6 execution plan |
| `../docs/engineering/TEAM_RESPONSIBILITIES.md` | Ownership boundaries & RACI matrix (FE / BE / ML) |
| `../docs/engineering/INTEGRATION_WORKFLOW.md` | FE ↔ Node.js BE ↔ Python FastAPI ML integration workflow |
| `../docs/engineering/PHASE_ACCEPTANCE_TEMPLATE.md` | Joint phase-gate acceptance sign-off template |

`PRD.md` is the Markdown version of the supplied PRD document. The original Word document is not duplicated in this Markdown-focused package.
