# AGENTS.md — Permanent Coding-Agent Instructions

This file is the permanent instruction manual for AI coding agents and human contributors working in this repository (**Unified Weather & Travel Platform — Taap Chetna + Weatherise**).

**Current repository reality:** This repository is currently a **documentation and engineering-foundation repository**. It does **not** yet contain executable application source code for Weatherise or a local checkout of Taap Chetna (`https://github.com/Aadityasingh0709/taap-chetna`). `[CODE-OBSERVED]`

---

## 1. Product Context

We are building a **Unified Weather Intelligence, Everyday Assistance, and Travel Planning Platform** (India-first, extensible to other regions later) by combining:

- **Taap Chetna** — an existing heat-health intelligence repository (`https://github.com/Aadityasingh0709/taap-chetna`) focused on hyperlocal weather/heat index calculations, personal heat-vulnerability estimation, activity time-window comparison, origin-destination thermal transition analysis, the Shakti conversational assistant, and municipal heat-response operations. `[README-DOCUMENTED]` / `[NOT VERIFIED locally]`
- **Weatherise** — a proposed everyday weather and travel-planning vision adding general weather intelligence, everyday activity planning, destination discovery, day-wise itinerary planning, travel-time estimation, smart packing checklists, disruption-to-trip awareness, and (in later phases when licensed/verified data exists) crowd intelligence and user-approved adaptive itinerary proposals. `[README-DOCUMENTED]` / `[PROPOSED]`

### Critical Taap Chetna Boundary

Do **not** assume Taap Chetna already provides:
- General-purpose trip or itinerary planning.
- Turn-by-turn navigation or multi-route selection.
- Verified live road-closure, landslide, or flood feeds.
- Dynamic rerouting.
- Live crowd tracking or crowd density predictions.
- Travel booking flows.
- Automatically ingested official IMD or NDMA emergency alerts.
- Clinically validated individual medical/heatstroke predictions.

Taap Chetna's `/api/travel/check` (`TravelRiskAnalyzer`) is a **thermal transition / acclimatisation comparison** between two locations — not a routing or trip-planning engine. `[README-DOCUMENTED]`

---

## 2. Mandatory Reading Order

Before planning or making any change, read in this order:

1. `AGENTS.md` (this file)
2. `STATUS.md` — current stage, blockers, and pending decisions
3. `README.md` — repository overview and navigation
4. `Unified_Weather_Travel_Agent_Package/PRD.md` — product requirements (`FR-001`–`FR-022`) and acceptance criteria
5. `Unified_Weather_Travel_Agent_Package/plan.md` — build sequence and anti-hallucination guardrails
6. `Unified_Weather_Travel_Agent_Package/system_design.md` — proposed logical architecture (not yet approved as final stack)
7. `Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_CONTEXT.md` — snapshot-based context and verification risks (`TC-V01`–`TC-V16`)
8. `Unified_Weather_Travel_Agent_Package/docs/taap-chetna/TAAP_CHETNA_INTEGRATION_ASSESSMENT.md` — retain/adapt/build recommendations
9. `Unified_Weather_Travel_Agent_Package/docs/discovery/IMPLEMENTATION_READINESS_REPORT.md` — local audit findings
10. Relevant standards under `docs/`:
    - `docs/decisions/README.md` (and approved ADRs)
    - `docs/data/DATA_PROVENANCE_AND_FRESHNESS.md`
    - `docs/security/SECURITY_AND_PRIVACY.md`
    - `docs/testing/TEST_STRATEGY.md`
    - `docs/integrations/README.md`
    - `docs/engineering/ENVIRONMENT_CONFIGURATION.md`
    - `docs/engineering/CI_AND_RELEASE_STRATEGY.md`

---

## 3. Source-of-Truth Hierarchy

When sources disagree, follow this strict order:

1. **Applicable safety, privacy, security, and legal requirements.**
2. **Latest explicit product-owner instruction** for the task (provided it does not violate item 1).
3. **Approved Architecture Decision Records (ADRs)** in `docs/decisions/`.
4. **Approved PRD** (`Unified_Weather_Travel_Agent_Package/PRD.md`) for product scope and acceptance criteria.
5. **`AGENTS.md`** and `Unified_Weather_Travel_Agent_Package/plan.md` for operating rules and anti-hallucination guardrails.
6. **Actual checked-out executable source code, schemas, and tests** for current implementation facts.
7. **Verified official provider documentation** recorded in `docs/integrations/`.
8. **Dated snapshots and READMEs** (`TAAP_CHETNA_CONTEXT.md`, `TAAP_CHETNA_REPOSITORY_README.md`) — re-verify against live code before changing anything.
9. **Agent assumptions / model knowledge** — never sufficient to justify a product, API, safety, or implementation claim.

If sources conflict or required evidence is missing, **stop and report the conflict**. Never silently pick one option.

---

## 4. Evidence & Anti-Hallucination Rules

Every important technical statement in documentation, plans, PRs, or reports must be classified as one of:

- `[CODE-OBSERVED]` — directly verified in actual source code in the local checkout.
- `[README-DOCUMENTED]` — stated in existing repository/project documentation; not proof of working runtime behaviour.
- `[INFERENCE]` — a cautious deduction, not directly verified.
- `[PROPOSED]` — a recommended future design or decision; not approved until recorded as `Approved` in an ADR.
- `[NOT VERIFIED]` — requires local checkout, execution, test evidence, provider confirmation, or stakeholder sign-off.

### Hard Prohibitions

