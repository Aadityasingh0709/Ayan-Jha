# ADR-0019: Conversation Session TTL, Expiration & Clarification Limits

- **ADR Number:** `ADR-0019`
- **Title:** Configurable Sliding/Absolute Session TTL and Bounded Clarification Attempts
- **Date:** 2027-01-01
- **Status:** `Approved`
- **Owner / Approver:** Product Owner (`2027-01-01`)
- **Related PRD Requirements:** `FR-011`, `FR-012`, `FR-013`

## 1. Context
Multi-turn conversations require clear runtime expiration boundaries and bounded clarification retries so stale weather/travel context does not silently contaminate a later session and clarification prompts do not loop indefinitely.

## 2. Problem
What runtime TTL, expiration formula, and clarification-retry policies should govern Phase 4 conversation sessions?

## 3. Options Considered
- **Option A:** Configurable `sliding_ttl_seconds = 1800` (30 minutes of inactivity), `max_session_lifetime_seconds = 86400` (24 hours maximum lifetime from session creation), and `max_clarification_attempts = 2`, enforced at runtime using an injectable `now` clock.
- **Option B:** Indefinite sessions with no TTL or unconfigured hardcoded timeouts.

## 4. Decision
**Approved (Product Owner, `2027-01-01`):** Option A with these exact configurable defaults:
- `sliding_ttl_seconds = 1800` (30 minutes of inactivity)
- `max_session_lifetime_seconds = 86400` (24 hours maximum lifetime from session creation)
- `max_clarification_attempts = 2`

### Runtime Expiry Rule
`expires_at = min(last_active_at + sliding_ttl_seconds, created_at + max_session_lifetime_seconds)`

- A session is expired when `now >= expires_at`.
- Runtime checks must enforce expiry even if persistent-store TTL cleanup has not run.
- These values must remain configurable in a single policy configuration; do **not** hardcode them across multiple modules.

### Clarification Attempt Semantics
- `max_clarification_attempts = 2` means a maximum of **two unsuccessful user responses** for the same pending clarification field/task.
- After the second unsuccessful attempt, stop repeating the same clarification and return a bounded unresolved/ambiguous outcome for downstream handling.
- A successfully resolved field clears its pending clarification and its attempt counter.
- A new, distinct pending clarification has its own counter.

> **Scope Note:** This decision approves the runtime TTL and clarification policy only. Any durable database TTL index or backend cleanup mechanism depends on the later persistence decision (`ADR-0003`, `ADR-0004`, `ADR-0018`).

## 5. Reasons
Runtime expiry checks guarantee zero stale carryover even before background store cleanup runs, while configurable defaults allow tuning without code rewrites.

## 6. Consequences
- **Positive:** Deterministic expiry testing with injectable `now`; bounded clarification loops; zero stale slot leakage.
- **Negative / Trade-offs:** Users returning after 30 minutes of inactivity or 24 hours total must start a fresh session (intentional safety trade-off).

## 7. Security & Privacy Implications
Limits retention window of transient conversation slots and supports explicit user-triggered `CANCEL_OR_RESET` deletion.

## 8. Alternatives Rejected
Indefinite session retention (Option B).

## 9. Related Decisions
`ADR-0015` (`NEEDS REVIEW`), `ADR-0018` (`Approved` — bounded).

## 10. References
`ml/docs/PHASE4_CONVERSATION_MANAGEMENT_PLAN.md`, `ml/docs/PHASE4_CONVERSATION_STATE_SCHEMA.md`, `ml/docs/PHASE4_MULTITURN_TEST_PLAN.md`.
