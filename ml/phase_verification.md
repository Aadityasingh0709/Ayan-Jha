# Shakti ML Workstream — Phase Verification & Acceptance

**Allowed Statuses:** `PASS` | `FAIL` | `BLOCKED` | `NEEDS REVIEW`

> **Progression Rule:** A phase can only be marked `PASS` when all required work has been implemented and verified with **actual executed evidence**. The next phase must **not** start until the previous phase is approved.

---

## Phase 1 — Intent Classification
- **Status:** `BLOCKED` (Not started)
- **Deliverables Checklist:** `[ ]` Intent taxonomy | `[ ]` Stratified EN/HI/Hinglish datasets | `[ ]` TF-IDF + LR/SVM code | `[ ]` Evaluation report
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[ ]` Verified no train/eval near-duplicate leakage & synthetic examples isolated
- **Unit Tests:** `[ ]` Pending
- **Integration Tests:** `N/A` (standalone module)
- **Actual Metrics:** *Not yet measured.*
- **Evidence References:** *None yet.*
- **Known Limitations:** *TBD*
- **Reviewer Approval:** *Pending*

---

## Phase 2 — Entity Extraction
- **Status:** `BLOCKED` (Locked until Phase 1 `PASS`)
- **Deliverables Checklist:** `[ ]` Entity schema | `[ ]` Rule/dictionary extractors | `[ ]` Normalisers | `[ ]` Annotated eval set
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[ ]` Pending
- **Unit Tests:** `[ ]` Pending
- **Integration Tests:** `[ ]` Schema compatibility with Backend
- **Actual Metrics:** *Not yet measured.*
- **Evidence References:** *None yet.*
- **Known Limitations:** *TBD*
- **Reviewer Approval:** *Pending*

---

## Phase 3 — Knowledge Retrieval
- **Status:** `BLOCKED` (Locked until Phase 2 `PASS`)
- **Deliverables Checklist:** `[ ]` Trusted source registry | `[ ]` Ingestion/cleaning | `[ ]` BM25 baseline | `[ ]` Embeddings justification note
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[ ]` Source URLs, dates & freshness verified
- **Unit Tests:** `[ ]` Pending
- **Integration Tests:** `[ ]` Pending
- **Actual Metrics:** *Not yet measured.*
- **Evidence References:** *None yet.*
- **Known Limitations:** *TBD*
- **Reviewer Approval:** *Pending*

---

## Phase 4 — Conversation Management
- **Status:** `BLOCKED` (Locked until Phase 3 `PASS`)
- **Deliverables Checklist:** `[ ]` State schema | `[ ]` Follow-up/correction resolver | `[ ]` Clarification prompts | `[ ]` Session TTL
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[ ]` Multi-turn test scenarios reviewed
- **Unit Tests:** `[ ]` Pending
- **Integration Tests:** `[ ]` Backend session boundary
- **Actual Metrics:** *Not yet measured.*
- **Evidence References:** *None yet.*
- **Known Limitations:** *TBD*
- **Reviewer Approval:** *Pending*

---

## Phase 5 — Response Generation Engine
- **Status:** `BLOCKED` (Locked until Phase 4 `PASS`)
- **Deliverables Checklist:** `[ ]` Pipeline integration | `[ ]` EN/HI/Hinglish templates | `[ ]` FastAPI contract | `[ ]` Unavailable/fallback handling
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[ ]` Pending
- **Unit Tests:** `[ ]` Pending
- **Integration Tests:** `[ ]` Node.js Backend ↔ FastAPI ML contract verified
- **Actual Metrics:** *Not yet measured.*
- **Evidence References:** *None yet.*
- **Known Limitations:** *TBD*
- **Reviewer Approval:** *Pending*

---

## Phase 6 — Testing and Evaluation
- **Status:** `BLOCKED` (Locked until Phase 5 `PASS`)
- **Deliverables Checklist:** `[ ]` Independent test set | `[ ]` E2E & typo/language tests | `[ ]` Latency benchmark | `[ ]` Final limitations log
- **Code Review:** `[ ]` Pending
- **Dataset Validation:** `[ ]` Held-out independence verified
- **Unit Tests:** `[ ]` Pending
- **Integration Tests:** `[ ]` Full FE → BE → ML E2E verified
- **Actual Metrics:** *Not yet measured.*
- **Evidence References:** *None yet.*
- **Known Limitations:** *TBD*
- **Reviewer Approval:** *Pending*
