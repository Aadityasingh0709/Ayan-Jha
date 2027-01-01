# Shakti ML Phase 4 — Conversation State Schema Specification

**Schema Version:** `1.0.0`  
**Status:** `AUTHORIZED / IMPLEMENTATION BASELINE — PHASE 4.1` *(Phase 4.1 schemas & validation authorized; Phase 4.2–4.5 & Phase 4.5 evaluation thresholds remain pending)*
**Scope:** Deterministic multi-turn conversation state for `ml/src/conversation/` (no raw-history substitution, no sensitive health-profile persistence without explicit consent).

---

## 1. State Separation Model

Phase 4 separates conversation data into four distinct layers so transient turn signals and sensitive metadata never contaminate active task slots:

| Layer | Lifetime | What Belongs Here |
|---|---|---|
| **1. Current Turn Input/Output** | Single request/response | Raw `text_original`, `turn_id`, `idempotency_key`, Phase 1 `intent_prediction`, Phase 2 `entities`, Phase 4 `message_classification`, `state_transition_summary` |
| **2. Active Conversation State** | Active session up to `expires_at` | `conversation_id`, `current_intent`, `previous_intent`, `current_topic`, `slots` (origin, destination, query_location, travel_dates, duration, weather_condition, temperature, travel_mode, activity, group_size, budget), `pending_clarification`, `resolved_fields`, `unresolved_fields`, `last_context_summary` |
| **3. Session Metadata** | Session lifecycle | `session_id`, `owner_identity` (`user_id` or `anonymous_session_id`), `session_status`, `version` (optimistic concurrency), `created_at`, `updated_at`, `last_active_at`, `expires_at`, `policy_config_ref` / configurable TTL policy (`ADR-0019`), `schema_version` |
| **4. Bounded Turn Audit Summary (Optional)** | Bounded window (e.g., last `N` turn IDs / classifications; **no raw health text**) | `recent_turn_ids`, `last_idempotency_key`, `last_response_status` — used solely for duplicate/idempotency detection and safe debugging |

---

## 2. Field Definitions

