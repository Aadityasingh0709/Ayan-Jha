# Shakti ML Phase 4 — Conversation Management Execution Plan

**Status:** `IN PROGRESS — PHASE 4.1–4.4 IMPLEMENTED & REVIEWED; PHASE 4.5 NOT STARTED`
**Baseline:** `pre-commit` (`5b2609d9d01f96a83080ea206caf89a709c42e51`, `P3-CR-02: PASS — INDEPENDENTLY VERIFIED`)
**Scope:** Architecture, state schema, deterministic state transitions, session lifecycle, Phase 5 handoff contract, and evaluation plan.

> **Kickoff snapshot (dated 2027-01-01):** The original kickoff line stating that no Python implementation code had been written is historical. It is not the current repository state. Phase 4.1–4.4 are now implemented and independently reviewed; Phase 4.5 remains planned and not started.

---

## 1. Objective & Scope

Phase 4 adds deterministic, stateful conversation awareness between Shakti's single-turn NLP components (Phase 1 `IntentPredictor`, Phase 2 `extract_entities`, Phase 3 `HybridRetriever`) and the future Phase 5 Response Generation Engine:

- Maintain structured, schema-validated conversation state (never substituting unbounded raw chat history for structured slots).
- Classify incoming turns (`NEW_TOPIC`, `FOLLOW_UP`, `CORRECTION`, `CLARIFICATION_RESPONSE`, `ADDITIONAL_INFORMATION`, `CANCEL_OR_RESET`, `AMBIGUOUS`).
- Resolve user corrections without erasing unrelated valid slots.
- Detect missing mandatory or ambiguous entities and request **one** focused clarification at a time.
- Manage session lifecycle, TTL expiration, idempotency, and optimistic concurrency.
- Emit a versioned structured handoff contract for Phase 5 without generating natural-language responses or bypassing Phase 3 safety/eligibility controls.

---

## 2. Existing Architecture Assessment (`[CODE-OBSERVED]`)

- **Phase 1 (`ml/src/intent/predict.py`):** `IntentPredictor.predict(text_original, context_text=None)` returns `predicted_intent_id` (`I01`–`I12`), `predicted_intent_label`, `is_uncertain`, `score`, `score_type`, `model_version`. Already supports `I09` (`FOLLOW_UP`), `I10` (`CLARIFICATION`), `I11` (`OUT_OF_SCOPE`), and `I12` (`UNKNOWN`).
- **Phase 2 (`ml/src/entities/extractor.py`, `schema.py`):** `extract_entities(text, previous_context=..., reference_datetime=..., timezone_name=..., intent_prediction=...)` extracts `E01`–`E09` (`LOCATION`, `DATE_TIME`, `DURATION`, `WEATHER_CONDITION`, `TEMPERATURE`, `TRAVEL_MODE`, `ACTIVITY`, `GROUP_SIZE`, `BUDGET`) with `RESOLUTION_STATUSES` (`RESOLVED`, `PARTIALLY_RESOLVED`, `AMBIGUOUS`, `UNRESOLVED`, `MISSING_CONTEXT`).
- **Phase 3 (`ml/src/retrieval/retriever.py`, `schemas.py`):** `HybridRetriever.search(query, top_k=10, context=RetrievalContext(...))` returns `RetrievalResponse` (`ANSWER_FOUND`, `NO_ANSWER`, `CONFLICTING_SOURCES`) with runtime rights, jurisdiction, and freshness enforcement (`P3-CR-02: PASS`).
- **Backend & DB (`docs/decisions/ADR-0003`, `ADR-0004`, `[CODE-OBSERVED]`):** No Node.js backend or MongoDB runtime code exists in `Ayan-Jha` yet. `ADR-0003` (Node.js 20 + Express + internal Python FastAPI) and `ADR-0004` (MongoDB + Mongoose) are `Proposed`.

---

## 3. Proposed Modular Architecture (`ml/src/conversation/`)

