# Unified Weather + Travel Platform — Agent Documentation Pack

This folder contains the project documentation as **separate files**. Do not merge them into one document or treat every statement as an approved implementation decision.

## Start here

1. Read `AGENT_ONBOARDING_PROMPT.md` and follow its read-only audit instruction.
2. Read `PRD.md` to understand the product goals, scope, requirements, journeys and acceptance criteria.
3. Read `docs/taap-chetna/TAAP_CHETNA_CONTEXT.md` to understand the existing Taap Chetna product and the evidence limits of the repository review.
4. Read `docs/taap-chetna/TAAP_CHETNA_REPOSITORY_README.md` as the original product README supplied by the project owner.
5. Read `docs/taap-chetna/TAAP_CHETNA_INTEGRATION_ASSESSMENT.md` for proposed retain/adapt/build decisions. These are recommendations, not permission to modify code.
6. Read `system_design.md` for the proposed logical architecture and open design decisions.
7. Read `plan.md` for implementation sequence, anti-hallucination rules and completion-report requirements.

## Document roles

| File | Authority / purpose |
|---|---|
| `PRD.md` | Product requirements and product scope baseline. Draft; open decisions remain open. |
| `plan.md` | Coding-agent operating rules, build sequence and evidence requirements. |
| `system_design.md` | Proposed logical architecture; not a final stack/vendor approval. |
| `TAAP_CHETNA_CONTEXT.md` | Evidence-labelled description of the existing product, based on the supplied README and targeted source inspection. |
| `TAAP_CHETNA_REPOSITORY_README.md` | Original README supplied by the owner; descriptive source material, not proof that every described feature works. |
| `TAAP_CHETNA_INTEGRATION_ASSESSMENT.md` | Evidence-based integration recommendations; requires owner review and approval. |

## Source-of-truth and conflict handling

- Follow applicable safety, privacy, security and legal requirements first.
- Follow the latest explicit product-owner decision for the task, and record material decisions in `docs/decisions/`.
- Use the PRD for approved product scope, while treating its assumptions and open questions as unresolved.
- Use `plan.md` for implementation discipline and anti-hallucination rules.
- Use `system_design.md` as a proposed architecture, not as evidence of what is already implemented.
- Use the actual checked-out repository, tests and provider documentation to establish current implementation and integration facts.
- Treat the Taap Chetna context and integration assessment as dated evidence/recommendations. Re-verify against the current local checkout before coding.
- If sources conflict or evidence is missing, report the conflict. Do not silently guess or turn a candidate into an approved decision.

## Mandatory first task

The first task is a **read-only repository and integration audit**. Do not edit, delete, migrate or scaffold application code until the agent has:

1. Recorded the current branch, commit SHA and working-tree status.
2. Compared the local checkout with the Taap Chetna context snapshot.
3. Identified implemented, partial, missing and unverified capabilities with file/test evidence.
4. Reviewed the proposed system design against the actual repository.
5. Produced an integration-readiness report and a list of decisions requiring owner approval.

See `AGENT_ONBOARDING_PROMPT.md` for the exact prompt to give the coding agent.

## Suggested repository placement

Copy the contents of this package into the root of the development repository, preserving the paths shown here. If the target repository already has a `README.md`, merge the documentation-pack instructions into it or save this file as `AGENT_DOCS_README.md`; do not overwrite an existing project README without approval.

## Supporting folders

- `docs/discovery/` — discovery and implementation-readiness reports (including `IMPLEMENTATION_READINESS_REPORT.md`).
- `docs/decisions/` — approved product and architecture decision records.
- `docs/integrations/` — verified provider contracts, field mappings, terms and limitations.
- `docs/testing/` — test strategy, fixtures and evidence from verification.
- `docs/assets/` — *(not yet created)* reserved for future diagrams and other documentation assets. The PRD's current diagram is kept at the package root as `system_architecture.png` because that is the relative path used in `PRD.md`.