| Field | Data Type | Required | Validation Rules | Example Value | Purpose | Expiration / Retention |
|---|---|---|---|---|---|---|
| `conversation_id` | `string` | Required | Non-empty, URL-safe (`^[a-zA-Z0-9_-]{8,64}$`) | `"conv_01jh9x2a"` | Unique conversation identifier | Retained until session purge / deletion |
| `session_id` | `string` | Required | Non-empty, URL-safe (`^[a-zA-Z0-9_-]{8,64}$`) | `"sess_99ab12cd"` | Session boundary identifier | Cleared on reset/expiry |
| `owner_type` | `enum` | Required | `AUTHENTICATED_USER` \| `ANONYMOUS_SESSION` | `"AUTHENTICATED_USER"` | Enforces user/session isolation | Retained with session |
| `owner_id` | `string` | Required | Non-empty; must match authenticated `req.user.id` or signed anonymous token | `"usr_42"` | Prevents cross-user state access | Never logged in plaintext |
| `session_status` | `enum` | Required | `ACTIVE` \| `AWAITING_CLARIFICATION` \| `EXPIRED` \| `RESET` \| `CLOSED` | `"ACTIVE"` | Controls lifecycle transitions | Transitions to `EXPIRED` past `expires_at` |
| `version` | `integer` | Required | Monotonic `>= 1` | `4` | Optimistic concurrency control (`CAS`) | Incremented on every committed turn |
| `current_intent` | `string \| null` | Optional | Must be `I01`–`I12` label from `INTENT_TAXONOMY.md` or `null` | `"TRAVEL_WEATHER"` | Active task intent | Cleared on `NEW_TOPIC` or `CANCEL_OR_RESET` |
| `current_intent_id` | `string \| null` | Optional | `I01`–`I12` or `null` | `"I04"` | Canonical Phase 1 intent ID | Cleared on `NEW_TOPIC` or `CANCEL_OR_RESET` |
| `previous_intent` | `string \| null` | Optional | Canonical Phase 1 intent label or `null` | `"CURRENT_WEATHER"` | Tracks prior task for transition audit | Cleared on `RESET` |
| `current_topic` | `string \| null` | Optional | Slug `^[a-z0-9_]{1,64}$` or `null` | `"trip_to_darjeeling"` | Human-readable active task key | Cleared on `NEW_TOPIC` or `CANCEL_OR_RESET` |
| `slots` | `object<string, SlotValue>` | Required | Keys restricted to canonical slot names (Section 3) | See Section 5 | Structured entity/preference state | Superseded on correction; cleared on `NEW_TOPIC`/`RESET` |
| `resolved_fields` | `list[string]` | Required | Subset of `slots` keys with `status` == `CONFIRMED` (clarification-confirmed provenance uses `CLARIFICATION_CONFIRMED`) | `["destination", "budget"]` | Fast lookup for Phase 5 & clarification | Recomputed on every turn |
| `unresolved_fields` | `list[string]` | Required | Subset of mandatory/ambiguous slot keys | `["travel_dates"]` | Tracks missing/ambiguous slots | Recomputed on every turn |
| `pending_clarification` | `PendingClarification \| null` | Optional | Structured object when `session_status == AWAITING_CLARIFICATION` | `{"field": "travel_dates", ...}` | Tracks single active clarification question | Cleared once answered, cancelled, or superseded |
| `retrieval_context` | `object` | Required | Matches `RetrievalContext` (`country_code`, `region`, `requires_jurisdiction_specific_guidance`) | `{"country_code": "IN", "region": null}` | Safe structured handoff to Phase 3 | Updated when location resolves |
| `last_idempotency_key` | `string \| null` | Optional | Max 128 chars | `"turn_req_7781"` | Prevents duplicate turn mutation on retries | Overwritten by latest turn |
| `last_turn_id` | `string \| null` | Optional | Non-empty turn ID | `"turn_0004"` | Traceability to latest turn | Overwritten by latest turn |
| `created_at` | `string (ISO-8601 UTC)` | Required | Valid UTC timestamp | `"2027-01-01T10:00:00+00:00"` | Audit creation time | Immutable |
| `updated_at` | `string (ISO-8601 UTC)` | Required | `>= created_at` | `"2027-01-01T10:05:12+00:00"` | Last state mutation time | Updated on commit |
| `last_active_at` | `string (ISO-8601 UTC)` | Required | `>= created_at` | `"2027-01-01T10:05:12+00:00"` | Sliding TTL anchor | Updated on valid activity |
| `expires_at` | `string (ISO-8601 UTC)` | Required | `> last_active_at` | `"2027-01-01T10:35:12+00:00"` | Hard TTL expiration boundary (`now >= expires_at` is expired) | `min(last_active_at + sliding_ttl_seconds, created_at + max_session_lifetime_seconds)` per `ADR-0019` policy config |
| `schema_version` | `string` | Required | SemVer `^\d+\.\d+\.\d+$` | `"1.0.0"` | Schema migration compatibility | Updated on migration |

---

## 3. Slot Value & Provenance Contract

Every slot inside `slots` uses a uniform `SlotValue` structure mapped from Phase 2 `ENTITY_TYPES` (`E01`–`E09`):

| Slot Key | Phase 2 Source (`ENTITY_TYPES` / `semantic_role`) | Value Type |
|---|---|---|
| `query_location` | `E01` (`WEATHER_QUERY_LOCATION`) | `string` |
| `origin` | `E01` (`ORIGIN`) | `string` |
| `destination` | `E01` (`DESTINATION`) | `string` |
| `travel_dates` | `E02` (`DATE_TIME`) | `string \| object` (`start`, `end`, `iso_date`) |
| `duration` | `E03` (`DURATION`) | `object` (`value`, `unit`) |
| `weather_condition` | `E04` (`WEATHER_CONDITION`) | `string` |
| `temperature` | `E05` (`TEMPERATURE`) | `object` (`value`, `unit`) |
| `travel_mode` | `E06` (`TRAVEL_MODE`) | `string` |
| `activity` | `E07` (`ACTIVITY`) | `string` |
| `group_size` | `E08` (`GROUP_SIZE`) | `integer` |
| `budget` | `E09` (`BUDGET`) | `object` (`amount`, `currency`) |

