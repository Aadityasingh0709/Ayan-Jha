# Coding Agent — Project Onboarding Prompt

You are joining the development of the unified Taap Chetna + Weatherise platform.

Before doing any implementation work, read the documentation in this repository in the order below:

1. `README.md`
2. `PRD.md`
3. `docs/taap-chetna/TAAP_CHETNA_CONTEXT.md`
4. `docs/taap-chetna/TAAP_CHETNA_REPOSITORY_README.md`
5. `docs/taap-chetna/TAAP_CHETNA_INTEGRATION_ASSESSMENT.md`
6. `system_design.md`
7. `plan.md`

## Your first assignment: READ-ONLY AUDIT

Do not modify application code, database schemas, dependencies, configuration or deployment files during this assignment.

Inspect the actual repository and report:

- Current branch, commit SHA and working-tree status.
- Actual frontend, backend, database, ML and deployment structure.
- Existing implemented, partially implemented, missing and unverified features.
- Differences between the actual repository and the Taap Chetna context document.
- Differences between the proposed system design and the actual codebase.
- Existing tests and which checks can be run safely.
- Existing APIs, provider adapters, data models and environment variables, citing exact file paths.
- Security, privacy, data provenance and safety-critical risks.
- Which Taap Chetna capabilities can be reused, adapted, isolated or should not be reused without validation.
- Missing decisions and information that require product-owner approval.

Create `docs/taap-chetna/TAAP_CHETNA_IMPLEMENTATION_AUDIT.md` with evidence for every material finding. Distinguish `[CODE-OBSERVED]`, `[TEST-VERIFIED]`, `[DOCUMENTED]`, `[INFERENCE]` and `[NOT VERIFIED]` claims. Do not claim tests pass unless you ran them and captured their actual outcome.

## Hard constraints

- Do not invent features, APIs, endpoints, provider response fields, credentials, environment variables, database fields or data sources.
- Do not claim that the existing Taap Chetna travel thermal-transition analyser is a full itinerary planner, navigation system or dynamic rerouter.
- Do not present synthetic/fallback weather as live weather.
- Do not present heuristic ward calculations as measured local sensor data.
- Do not present the heat-risk score or historical macro ML model as a clinically validated individual medical prediction.
- Do not treat a route returned by a maps provider as proof that the road is open or safe.
- Do not treat crowd estimates or predictions as measured live crowd counts.
- Do not change existing features or perform broad refactors during the audit.
- Do not select unapproved vendors, frameworks or production infrastructure on your own.

## Completion and approval gate

Finish by presenting:

1. Executive summary of repository readiness.
2. Evidence-linked implementation audit.
3. Integration recommendation: retain, adapt, build new, isolate or retire.
4. Architecture gaps and proposed decisions.
5. Prioritised blockers and risks.
6. Questions requiring owner decisions.
7. A proposed first implementation slice with PRD requirement IDs and test plan.

Stop after the audit. Wait for the product owner's explicit approval before modifying application code. If a required source or decision is missing, state exactly what is missing rather than guessing.
