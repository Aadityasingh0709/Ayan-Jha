# ADR-0019: Conversation Session TTL, Expiration & Clarification Limits

- **ADR Number:** `ADR-0019`
- **Title:** Configurable Sliding/Absolute Session TTL and Bounded Clarification Attempts
- **Date:** 2027-01-01
- **Status:** `Proposed`
- **Owner / Approver:** Product Owner (pending formal sign-off)
- **Related PRD Requirements:** `FR-011`, `FR-012`, `FR-013`

## 1. Context
Multi-turn conversations require clear expiration boundaries so stale weather/travel context does not silently contaminate a later session, while avoiding arbitrary hardcoded timeouts.

## 2. Problem
What TTL, expiration, and clarification-retry policies should govern Phase 4 conversation sessions?

## 3. Options Considered
- **Option A:** Configurable `sliding_ttl_seconds` (proposed default `1800`s / 30 min), `max_session_lifetime_seconds` (proposed default `86400`s / 24h), and `max_clarification_attempts` (proposed default `2`), evaluated against an injectable `now` clock and backed by MongoDB TTL cleanup + explicit runtime expiry check (`now >= expires_at`).
- **Option B:** Indefinite sessions with no TTL or unconfigured hardcoded timeouts.

## 4. Decision
**Proposed (Pending owner approval):** Option A — Use configurable `sliding_ttl_seconds` (proposed `1800`s), `max_session_lifetime_seconds` (proposed `86400`s), and `max_clarification_attempts` (proposed `2`), with fail-closed runtime expiry checks (`now >= expires_at` -> clean `v1` session).

## 5. Reasons
Runtime expiry checks guarantee zero stale carryover even before background MongoDB TTL sweeps run, while configurable parameters allow Product Owner tuning without code rewrites.

## 6. Consequences
- **Positive:** Deterministic expiry testing with injectable `now`; bounded clarification loops; zero stale slot leakage.
- **Negative / Trade-offs:** Users returning after 30 minutes of inactivity must restate trip context (intentional safety trade-off).

## 7. Security & Privacy Implications
Limits retention window of transient conversation slots and supports explicit user-triggered `CANCEL_OR_RESET` deletion.

## 8. Alternatives Rejected
Indefinite session retention (Option B).

## 9. Related Decisions
`ADR-0015`, `ADR-0018`.

## 10. References
`ml/docs/PHASE4_CONVERSATION_MANAGEMENT_PLAN.md`, `ml/docs/PHASE4_CONVERSATION_STATE_SCHEMA.md`.