### `SlotValue` Fields & Provenance Rules
- `value`: Normalized value (or `null` when `MISSING`).
- `status`: `CONFIRMED` | `INFERRED` | `AMBIGUOUS` | `MISSING` | `SUPERSEDED`.
- `provenance`:
  - `USER_EXPLICIT` — explicitly stated by the user in a message.
  - `CLARIFICATION_CONFIRMED` — confirmed by the user in response to a clarification prompt.
  - `STATE_INHERITED` — carried over from an earlier turn in the same active task.
  - `DETERMINISTIC_INFERRED` — derived deterministically (e.g., pronoun resolution `"there"` / `"wahan"`). **Never treated as `USER_EXPLICIT`.**
  - `SUPERSEDED_BY_CORRECTION` — replaced by a newer user correction (retained only in `superseded_history` if needed for audit, never active).
- `source_turn_id`: Turn ID where this value was last set or confirmed.
- `updated_at`: ISO-8601 UTC timestamp.
- `candidates`: Optional list of candidate values when `status == AMBIGUOUS`.

---

## 4. `PendingClarification` Object

- `clarification_id`: `string`
- `field`: canonical slot key (e.g., `"travel_dates"`, `"destination"`, `"query_location"`)
- `reason`: `MISSING_MANDATORY` | `AMBIGUOUS_ENTITY` | `UNRESOLVED_REFERENCE`
- `candidates`: `list[Any]` (populated when `reason == AMBIGUOUS_ENTITY`)
- `status`: `PENDING` | `ANSWERED` | `CANCELLED` | `TIMED_OUT`
- `asked_at`: ISO-8601 UTC timestamp
- `attempts`: `integer` (`>= 1`, bounded by configurable `max_clarification_attempts` from `ADR-0019` policy config, default `2`)

---

## 5. Serialized Example State Object

```json
{
  "conversation_id": "conv_darjeeling_001",
  "session_id": "sess_user42_01",
  "owner_type": "AUTHENTICATED_USER",
  "owner_id": "usr_42",
  "session_status": "AWAITING_CLARIFICATION",
  "version": 2,
  "current_intent": "TRAVEL_WEATHER",
  "current_intent_id": "I04",
  "previous_intent": null,
  "current_topic": "trip_to_darjeeling",
  "slots": {
    "destination": {
      "value": "Darjeeling",
      "status": "CONFIRMED",
      "provenance": "USER_EXPLICIT",
      "source_turn_id": "turn_0001",
      "updated_at": "2027-01-01T10:00:00+00:00",
      "candidates": []
    },
    "travel_dates": {
      "value": null,
      "status": "MISSING",
      "provenance": null,
      "source_turn_id": null,
      "updated_at": "2027-01-01T10:00:00+00:00",
      "candidates": []
    },
    "budget": {
      "value": {"amount": 10000, "currency": "INR"},
      "status": "CONFIRMED",
      "provenance": "USER_EXPLICIT",
      "source_turn_id": "turn_0002",
      "updated_at": "2027-01-01T10:01:10+00:00",
      "candidates": []
    }
  },
  "resolved_fields": ["destination", "budget"],
  "unresolved_fields": ["travel_dates"],
  "pending_clarification": {
    "clarification_id": "clr_0001",
    "field": "travel_dates",
    "reason": "MISSING_MANDATORY",
    "candidates": [],
    "status": "PENDING",
    "asked_at": "2027-01-01T10:01:10+00:00",
    "attempts": 1
  },
  "retrieval_context": {
    "country_code": "IN",
    "region": "WB",
    "requires_jurisdiction_specific_guidance": false
  },
  "last_idempotency_key": "req_0002",
  "last_turn_id": "turn_0002",
  "created_at": "2027-01-01T10:00:00+00:00",
  "updated_at": "2027-01-01T10:01:10+00:00",
  "last_active_at": "2027-01-01T10:01:10+00:00",
  "expires_at": "2027-01-01T10:31:10+00:00",
  "schema_version": "1.0.0"
}
```
