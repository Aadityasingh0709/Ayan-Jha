# CI and Release Strategy

**Status:** Draft Foundation Strategy (`[PROPOSED]`)  
**Why there is no `.github/workflows/*.yml` yet:** This repository currently contains documentation only — there is no executable application code, package manifest, or test runner here. `[CODE-OBSERVED]` Adding a CI workflow before a toolchain exists would produce a non-functional pipeline that cannot verify anything.

---

## 1. Proposed CI Pipeline (Once Application Code Exists)

Every pull request targeting `main` (or release branches) should run automated checks aligned to the approved stack (`ADR-0001`–`ADR-0004`):

1. **Hygiene & Secrets Scan:**
   - Secret detection (e.g., prevent `.env`, tokens, API keys, private keys from entering Git history).
   - Markdown/link validation for documentation changes.
2. **Static Quality:**
   - Formatting and linting.
   - Type checking / static analysis.
   - Dependency vulnerability audit.
3. **Automated Tests (`docs/testing/TEST_STRATEGY.md`):**
   - Unit tests (weather math, provenance rules, packing rules, activity suggestions, timezone logic).
   - Contract tests (provider adapters against labelled fixtures).
   - Integration tests (DB, cache/queue, geospatial alert matching, RBAC separation).
   - Safety regression suite (no false-safe routes, no stale "no alerts", no simulation labelled live, no unapproved itinerary mutation).
4. **Build Verification:**
   - Frontend/mobile bundle build.
   - Backend build/startup smoke check.
   - Python ML service import/schema check (if retained per `ADR-0008`).

---

## 2. Quality Gates (Merge Blockers)

A pull request must not be merged into `main` unless:
- All applicable CI checks pass with real executed output.
- Changes reference PRD requirement ID(s) (`FR-xxx`) or an approved task category (`TECH-DEBT`, `SECURITY`, `BUG`, `SPIKE`).
- Any architectural, provider, or schema change includes an updated ADR / integration contract.
- Data provenance, error, empty, and stale states are implemented for user-facing changes.
- No secrets, demo passwords, or unlabelled mock data are introduced into production paths.
- At least one human review approves changes touching auth, RBAC, health data, official alerts, routing constraints, or database migrations.

---

## 3. Branching Strategy

- `main` — protected baseline; always kept in a clean, reviewable state.
- Short-lived task branches created from `main`:
  - `docs/<topic>` — documentation and foundation updates.
  - `feat/<fr-id>-<short-name>` — new features mapped to PRD requirements.
  - `fix/<issue-or-tc-id>-<short-name>` — bug and risk remediations (e.g., `fix/tc-v01-kolkata-fallback`).
  - `chore/<topic>` — maintenance, dependencies, tooling.
- Never commit directly to `main`, force-push shared history, or merge without authorization.

---

## 4. Release Process & Deployment Approval Requirements

Progression across environments (`local` → `dev/integration` → `staging` → `production`) requires:

1. **Staging verification:** End-to-end smoke tests, alert ingestion dry-run, provider failure/stale-feed simulation, and migration/rollback check.
2. **Security & privacy check:** Confirm no hardcoded secrets, auto-seeding disabled in deployed environments, RBAC boundaries verified, and PII/coordinate log redaction active.
3. **Observability readiness:** Provider-health monitoring (`FR-022`), alert lag tracking, error alerting, and backup restore verification (`ADR-0017`).
4. **Explicit approval:** Product owner / designated maintainer sign-off required before every production release — especially for changes affecting official warnings, health guidance, or route safety messaging.
