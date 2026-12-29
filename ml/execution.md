# Shakti ML Workstream — Live Operational Execution Record

**PROJECT STATUS:** `NOT STARTED`  
**ACTIVE PHASE:** `PHASE 1 — INTENT CLASSIFICATION`  
**CURRENT TASK:** Awaiting Phase 0 repository/platform sign-off (`STATUS.md`) before starting Phase 1 implementation.  
**CURRENT STATUS:** `BLOCKED` (Documentation workspace established; no model training or code implementation has started.)

---

## Work Log

### Completed Work
- `[2026-12-29]` Established `ml/` directory structure and core planning/verification docs (`ml/README.md`, `ml/phase_plan.md`, `ml/execution.md`, `ml/phase_verification.md`).

### Work In Progress
- None.

### Pending Work
- Phase 1: Intent taxonomy definition, English/Hindi/Hinglish dataset curation, TF-IDF + Logistic Regression / Linear SVM training & evaluation.
- Phase 2: Entity extraction & normalisation.
- Phase 3: Knowledge retrieval (BM25 baseline).
- Phase 4: Conversation state management.
- Phase 5: Response generation engine & FastAPI contract.
- Phase 6: End-to-end testing & evaluation.

---

## Blockers
1. Platform Phase 0 (`STATUS.md`) is currently `BLOCKED` on local `taap-chetna` checkout and pending ADRs (`ADR-0001`–`ADR-0004`, `ADR-0009`).
2. No dependencies installed or Python environment locked yet (per documentation-only task rules).

---

## Technical Decisions
- **Shakti Architecture:** Traditional ML + lightweight NLP + BM25 retrieval + deterministic conversation/response engine. No local LLMs, no Ollama, no hosted/paid LLM APIs, and no custom LLM training.
- **Embeddings / Vector DB:** Deferred until BM25 baseline is evaluated in Phase 3 and a concrete retrieval gap is demonstrated.

---

## References & Tracking (Empty Until Executed)

- **Dataset References:** *None yet.*
- **Experiment References:** *None yet.*
- **Model Versions:** *None yet.*
- **Test Results:** *None yet (no tests executed).*
- **Backend Integration Dependencies:** Node.js Backend APIs for verified weather, alerts, heat-health, trips, and packing (`docs/engineering/INTEGRATION_WORKFLOW.md`).

---

## Next Approved Task
Obtain Phase 0 sign-off (`docs/engineering/PHASE_ACCEPTANCE_TEMPLATE.md`), then begin **Phase 1 — Intent Classification** (define intent taxonomy and curate labelled English/Hindi/Hinglish dataset).
