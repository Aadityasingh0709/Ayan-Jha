# ADR-0018: Conversation State Persistence & Storage Abstraction

- **ADR Number:** `ADR-0018`
- **Title:** Bounded Storage Abstraction — Injectable Python `SessionStore` Interface (Durable Persistence Deferred)
- **Date:** 2027-01-01
- **Status:** `Approved` *(Bounded approval only — see Decision & Consequences)*
- **Owner / Approver:** Product Owner (`2027-01-01`)
- **Related PRD Requirements:** `FR-011`, `FR-012`, `FR-013`

## 1. Context
Phase 4 introduces stateful multi-turn conversation management in `ml/src/conversation/`. `ADR-0003` (Node.js 20 + Express + internal Python FastAPI) and `ADR-0004` (MongoDB + Mongoose) remain `Proposed` and have not yet been formally approved.

## 2. Problem
How should the Python conversation-management layer manage session state across Phase 4.1–4.5 without prematurely committing to a production database, backend framework, or unapproved infrastructure?

## 3. Options Considered
- **Option A (Modified — Bounded Approval):** Define an injectable `SessionStore` protocol/interface in `ml/src/conversation/` with an `InMemorySessionStore` implementation for deterministic unit tests and local development only, while explicitly deferring durable persistence ownership, production storage technology, and the backend-to-ML persistence protocol until `ADR-0003` and `ADR-0004` are separately reviewed and approved.
- **Option B:** Couple Python directly to MongoDB/Mongoose, Express, or Redis, or treat Node.js/MongoDB persistence as already approved.

## 4. Decision
**Approved (Bounded Decision — Product Owner, `2027-01-01`):** Modified Option A:
1. The Python conversation engine under `ml/src/conversation/` must remain independent of any specific durable database or backend framework.
2. Python defines an injectable `SessionStore` protocol/interface.
3. An `InMemorySessionStore` may be used for **deterministic unit tests and local development only** — it is **not** durable production persistence.
4. Conversation state models, validators, resolvers, and orchestration must operate against the `SessionStore` interface/contracts rather than coupling directly to MongoDB, Mongoose, Redis, Express, or any other storage technology.
5. No Redis service or direct Python-to-MongoDB persistence is approved by this decision.
6. **Phase 4.1** (schemas and state validation) may proceed without selecting or implementing durable persistence.

> **Explicit Scope Limitation (Deferred):** The final durable-persistence owner, production storage technology, and backend-to-ML persistence protocol are **explicitly deferred** until `ADR-0003` and `ADR-0004` are separately reviewed and approved. Neither MongoDB/Mongoose nor Node.js persistence ownership is approved by `ADR-0018`.

## 5. Reasons
Decouples Phase 4.1–4.5 development and deterministic unit testing from pending platform infrastructure decisions (`ADR-0003`, `ADR-0004`) while preventing premature infrastructure dependencies (such as Redis).

## 6. Consequences
- **Positive:** Phase 4.1 (`schemas.py`, `state_validator.py`) and deterministic unit tests can proceed immediately with zero database or backend coupling.
- **Negative / Trade-offs:** `InMemorySessionStore` is non-durable; production deployment remains blocked until `ADR-0003` and `ADR-0004` are approved and a durable `SessionStore` adapter/protocol is implemented.

## 7. Security & Privacy Implications
`owner_type` + `owner_id` authorization must be enforced on every `SessionStore` read/write (`UnauthorizedSessionAccessError` on mismatch). Sensitive `HeatHealthProfile` data, passwords, and authentication tokens must never be stored in `ConversationState`.

## 8. Alternatives Rejected
Direct Python-to-MongoDB coupling, introducing Redis, or treating Node.js/MongoDB persistence as approved prior to `ADR-0003`/`ADR-0004` sign-off (Option B).

## 9. Related Decisions
`ADR-0003` (`Proposed`), `ADR-0004` (`Proposed`), `ADR-0009` (`Proposed`), `ADR-0019` (`Approved`).

## 10. References
`ml/docs/PHASE4_CONVERSATION_MANAGEMENT_PLAN.md`, `ml/docs/PHASE4_CONVERSATION_STATE_SCHEMA.md`.
