# ADR-0009: Shakti Assistant Scope & Architecture

- **ADR Number:** `ADR-0009`
- **Title:** Unified Domain-Specific Shakti Using Traditional ML, NLP, BM25 & Deterministic Rules
- **Date:** 2026-12-29
- **Status:** `Proposed`
- **Owner / Approver:** Product Owner (pending formal sign-off)
- **Related PRD Requirements:** `FR-001`–`FR-013`

## 1. Context
Taap Chetna's Shakti uses Ollama or Groq LLMs. The unified platform requires a lightweight, student-feasible assistant without paid/hosted LLM dependencies.

## 2. Problem
What should Shakti's domain scope and technical architecture be?

## 3. Options Considered
- **Option A:** Unified, domain-specific assistant (Weather, Heat-Health, Travel, Packing, Activity) using traditional ML, lightweight NLP, BM25, deterministic rules, and templates — with **no hosted LLM APIs, no Ollama, and no custom LLM training**.
- **Option B:** Retain Ollama/Groq LLM inference.

## 4. Decision
**Proposed (Pending owner approval):** Option A — Build Shakti as a unified, domain-specific assistant using traditional ML, lightweight NLP, BM25 retrieval, deterministic rules, and templates (no LLMs/Ollama).

## 5. Reasons
Eliminates LLM hosting/API costs and hallucination risks while fitting the 6-phase `ml/` roadmap (`ml/phase_plan.md`).

## 6. Consequences
- **Positive:** Deterministic grounding, low latency, zero external LLM cost.
- **Negative / Trade-offs:** Requires curated EN/HI/Hinglish intent/entity datasets and structured response templates.

## 7. Security & Privacy Implications
Eliminates third-party LLM data-sharing risks; still requires strict input validation and backend-sourced facts.

## 8. Alternatives Rejected
Ollama/Groq LLM dependency (Option B).

## 9. Related Decisions
`ADR-0003`, `ADR-0007`.

## 10. References
`ml/README.md`, `ml/phase_plan.md`.