| Module | Responsibility | Primary Inputs | Primary Outputs | Error / Edge Conditions | Unit-Test Boundary |
|---|---|---|---|---|---|
| `schemas.py` / `state_validator.py` | Pydantic/dataclass state models, `TurnAction` & `Phase5Handoff` contracts, strict schema & version validation | Raw state dict, `schema_version` | Validated `ConversationState` | `StateValidationError`, `UnsupportedSchemaVersionError` | Schema roundtrip, invalid enum/timestamp rejection |
| `followup_resolver.py` | Deterministic turn-action classifier (`NEW_TOPIC`, `FOLLOW_UP`, `CORRECTION`, `CLARIFICATION_RESPONSE`, `ADDITIONAL_INFORMATION`, `CANCEL_OR_RESET`, `AMBIGUOUS`) | `text`, Phase 1 prediction, Phase 2 entities, `ConversationState` | `TurnClassification(action, reason, confidence_rule)` | Empty/gibberish text, conflicting signals | All 7 actions across EN/HI/Hinglish |
| `correction_resolver.py` | Applies slot updates, replacements (`SUPERSEDED_BY_CORRECTION`), and partial additions while preserving unrelated valid slots | `ConversationState`, `TurnClassification`, Phase 2 entities | Updated `slots`, `state_transition_summary` | Ambiguous target slot, contradictory multi-value update | Destination swap preserves budget/duration |
| `clarification_manager.py` | Checks mandatory vs optional slots per intent, detects `AMBIGUOUS` entities, selects **one** next clarification field, processes clarification answers | `ConversationState`, `current_intent_id`, Phase 2 entities | `PendingClarification \| null`, updated `resolved_fields`/`unresolved_fields` | Max attempts exceeded, clarification cancelled/superseded | Never re-asks already-resolved slots |
| `session_manager.py` | Session creation, sliding TTL check (`now` injectable), reset, expiry isolation, idempotency (`last_idempotency_key`), optimistic concurrency (`version`) | `SessionStore` interface, `owner_id`, `now`, `idempotency_key` | `ConversationState`, `SessionLifecycleEvent` | `SessionExpiredError` (creates clean session), `ConcurrencyConflictError`, `UnauthorizedSessionAccessError` | Expiry isolation, duplicate retry, concurrent `version` mismatch |
| `orchestrator.py` | Coordinates Phase 1 -> Phase 2 -> Phase 4 pipeline and emits `Phase5Handoff` + optional `RetrievalContext` | `text_original`, `session_id`, `owner_id`, `now`, `idempotency_key` | `Phase5Handoff` | Corrupted state recovery (fail-closed reset) | End-to-end 12 workflows |

### Typed Interface Contracts

```python
class TurnAction(str, Enum):
    NEW_TOPIC = "NEW_TOPIC"
    FOLLOW_UP = "FOLLOW_UP"
    CORRECTION = "CORRECTION"
    CLARIFICATION_RESPONSE = "CLARIFICATION_RESPONSE"
    ADDITIONAL_INFORMATION = "ADDITIONAL_INFORMATION"
    CANCEL_OR_RESET = "CANCEL_OR_RESET"
    AMBIGUOUS = "AMBIGUOUS"

def process_turn(
    text_original: str,
    *,
    session_id: str,
    owner_type: str,
    owner_id: str,
    reference_datetime: datetime,
    timezone_name: str = "Asia/Kolkata",
    idempotency_key: str | None = None,
) -> Phase5Handoff: ...
```

---

## 4. Mandatory vs Optional Slots by Intent (`INTENT_TAXONOMY.md` + `schema.py`)

| Intent ID & Label | Mandatory Slots | Optional Slots |
|---|---|---|
| `I01` `CURRENT_WEATHER` | `query_location` | `weather_condition`, `temperature` |
| `I02` `WEATHER_FORECAST` | `query_location`, `travel_dates` | `weather_condition`, `duration` |
| `I03` `HEAT_RISK` | `query_location` | `travel_dates`, `activity`, `duration` |
| `I04` `TRAVEL_WEATHER` | `destination`, `travel_dates` | `origin`, `duration`, `travel_mode` |
| `I05` `PACKING_ADVICE` | `destination` | `travel_dates`, `duration`, `activity`, `weather_condition` |
| `I06` `ACTIVITY_SUGGESTION` | `query_location` (or `destination`) | `travel_dates`, `weather_condition`, `group_size`, `budget` |
| `I07` `DESTINATION_DISCOVERY` | *(none mandatory; clarify if no preferences/origin/budget/activity)* | `origin`, `travel_dates`, `duration`, `budget`, `activity`, `travel_mode` |
| `I08` `SAFETY_INFORMATION` | *(none mandatory for general guidance; `query_location` if jurisdiction-specific)* | `weather_condition`, `activity`, `query_location` |
| `I09`–`I12` | Resolved via conversation control / routing | — |

