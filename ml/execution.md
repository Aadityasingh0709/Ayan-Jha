# Shakti ML Workstream — Live Operational Execution Record

**PROJECT STATUS:** `IN PROGRESS — Phase 1 design documentation only`  
**ACTIVE PHASE:** `PHASE 1 — INTENT CLASSIFICATION`  
**CURRENT TASK:** Taxonomy and labelling guidance prepared for a controlled annotation pilot.  
**CURRENT STATUS:** `BLOCKED FOR DATASET / CODE / MODEL IMPLEMENTATION` — platform Phase 0 sign-off remains outstanding in `STATUS.md`. No dataset has been curated, no dependencies have been installed, and no model training or code implementation has started.

---

## Work Log

### Completed Work
- `[2026-12-29]` Established `ml/` directory structure and core planning/verification docs (`ml/README.md`, `ml/phase_plan.md`, `ml/execution.md`, `ml/phase_verification.md`).
- `[2026-12-29]` Finalised the 12-label Shakti intent inventory for English, Hindi, and Hinglish, including label definitions, inclusion/exclusion boundaries, multilingual illustrative examples, and overlap precedence. See `ml/docs/INTENT_TAXONOMY.md`.
- `[2026-12-29]` Created annotation workflow and quality guidance covering language tagging, context-dependent labels, multi-intent segmentation, uncertainty/adjudication, privacy, synthetic-data separation, and leakage-safe splits. See `ml/docs/LABELLING_GUIDELINES.md`.
- The Product Owner selected all 12 proposed labels and the EN/HI/Hinglish language scope on 29 December 2026. The documents are ready for a controlled annotation pilot; pilot validation is not yet complete.

### Work In Progress
- None.

### Pending Work
- Phase 1, after Phase 0 sign-off: run the controlled multilingual annotation pilot; review disagreements; freeze the guide; curate approved labelled datasets; verify train/validation/evaluation separation; implement TF-IDF + Logistic Regression / Linear SVM candidates; evaluate and document observed results.
- Phase 2: Entity extraction & normalisation.
- Phase 3: Knowledge retrieval (BM25 baseline).
- Phase 4: Conversation state management.
- Phase 5: Response generation engine & FastAPI contract.
- Phase 6: End-to-end testing & evaluation.

---

## Blockers

1. Platform Phase 0 (`STATUS.md`) remains `BLOCKED` pending the local `taap-chetna` checkout and required ADR decisions (`ADR-0001`–`ADR-0004`, `ADR-0009`). Documentation work above does not waive this gate.
2. No dependencies have been installed and no Python environment has been locked; this remains intentional until implementation is authorised.
3. The taxonomy and guidelines have not yet been validated through an annotation pilot. No dataset or model results exist.

---

## Technical Decisions

- **Shakti Architecture:** Traditional ML + lightweight NLP + BM25 retrieval + deterministic conversation/response engine. No local LLMs, no Ollama, no hosted/paid LLM APIs, and no custom LLM training.
- **Intent taxonomy:** Exactly 12 primary labels shared across `EN`, `HI`, and `HINGLISH`; language is a separate annotation field. See `ml/docs/INTENT_TAXONOMY.md`.
- **Annotation policy:** Single primary label per atomic utterance; context is required for reliable `FOLLOW_UP` and `CLARIFICATION` annotation. See `ml/docs/LABELLING_GUIDELINES.md`.
- **Embeddings / Vector DB:** Deferred until BM25 baseline is evaluated in Phase 3 and a concrete retrieval gap is demonstrated.

---

## References & Tracking

- **Taxonomy:** `ml/docs/INTENT_TAXONOMY.md` (ready for annotation pilot; pilot validation pending).
- **Labelling guidance:** `ml/docs/LABELLING_GUIDELINES.md` (ready for annotation pilot; pilot validation pending).
- **Dataset References:** *None yet.*
- **Experiment References:** *None yet.*
- **Model Versions:** *None yet.*
- **Test Results:** *None yet (no model/code tests executed).*
- **Backend Integration Dependencies:** Node.js Backend APIs for verified weather, alerts, heat-health, trips, and packing (`docs/engineering/INTEGRATION_WORKFLOW.md`).

---

## Next Approved Task

Obtain platform Phase 0 sign-off using `docs/engineering/PHASE_ACCEPTANCE_TEMPLATE.md`. Once that gate is approved, run a controlled annotation pilot using the taxonomy and labelling guidelines before scaling data curation or beginning model implementation. Do not mark Phase 1 `PASS` until all Phase 1 deliverables have been completed and verified with actual evidence.
