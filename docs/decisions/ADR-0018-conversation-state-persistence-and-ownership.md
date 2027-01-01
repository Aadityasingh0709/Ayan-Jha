# ADR-0018: Conversation State Persistence & Ownership Boundary

- **ADR Number:** `ADR-0018`
- **Title:** Hybrid State Ownership — Stateless/Store-Injected Python Conversation Engine with Backend-Owned MongoDB Persistence
- **Date:** 2027-01-01
- **Status:** `Proposed`
- **Owner / Approver:** Product Owner (pending formal sign-off)
- **Related PRD Requirements:** `FR-011`, `FR-012`, `FR-013`

## 1. Context
Phase 4 introduces stateful multi-turn conversation management in `ml/src/conversation/`. Per `ADR-0003` (Node.js 20 + Express + internal Python FastAPI) and `ADR-0004` (MongoDB + Mongoose), no Node.js backend or Redis service exists in `Ayan-Jha` yet.

## 2. Problem
Where should active `ConversationState` be persisted, and how should ownership be divided between the Node.js backend and the Python ML service without introducing unnecessary infrastructure (such as Redis)?

## 3. Options Considered
- **Option A:** Python `ml/src/conversation/` defines a `SessionStore` protocol (`InMemorySessionStore` for standalone ML tests), while the Node.js Backend owns durable MongoDB (`conversation_sessions` collection with TTL index) persistence and passes/commits state with optimistic `version` checks across the internal FastAPI boundary.
- **Option B:** Python FastAPI connects directly to MongoDB or introduces Redis for session state.

## 4. Decision
**Proposed (Pending owner approval):** Option A — Python `ml/src/conversation/` operates via an injectable `SessionStore` interface (`InMemorySessionStore` for unit/integration tests), and the Node.js Backend owns durable MongoDB persistence, auth/session binding (`owner_type`, `owner_id`), and concurrency enforcement.

## 5. Reasons
Preserves `ADR-0003`'s single-backend data-ownership boundary, avoids adding Redis or duplicate MongoDB drivers in Python for a student-led MVP, and keeps Phase 4 fully testable in Python without running MongoDB.

## 6. Consequences
- **Positive:** Zero new infrastructure; clean separation of NLP/state-transition logic from database I/O; deterministic unit testing.
- **Negative / Trade-offs:** Backend ↔ FastAPI contract must carry `ConversationState` (or session handle) cleanly and enforce optimistic `version` checks.

## 7. Security & Privacy Implications
`owner_type` + `owner_id` authorization is enforced in both Backend middleware and `session_manager.py`. Sensitive `HeatHealthProfile` data must never be stored in `ConversationState`.

## 8. Alternatives Rejected
Direct Python-to-MongoDB coupling or adding Redis (Option B) without demonstrated scale need.

## 9. Related Decisions
`ADR-0003`, `ADR-0004`, `ADR-0009`, `ADR-0019`.

## 10. References
`ml/docs/PHASE4_CONVERSATION_MANAGEMENT_PLAN.md`, `ml/docs/PHASE4_CONVERSATION_STATE_SCHEMA.md`.