---

## 5. Deterministic State-Transition Rules

1. **Expired / Missing Session:** If `now >= expires_at` or no active session exists, mark old session `EXPIRED` and initialize a fresh `ConversationState` (`version=1`). Never carry over slots from an expired session.
2. **Idempotent Retry:** If `idempotency_key == state.last_idempotency_key`, return the cached `Phase5Handoff` without mutating `version` or slots.
3. **Cancel / Reset:** Explicit reset/cancel keywords (EN/HI/Hinglish: `"reset"`, `"cancel"`, `"start over"`, `"नया शुरू करो"`, `"cancel karo"`) clear active intent, topic, slots, and `pending_clarification`, transitioning `session_status` to `RESET` -> fresh `ACTIVE`.
4. **Clarification Response:** When `pending_clarification` is `PENDING`:
   - If user cancels or switches clearly to an unrelated domain (`I11` `OUT_OF_SCOPE` or distinct domain intent with new entities), clear `pending_clarification` and handle `CANCEL_OR_RESET` / `NEW_TOPIC`.
   - If Phase 2 extracts an entity matching `pending_clarification.field`, set `provenance = CLARIFICATION_CONFIRMED`, `status = CONFIRMED`, clear `pending_clarification`, and classify as `CLARIFICATION_RESPONSE`.
5. **Correction:** Explicit correction cues (`"actually"`, `"i meant"`, `"change to"`, `"instead"`, `"नहीं"`, `"मेरा मतलब"`, `"badal do"`) or Phase 1 `I10` (`CLARIFICATION`) update only the targeted slot(s), marking the prior value `SUPERSEDED_BY_CORRECTION` while preserving all unrelated slots.
6. **New Topic:** If Phase 1 predicts `I11` (`OUT_OF_SCOPE`) or a domain intent incompatible with `current_intent` without follow-up/reference markers, archive/clear prior task slots so old context never contaminates the new topic.
7. **Follow-up / Additional Information:** Phase 1 `I09` (`FOLLOW_UP`), pronoun references (`"there"`, `"wahan"`, `"वहाँ"`), or compatible-domain new entities (e.g., `budget` added to `TRAVEL_WEATHER`) merge into active `slots` with `STATE_INHERITED` / `USER_EXPLICIT` provenance.
8. **Ambiguous:** Phase 1 `I12` (`UNKNOWN`) or `AMBIGUOUS` entities with no resolvable anchor classify as `AMBIGUOUS` and trigger a single focused clarification without guessing.

---

## 6. End-to-End Workflows (Mermaid)

```mermaid
sequenceDiagram
    participant U as User / Backend
    participant P1 as Phase 1 Intent
    participant P2 as Phase 2 Entities
    participant SM as Session & State
    participant P4 as Phase 4 Resolvers
    participant P5 as Phase 5 Handoff

    U->>SM: Load session(session_id, owner_id, now)
    alt Session missing or now >= expires_at
        SM-->>SM: Initialize clean ConversationState (v1)
    end
    SM->>P1: predict(text_original, context_text=active_topic_summary)
    SM->>P2: extract_entities(text_original, previous_context=last_location, ref_dt=now)
    P1-->>P4: intent_prediction
    P2-->>P4: entities
    P4->>P4: Classify TurnAction & update slots / clarification
    P4->>SM: Commit state (optimistic version check + TTL slide)
    SM-->>P5: Emit Phase5Handoff(status, intent, entities, pending_clarification, retrieval_context)
```

