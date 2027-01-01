# Shakti ML Phase 4 — Multi-Turn Evaluation & Test Plan

**Status:** `PROPOSED — AWAITING PRODUCT OWNER APPROVAL`  
**Scope:** Deterministic unit tests, multi-turn scenario suite, evaluation metrics, and dataset governance for `ml/src/conversation/`.  
**Note:** No test results or target threshold approvals are fabricated here. All target thresholds below are **proposed** and require Product Owner sign-off.

---

## 1. Dataset Governance & Separation Rules

1. **Synthetic Scenarios vs Independent Evaluation Data:**
   - **Development / Unit Scenarios (`ml/datasets/phase4/synthetic_scenarios/`):** Authored multi-turn test fixtures in EN, HI, and Hinglish used to build and debug deterministic state transitions.
   - **Held-Out Evaluation Set (`ml/datasets/phase4/evaluation/`):** Independent multi-turn conversations (never used to author rules or tune thresholds), with explicit provenance (`SYNTHETIC_HELD_OUT` vs `HUMAN_REVIEWED`).
2. **Leakage Prevention:** Group scenarios by `conversation_id` / scenario family so paraphrases never straddle dev and evaluation partitions.
3. **Regression Protection:** Phase 4 tests must run alongside Phase 1 (`test_intent_pipeline.py`, `test_phase1_final.py`), Phase 2 (`test_phase2_entities.py`), and Phase 3 (`test_p3_cr_02_safety.py`, `test_phase3_integration.py`) without modifying Phase 1/2/3 artifacts.

---

## 2. Required Multi-Turn Test Scenarios (`16` Mandatory Categories)

| Scenario ID | Category | Example Multi-Turn Sequence | Expected State Transition & Assertion |
|---|---|---|---|
| `P4T-01` | Follow-up identification | T1: `"Plan a trip to Darjeeling."` -> T2: `"What about tomorrow?"` | T2 classified `FOLLOW_UP`; `destination="Darjeeling"` (`STATE_INHERITED`), `travel_dates` resolved (`USER_EXPLICIT`). |
| `P4T-02` | Correction accuracy | T1: `"Travel to Darjeeling"` -> T2: `"Actually, I meant Gangtok"` | T2 classified `CORRECTION`; `destination="Gangtok"`; prior value marked `SUPERSEDED_BY_CORRECTION`. |
| `P4T-03` | Entity preservation | T1: `"4-day trip to Darjeeling"` -> T2: `"My budget is ₹10,000"` -> T3: `"Actually, Gangtok"` | `duration` & `budget` remain `CONFIRMED` after `destination` correction. |
| `P4T-04` | Entity replacement | T1: `"By train to Shimla"` -> T2: `"No, by bus"` | `travel_mode` replaced with `BUS`; `destination="Shimla"` preserved. |
| `P4T-05` | Clarification selection | T1: `"Trip to Darjeeling"` (missing `travel_dates`) | `pending_clarification.field == "travel_dates"`, `handoff_status == "AWAITING_CLARIFICATION"`. Only **one** question asked. |
| `P4T-06` | Clarification resolution | T1 sets `pending_clarification="travel_dates"` -> T2: `"Next weekend"` | T2 classified `CLARIFICATION_RESPONSE`; `travel_dates` marked `CLARIFICATION_CONFIRMED`; `handoff_status == "READY_FOR_PROCESSING"`. |
| `P4T-07` | New-topic detection | T1: `"Trip to Darjeeling"` -> T2: `"Explain how machine learning works"` | T2 classified `NEW_TOPIC` (`I11` `OUT_OF_SCOPE`); `destination` & `slots` cleared; zero contamination. |
| `P4T-08` | Ambiguous-reference handling | T1: `"Compare Kolkata and Delhi"` -> T2: `"What about there?"` | T2 classified `AMBIGUOUS`; `pending_clarification` asks which city rather than guessing. |
| `P4T-09` | Session isolation | User A `sess_1` vs User B `sess_1` | Read/write by User B raises `UnauthorizedSessionAccessError`; zero cross-user leakage. |
| `P4T-10` | TTL expiration & boundary (`ADR-0019`) | T1 at `t=0`, sliding extension at `t=1000s`, exact boundary `now == expires_at`, `now >= expires_at`, and absolute cap `created_at + max_session_lifetime_seconds` (`86400s`) | Sliding `expires_at = min(last_active_at + 1800, created_at + 86400)` enforced; at `now == expires_at` and `now > expires_at`, old state is `EXPIRED` and a clean `v1` session is created with empty `slots`. |
| `P4T-10B` | Clarification retry cap (`ADR-0019`) | T1 asks clarification -> U1 invalid/unhelpful -> U2 invalid/unhelpful (2 unsuccessful attempts for same field) | Stops repeating the same clarification after attempt `2`; returns bounded unresolved/ambiguous outcome. Resolved field clears counter; new distinct field uses its own counter. |
| `P4T-11` | Session reset | T1: `"Darjeeling trip"` -> T2: `"Start over"` / `"नया शुरू करो"` | T2 classified `CANCEL_OR_RESET`; all `slots` & `pending_clarification` cleared. |
| `P4T-12` | Duplicate-message idempotency | T2 sent twice with same `idempotency_key` | Second call returns identical `Phase5Handoff`; `version` does not increment. |
| `P4T-13` | Concurrent state updates | Two updates both citing `expected_version=2` | Second commit raises `ConcurrencyConflictError` (no silent lost update). |
| `P4T-14` | Serialization roundtrip | `state.to_dict()` -> JSON -> `ConversationState.from_dict()` | Exact roundtrip fidelity; invalid schema/version rejected cleanly. |
| `P4T-15` | Phase 1 & 2 regression | Run `IntentPredictor` + `extract_entities` on EN/HI/Hinglish | Zero degradation in Phase 1/2 outputs; Phase 1/2 models unmodified. |
| `P4T-16` | Phase 3 retrieval handoff | T1: `"Heat safety in Phoenix"` -> `RetrievalContext(country_code="US")` -> `HybridRetriever.search()` | `RetrievalContext` passed accurately; `P3-CR-02` eligibility/jurisdiction checks enforced. |

---

## 3. Evaluation Metrics & Measurement Method

| Metric | Measurement Method | Proposed Threshold *(Requires PO Approval)* |
|---|---|---|
| **Follow-up classification accuracy** | Exact match on `TurnAction` across held-out multi-turn turns | *Proposed TBD (e.g., >= 90%)* |
| **Correction resolution accuracy** | Fraction of correction turns where target slot updates & unrelated slots remain intact | *Proposed TBD (e.g., >= 95%)* |
| **Entity preservation accuracy** | Fraction of non-corrected slots preserved across follow-up/addition turns | *Proposed TBD (e.g., >= 98%)* |
| **Incorrect context carryover rate** | Fraction of `NEW_TOPIC` / `EXPIRED` / `RESET` turns retaining stale slots (lower is better) | *Proposed `0%` on deterministic resets/expiries* |
| **Clarification necessity accuracy** | Precision/recall of triggering `AWAITING_CLARIFICATION` only when mandatory/ambiguous | *Proposed TBD* |
| **Session isolation failures** | Count of cross-user or cross-session state leaks | *Proposed `0` (hard invariant)* |
| **State-transition consistency** | Schema validation pass rate + `version` monotonicity across all turns | *Proposed `100%` (hard invariant)* |
| **Latency & storage overhead** | Median/p95 `process_turn()` ms and serialized `ConversationState` KB per session | *Measured empirically in Phase 4.5* |
