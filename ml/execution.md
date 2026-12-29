# Shakti ML Workstream — Live Operational Execution Record

**PROJECT STATUS:** `IN PROGRESS` *(Scoped Product Owner Exception — Platform Phase 0 remains open/blocked)*  
**ACTIVE PHASE:** `PHASE 1 — INTENT CLASSIFICATION`  
**CURRENT TASK:** Standalone baseline pipeline implemented & provisionally evaluated; awaiting human adjudication of candidate dataset.  
**CURRENT STATUS:** `IN PROGRESS` / `NEEDS REVIEW` (NOT `PASS` — data remains `LLM_GENERATED_UNREVIEWED`)

---

## Work Log

### Completed Work
- `[2026-12-29]` Established `ml/` directory structure and planning docs (`ml/README.md`, `ml/phase_plan.md`, `ml/execution.md`, `ml/phase_verification.md`).
- `[2026-12-29]` Drafted `ml/docs/INTENT_TAXONOMY.md` and `ml/docs/LABELLING_GUIDELINES.md`.
- `[2026-12-29]` Under explicit Product Owner exception (branch `feat/shakti-phase1-intent-classifier`):
  - Preserved raw CSV byte-for-byte at `ml/datasets/raw/shakti_phase1_llm_candidates_2026-12-29.csv` (SHA-256 `80D55D12640FCFF74F27C36603A0E35CB6EA6D3A3C84AE66E0E08A86A5CC245E`).
  - Built isolated Python 3.13 venv (`ml/.venv`) and pinned dependencies in `ml/requirements.txt`.
  - Implemented `ml/src/intent/` (`constants.py`, `preprocessing.py`, `validate_dataset.py`, `review_workflow.py`, `splitting.py`, `train_and_eval.py`, `predict.py`).
  - Executed validation (`Passed=True`, `691` rows × `29` cols, `10` repeated target-text groups, `35` near-duplicate pairs `>= 90%`).
  - Exported review-ready CSV (`ml/datasets/processed/shakti_phase1_review_ready_candidates.csv`) incorporating preliminary recommendations from `Shakti_Phase1_Pilot_180_Review.csv` while keeping **all** `human_review_decision = PENDING`.
  - Ran `PROVISIONAL_SYNTHETIC_CANDIDATE_EXPERIMENT` (`ml/experiments/provisional_run_2026-12-29/`).
  - Executed `pytest ml/tests/test_intent_pipeline.py -v`: **`8 passed, 10 warnings in 13.17s`**.
  - Added `ml/docs/DATASET_CARD.md` and `ml/docs/MODEL_CARD.md`.

### Pending Work
- Human adjudication of the 26 flagged pilot rows and remaining 511 candidate rows.
- Re-training & independent evaluation on human-approved dataset before marking Phase 1 `PASS`.
- Platform Phase 0 sign-off and ADR approvals (`STATUS.md`).

---

## Blockers
1. Candidate dataset (`691` rows) is still `LLM_GENERATED_UNREVIEWED` / `human_review_decision = PENDING`.
2. Platform Phase 0 remains open; pending ADRs (`ADR-0001`–`ADR-0017`) remain `Proposed` / `NEEDS REVIEW`.

---

## References & Observed Results
- **Dataset:** `ml/datasets/raw/shakti_phase1_llm_candidates_2026-12-29.csv` (`691` rows)
- **Experiment:** `ml/experiments/provisional_run_2026-12-29/summary.md` & `metrics.json`
- **Provisional Models:** `ml/models/provisional/logistic_regression_provisional.joblib`, `linear_svm_provisional.joblib` (`v0.1.0-provisional`)
  - `logistic_regression` (Val Macro F1 `0.9268`, Val Acc `0.9307`; Test Macro F1 `0.9258`, Test Acc `0.9200`)
  - `linear_svm` (Val Macro F1 `0.9165`, Val Acc `0.9208`; Test Macro F1 `0.9215`, Test Acc `0.9200`)
- **Test Results:** `8/8 passed` (`pytest ml/tests/test_intent_pipeline.py -v`)

---

## Next Approved Task
Human review of `ml/datasets/processed/shakti_phase1_review_ready_candidates.csv` and the 26 flagged pilot rows before promoting any data to approved training sets.