### All 12 Required Workflows Summary
1. **New conversation:** No session -> `NEW_TOPIC`, initializes `v1`, populates extracted slots.
2. **Follow-up (`"What about tomorrow?"`):** Active `TRAVEL_WEATHER` + `E02` date -> `FOLLOW_UP`, keeps `destination=Darjeeling` (`STATE_INHERITED`), updates `travel_dates` (`USER_EXPLICIT`).
3. **User correction (`"Actually, I meant Gangtok"`):** `CORRECTION` -> `destination` becomes `"Gangtok"`, old `"Darjeeling"` marked `SUPERSEDED_BY_CORRECTION`, `budget`/`duration` preserved.
4. **Additional info (`"My budget is ₹10,000"`):** `ADDITIONAL_INFORMATION` -> adds `E09` `budget` to active trip without resetting `destination`.
5. **Missing mandatory info:** `TRAVEL_WEATHER` with `destination=Darjeeling`, missing `travel_dates` -> sets `pending_clarification(field="travel_dates")`, `session_status=AWAITING_CLARIFICATION`.
6. **Clarification response (`"Next weekend"`):** Resolves `pending_clarification.field="travel_dates"` (`CLARIFICATION_CONFIRMED`), clears pending clarification, marks `READY_FOR_PROCESSING`.
7. **New topic (`"Explain how machine learning works"`):** Phase 1 `I11` `OUT_OF_SCOPE` -> `NEW_TOPIC`, clears travel slots to prevent contamination.
8. **Session expiration:** `now >= expires_at` -> old state `EXPIRED`, fresh session created, zero slot carryover.
9. **Session reset:** `"Start over"` -> `CANCEL_OR_RESET`, clears all slots & `pending_clarification`.
10. **Ambiguous follow-up (`"What about it?"` with no clear slot):** `AMBIGUOUS` -> sets focused clarification, does not guess.
11. **Duplicate / retry message:** Matching `idempotency_key` -> returns prior `Phase5Handoff` without incrementing `version`.
12. **Concurrent updates:** Stale `version` on commit raises `ConcurrencyConflictError` -> caller reloads latest state or retries cleanly without lost updates.

---

## 7. Phase 5 Integration Contract (`Phase5Handoff` v1.0.0)

```json
{
  "schema_version": "1.0.0",
  "conversation_id": "conv_darjeeling_001",
  "turn_id": "turn_0003",
  "message_classification": "CLARIFICATION_RESPONSE",
  "handoff_status": "READY_FOR_PROCESSING",
  "current_intent_id": "I04",
  "current_intent_label": "TRAVEL_WEATHER",
  "resolved_entities": {"destination": "Darjeeling", "travel_dates": "2027-01-09"},
  "missing_fields": [],
  "pending_clarification": null,
  "retrieval_context": {"country_code": "IN", "region": "WB", "requires_jurisdiction_specific_guidance": false},
  "state_transition_summary": {"previous_version": 2, "new_version": 3, "updated_slots": ["travel_dates"], "cleared_slots": []},
  "error": null
}
```

Phase 5 distinguishes downstream actions strictly via `handoff_status`:
- `READY_FOR_PROCESSING` — all mandatory slots resolved; Phase 5 may invoke backend APIs / Phase 3 `HybridRetriever` (preserving `P3-CR-02` eligibility checks).
- `AWAITING_CLARIFICATION` — `pending_clarification` is populated; Phase 5 renders only the focused clarification prompt.
- `NEW_TOPIC_OUT_OF_SCOPE` — `I11` `OUT_OF_SCOPE`; Phase 5 returns polite domain-scope boundary.
- `CANCELLED_OR_RESET` — `CANCEL_OR_RESET`; Phase 5 confirms reset.
- `AMBIGUOUS_REQUEST` — `AMBIGUOUS`; Phase 5 asks disambiguation prompt.

---

## 8. Session Lifecycle, TTL, Security & Reliability

