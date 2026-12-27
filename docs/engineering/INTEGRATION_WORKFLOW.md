# Integration Workflow — Frontend ↔ Backend ↔ ML

This document defines how the three developers integrate their work safely within each phase while enforcing the platform's architectural boundaries.

---

## 1. System Communication Boundaries

```text
[ Frontend Client ]  <── HTTP/JSON (public/auth API) ──>  [ Node.js Backend ]  <── HTTP/JSON (internal only) ──>  [ Python FastAPI ML Service ]
                                                                   │
                                                                   ├──> [ Database / Cache / Queue ]
                                                                   └──> [ Approved External Provider Adapters ]
```

**Hard rules:**
1. **Frontend → Node.js Backend only.** Never call the Python FastAPI ML service or secret-bearing third-party APIs directly from the browser/mobile client.
2. **Backend → ML Service** happens solely through documented, versioned internal contracts with timeouts, validation, and explicit fallback labelling.
3. **Internal ML endpoints stay private** (never exposed to public/client traffic).
4. **External providers stay behind Backend adapters** so vendor schemas never leak across the codebase.

---

## 2. Contract-First Integration Sequence (Within Each Phase)

1. **Agree on contract first:** Before parallel coding begins in a phase, BE publishes the Frontend ↔ Backend API schema and BE + ML jointly publish the Backend ↔ ML schema.
2. **Build against validated contracts:**
   - FE may use clearly labelled **local dev/test mocks** strictly matching the agreed contract (isolated from production paths).
   - BE builds APIs, DB logic, adapters, and the ML proxy.
   - ML builds/updates FastAPI endpoints, pipelines, and evaluation checks with matching Pydantic schemas.
3. **Replace mocks & wire live integration:** Integrate FE → BE → ML in a shared local/staging environment. Confirm provenance metadata (`dataClass`, `source`, `retrievedAt`, `isFallback`, `qualityStatus`) survives end-to-end.
4. **Test failure paths together:** Verify FE handles BE timeouts/stale data, and BE handles ML service downtime without crashing or inventing live results.
5. **Document & sign off:** Record evidence in the phase's [`PHASE_ACCEPTANCE_TEMPLATE.md`](PHASE_ACCEPTANCE_TEMPLATE.md) before advancing to the next phase.

---

## 3. Branch, PR & Merge Rules

- Never commit directly to `main` (protected on GitHub + local `pre-commit` hook).
- Prefix branches by phase/workstream when helpful:
  - `feat/p<N>-fe-<topic>`
  - `feat/p<N>-be-<topic>`
  - `feat/p<N>-ml-<topic>`
  - `fix/<tc-id-or-issue>-<topic>`
  - `docs/<topic>`
- Every PR must list: phase number, PRD requirement ID(s) (`FR-xxx`), changed contracts (if any), and real executed test output.
- Cross-boundary PRs (FE↔BE or BE↔ML) require review from both affected owners.

---

## 4. Contract Change Protocol

If a developer needs to change an agreed request/response field during a phase (e.g., fixing `temp` vs `temperature`, `TC-V14`, or `q` vs `query`, `TC-V12`):
1. Pause dependent changes until the contract doc is updated.
2. Notify the consuming owner(s) explicitly.
3. Update contract tests in **both** producer and consumer in the same integration cycle.
4. Never silently rename fields or add undocumented fallback defaults.