Never invent or fabricate:
- API endpoints, request parameters, or response fields.
- Environment variable names, credentials, tokens, or demo passwords.
- Database tables, collections, schemas, or migration histories.
- External API integrations, government data partnerships, or commercial licences.
- Real-time crowd counts, venue opening hours, road closures, or route ETAs.
- Test results, coverage numbers, or performance benchmarks.
- Clinical/medical validation claims.

Never present:
- A forecast as a live observation.
- Simulated/fallback weather as live verified weather.
- Heuristic ward offsets as measured local sensors.
- A routing API response as proof a road is open or safe.
- Historical popularity or model estimates as live crowd counts.
- A proposed architecture as an approved decision.

---

## 5. Architecture & Coding Standards

- **Modular boundaries:** Follow the proposed modular monolith + separate background worker boundaries (`Unified_Weather_Travel_Agent_Package/system_design.md`) once a stack is approved. Do not introduce premature microservices.
- **No unapproved stack changes:** Do not scaffold frameworks, switch databases (e.g., MongoDB vs. PostgreSQL+PostGIS), or install major dependencies without an approved ADR in `docs/decisions/`.
- **Deterministic safety logic:** Weather normalisation, official alert lifecycle, geospatial matching, route-closure hard constraints, packing rules, and heat-risk scoring must be deterministic, versioned, and testable.
- **Bounded AI usage:** LLMs (including Shakti) may parse intent into validated JSON schemas or summarise verified tool outputs. They must never be the source of truth for weather, alerts, closures, opening hours, crowd levels, or medical diagnoses.
- **Small, reviewable changes:** Implement only the requested scope and PRD requirement ID(s). Avoid unrelated refactors.
- **Honest UI states:** Every data-driven screen must support loading, empty, error, offline, stale-data, and permission-denied states. Never render blank screens or false "no alerts" states when feeds fail.

---

## 6. Rules for Modifying Existing Taap Chetna Functionality

1. **Inspect local code first:** Never rely solely on `TAAP_CHETNA_CONTEXT.md`. Verify the live local checkout and commit SHA.
2. **Preserve valuable domain capabilities:** Keep heat-index/wet-bulb math, personal heat-risk scoring (pending clinical review), What-If time-window comparison, travel thermal transition analysis, Shakti's grounded-context/allowlisted-tool pattern, and (if retained in scope) isolated municipal/ML modules.
3. **Remediate known snapshot defects before reuse:** Specifically track `TC-V01` through `TC-V16` in `TAAP_CHETNA_CONTEXT.md` (e.g., Kolkata silent fallback, false-live out-of-range forecasts, JWT fallback secret, `query` vs `q`, `temp` vs `temperature`, auto-seeding).
4. **Separate roles strictly:** Keep `MUNICIPAL_OFFICER` and `SYSTEM_ADMIN` permissions isolated from consumer weather/travel accounts.
5. **Do not rename thermal analysis to navigation:** Keep `/api/travel/check` clearly scoped as thermal acclimatisation comparison.

---

## 7. Security, Privacy & Data Quality Rules

Follow `docs/security/SECURITY_AND_PRIVACY.md` and `docs/data/DATA_PROVENANCE_AND_FRESHNESS.md`:

- Never commit `.env` files, real secrets, tokens, private keys, or demo passwords.
- Collect minimum required location and health data; foreground location by default; manual location search must work when GPS is denied.
- Treat Taap Chetna health-profile fields as sensitive personal data (consent-gated, optional, excluded from general logs/analytics, minimised in LLM prompts).
- Treat all external feeds, place descriptions, and user reports as untrusted data (protect against prompt injection and XSS).
- Preserve provenance metadata (`source`, `retrievedAt`, `observedAt`/`validAt`, `validity`, `location`, `dataClass`, `isFallback`, `qualityStatus`) on all important data points.

---

## 8. API Design, External Integrations & Testing Expectations

- **External integrations:** Isolate every provider behind an adapter. Do not integrate a candidate provider without an approved contract in `docs/integrations/` based on `docs/integrations/INTEGRATION_CONTRACT_TEMPLATE.md`.
- **API contracts:** Validate all inputs server-side, use stable error categories, preserve provenance metadata, and protect user-owned resources with ownership checks. Never silently swap providers or invent fallback values on failure.
- **Testing:** Follow `docs/testing/TEST_STRATEGY.md`. Write unit, contract, integration, and safety-regression tests alongside every feature. **Never claim a test passed unless you actually executed it and observed its output.**

---

## 9. Decision Records & Git Rules

- **ADRs:** Record every material product, architecture, stack, database, provider, security, or retention decision in `docs/decisions/` using `ADR_TEMPLATE.md`. Never mark an ADR `Approved` without explicit owner approval.
- **Branches:** Never commit changes directly to `main`. Create a descriptive branch (`docs/...`, `feat/...`, `fix/...`, `chore/...`).
- **Safety:** Do not force-push, rewrite shared history, push, or merge to `main` without explicit authorization. Do not overwrite unrelated user changes.
- **Traceability:** Reference PRD requirement IDs (`FR-xxx`) or task categories (`TECH-DEBT`, `SECURITY`, `BUG`, `SPIKE`) in commits and PRs.

---

## 10. Required Completion Report Format

Every coding or documentation task must end with a concise, truthful report containing:

1. **What changed** (files created, modified, or removed).
2. **PRD / task traceability** (requirement IDs or approved task).
3. **Evidence & verification** (exact commands/checks run and real outcomes; state what was *not* verified).
4. **Known limitations, risks, and blockers**.
5. **Decisions requiring product-owner approval**.
6. **Git status** (branch name, whether committed/pushed/merged).

Never claim a feature is complete unless it has been implemented **and** verified with executed tests.