- **Persistence (`ADR-0018`, `Approved` — Bounded):** Python `ml/src/conversation/` defines an injectable `SessionStore` protocol/interface with `InMemorySessionStore` for **deterministic unit tests and local development only** (not durable production persistence). No Redis or direct Python-to-MongoDB coupling is approved. Durable persistence ownership, production storage technology, and the backend-to-ML persistence protocol remain **explicitly deferred** pending `ADR-0003` and `ADR-0004` approval.
- **TTL & Clarification Policy (`ADR-0019`, `Approved`):** Configurable `sliding_ttl_seconds = 1800`, `max_session_lifetime_seconds = 86400`, and `max_clarification_attempts = 2` (configured in one central policy config, not hardcoded across modules). Runtime expiry rule: `expires_at = min(last_active_at + sliding_ttl_seconds, created_at + max_session_lifetime_seconds)`, expired when `now >= expires_at` even if persistent-store cleanup has not run. After `2` unsuccessful attempts for the same pending clarification, stop repeating the same prompt and return a bounded unresolved/ambiguous outcome. Durable cleanup/TTL-index mechanisms remain deferred pending `ADR-0003`/`ADR-0004`.
- **Security & Privacy:** Every state read/write enforces `(owner_type, owner_id)` matching (`UnauthorizedSessionAccessError` on mismatch). Never store passwords, JWTs, or Taap Chetna `HeatHealthProfile` fields in `ConversationState`. Logs emit `conversation_id`, `turn_id`, `TurnAction`, and `version` only — never raw user utterances.

---

## 9. Sub-Milestone Implementation Roadmap

| Sub-Milestone | Scope | Inputs | Outputs | Exit Criteria |
|---|---|---|---|---|
| **Phase 4.1** | Conversation State Schema & Validator *(Implemented & verified `2027-01-01`; schemas & validation only — no durable store)* | `PHASE4_CONVERSATION_STATE_SCHEMA.md`, `ADR-0018`, `ADR-0019` | `ml/src/conversation/schemas.py`, `state_validator.py`, `ml/tests/test_phase4_schemas_and_validator.py` | 100% schema/provenance/version validation tests pass (`22/22` passed) |
| **Phase 4.2** | Follow-up & Correction Resolver *(Implemented & verified `2027-01-01`; pure resolvers only — no clarification/session mutation)* | Phase 1 & 2 contracts + 4.1 | `ml/src/conversation/followup_resolver.py`, `correction_resolver.py`, `ml/tests/test_phase4_followup_and_correction.py` | All 7 `TurnAction` classes & slot-preservation tests pass (`13/13` passed) |
| **Phase 4.3** | Clarification Manager *(Implemented & verified `2027-01-01`; pure selection/response & ADR-0019 2-attempt cap — no session/TTL/prompt rendering)* | Intent mandatory-slot matrix + 4.2 | `ml/src/conversation/clarification_manager.py`, `ml/tests/test_phase4_clarification_manager.py` | Single-question, answer-resolution, and max-attempt tests pass (`12/12` passed) |
| **Phase 4.4** | Session Lifecycle, TTL & Concurrency *(Implemented & hardened `2027-01-01`; `SessionStore` Protocol + `InMemorySessionStore` only — durable persistence deferred)* | `ADR-0018`, `ADR-0019` | `ml/src/conversation/session_manager.py`, `ml/tests/test_phase4_session_manager.py` | Expiry isolation, reset, idempotency, and CAS concurrency tests pass (`28/28` passed) |
| **Phase 4.5** | Orchestrator, Phase 5 Handoff & Multi-Turn Eval | 4.1–4.4 + `PHASE4_MULTITURN_TEST_PLAN.md` | `orchestrator.py`, multi-turn eval suite & report | All multi-turn scenarios & Phase 1/2/3 regression tests pass |

### Phase 4.3 Implementation Invariants & Phase 4.5 Caller Obligations
- **Inferred Slots (`SlotStatus.INFERRED`) under Schema `1.0.0`:** `state_validator.py` restricts `unresolved_fields` to `MISSING` or `AMBIGUOUS` slots only; an `INFERRED` slot is not placed in `unresolved_fields`. Instead, unresolved inferred values are represented by `SlotStatus.INFERRED` in `state.slots` and by `ClarificationResponseResult.unresolved_field`. Phase 4.5 must check `state.slots` statuses (not only `unresolved_fields`) when verifying readiness.
- **`I06` (`ACTIVITY_SUGGESTION`) Alternative Location Rule:** Satisfied if either `query_location` or `destination` is `CONFIRMED`; if `query_location` is absent and `destination` is `AMBIGUOUS`/`INFERRED`, `select_clarification` targets `destination` directly to preserve existing candidates rather than discarding them.
- **Phase 4.5 Caller Obligation on `MAX_ATTEMPTS_REACHED`:** `ConversationState` (`1.0.0`) has no durable clarification-exhaustion marker. `MAX_ATTEMPTS_REACHED` is a terminal caller control signal: Phase 4.5 must return a bounded unresolved outcome and **must not** immediately re-invoke `select_clarification()` for the same active task/field unless the user starts a genuinely new task/topic or explicitly restarts clarification. Phase 4.5 must enforce this invariant in end-to-end orchestration tests.

### Phase 4.4 Session Lifecycle & In-Memory Store Contract
- **`SessionStore` & `InMemorySessionStore` (`ADR-0018`):** `SessionStore` defines `create`, `get`, `compare_and_swap` (enforcing `new_record.state.session_id == session_id`), and atomic `rotate_session` over `StoredSessionRecord(state, cached_handoff)`. `rotate_session` enforces terminal old status (`EXPIRED`/`RESET`/`CLOSED`), preserves old session identity (`owner_type`, `owner_id`, `conversation_id`, `created_at`), increments terminal `version` to `expected_version + 1`, requires `last_idempotency_key is None` and `cached_handoff is None` on the terminal record, and requires an `ACTIVE` v1 replacement with matching owner before mutating either record under `RLock`. `InMemorySessionStore` is for unit tests/local dev only (**not** durable across process restarts).
- **Owner Isolation & Terminal Guard:** Every `load_session`, `commit_turn`, and `reset_session` enforces `(owner_type, owner_id)` (`UnauthorizedSessionAccessError` on mismatch) and rejects already-terminal (`RESET`/`CLOSED`/`EXPIRED`) sessions (`SessionError`). `commit_turn` also rejects terminal `candidate_state.session_status` (`RESET`/`CLOSED`/`EXPIRED`).
- **TTL, Atomic Rollover & Reset (`ADR-0019`):** `load_session` does not slide TTL. `commit_turn` enforces `expires_at = min(last_active_at + sliding_ttl_seconds, created_at + max_session_lifetime_seconds)` (`1800s`/`86400s` defaults). At `now >= expires_at` (including `created_at + 86400s`), rollover and `reset_session` both execute via atomic `rotate_session` (checking `expected_version` and replacement ID uniqueness before any mutation), clearing all task context and replay cache and creating a clean `ACTIVE` v1 replacement. `reset_session` has no `idempotency_key` parameter and does not store replay metadata on either the terminal `RESET` record or the replacement `ACTIVE` record.
- **Bounded Idempotency & CAS:** `StoredSessionRecord` caches at most the **single most recently committed** `(last_idempotency_key, Phase5Handoff)` atomically with state updates (`IDEMPOTENT_REPLAY` or `IDEMPOTENT_REPLAY_NO_PAYLOAD` without sliding TTL or incrementing version). An unkeyed commit (`idempotency_key=None`) clears both `last_idempotency_key` and `cached_handoff`. This is in-memory only and non-durable.

---

## 10. Approved & Open Decisions

- **`ADR-0018` (`Approved` — Bounded, `2027-01-01`):** Python `SessionStore` protocol + `InMemorySessionStore` for unit tests/local dev approved; durable persistence owner, production storage technology, and backend-to-ML persistence protocol remain **deferred** pending `ADR-0003` & `ADR-0004`.
- **`ADR-0019` (`Approved`, `2027-01-01`):** `sliding_ttl_seconds = 1800`, `max_session_lifetime_seconds = 86400`, `max_clarification_attempts = 2`, and runtime expiry `now >= expires_at` approved; durable cleanup mechanism deferred.
- **Open — `ADR-0003` & `ADR-0004` (`Proposed`):** Required before selecting or implementing durable production session persistence.
- **Open — Evaluation Thresholds:** Target acceptance thresholds in `PHASE4_MULTITURN_TEST_PLAN.md` still require Product Owner approval before Phase 4.5 sign-off.
