# ML Workspace — Shakti Conversational Intelligence

This `ml/` workspace is the dedicated development area for all machine learning, lightweight NLP, retrieval, and domain-specific conversational intelligence (**Shakti**) in the **Unified Weather & Travel Platform**.

> **Important:** This workspace is distinct from the original Taap Chetna repository (`https://github.com/Aadityasingh0709/taap-chetna`). Do **not** copy old Taap Chetna model weights, datasets, or files here without explicit approval and a documented reason.

---

## Shakti Scope & Technology Constraints

Shakti is a **small, domain-specific conversational intelligence system** limited to:
1. Weather
2. Heat-health
3. Travel and destination assistance
4. Packing and activity recommendations

**Non-negotiable constraints:**
- **No** locally hosted LLMs, **no** Ollama, **no** hosted/paid LLM APIs, and **no** custom LLM training.
- Uses traditional ML, lightweight NLP, rule/dictionary entity extraction, BM25 retrieval, deterministic conversation-state management, and template-based response generation.
- **Integration boundary:** Frontend → Node.js Backend → Python FastAPI ML service (internal only). Shakti must never invent weather, alerts, route safety, or crowd counts; it requests verified data from the Node.js Backend.

---

## Six Sequential Development Phases

1. **Phase 1 — Intent Classification** (EN/HI/Hinglish intents, TF-IDF, Logistic Regression & Linear SVM, out-of-domain handling)
2. **Phase 2 — Entity Extraction** (location, destination, date, duration, activity, preferences, normalisation)
3. **Phase 3 — Knowledge Retrieval** (trusted sources, cleaning, BM25 baseline; embeddings only if justified by evaluation)
4. **Phase 4 — Conversation Management** (state, follow-ups, corrections, clarifications, session TTL)
5. **Phase 5 — Response Generation Engine** (EN/HI/Hinglish templates, Backend data integration, honest unavailable states)
6. **Phase 6 — Testing and Evaluation** (independent test sets, typos/language variants, E2E latency & correctness)

---

## Directory Responsibilities

| Path | Purpose |
|---|---|
| `phase_plan.md` | Master 6-phase roadmap, tasks, deliverables, DoD, and risks |
| `execution.md` | Live operational log (status, active phase, blockers, metrics, next task) |
| `phase_verification.md` | Phase-gate checklist and `PASS`/`FAIL`/`BLOCKED`/`NEEDS REVIEW` sign-off |
| `docs/` | ML design notes, intent/entity schemas, and knowledge source registry |
| `src/intent/` | Preprocessing, TF-IDF, and intent classifiers |
| `src/entities/` | Dictionary/rule-based entity extractors and normalisers |
| `src/retrieval/` | Knowledge ingestion, cleaning, and BM25 retriever |
| `src/conversation/` | Multi-turn state manager and clarification logic |
| `src/response_engine/` | Grounded response templates and FastAPI service integration |
| `datasets/raw/` | Original, unmodified source data |
| `datasets/processed/` | Cleaned, stratified train/validation splits |
| `datasets/synthetic/` | Reviewed synthetic variations (never used as factual evidence) |
| `datasets/evaluation/` | Independent held-out test sets (zero leakage) |
| `models/` | Serialized model artifacts and metadata |
| `experiments/` | Evaluation logs, error analysis, and latency benchmarks |
| `tests/` | Unit, contract, and grounding tests |

---

## Candidate Technologies (Not Yet Approved Dependencies)

Python, pandas, NumPy, scikit-learn (TF-IDF, Logistic Regression, Linear SVM), BM25, lightweight NLP/rules, FastAPI, and PostgreSQL (or approved DB). Do not install dependencies or introduce embeddings/vector DBs until justified by Phase 3 BM25 evaluation.

---

## How to Read & Progress

1. Read [`phase_plan.md`](phase_plan.md) for the roadmap.
2. Check [`execution.md`](execution.md) for the current active phase and blockers.
3. Verify gate status in [`phase_verification.md`](phase_verification.md).
4. Read [`PHASE1_PRODUCT_OWNER_ACCEPTANCE.md`](docs/PHASE1_PRODUCT_OWNER_ACCEPTANCE.md) for the Phase 1 data/evaluation acceptance boundary.
5. **Rule:** Never start Phase `N+1` until Phase `N` is marked `PASS` with real executed test evidence.

Phase 1 (Intent Classification) is `COMPLETED` (`PASS`) as a development engineering milestone (`logistic_regression` v1.0.0). Its synthetic-candidate evaluation and bulk dataset attestation do not constitute real-user validation or production readiness.

Phase 2 (Entity Extraction) is `COMPLETED` (`rules_based_entity_extractor_v1.0.0`). The reviewed Phase 2 dataset (`ml/datasets/phase2/shakti_phase2_reviewed_candidates.csv`, 967 records, Approval ID `PH2-a6fb7da7-c768-4438-9c63-8904d150651e`) was approved via Product Owner bulk attestation (`OWNER_BULK_ATTESTATION`), not independent row-by-row human verification. The original candidate dataset (`ml/datasets/phase2/shakti_phase2_annotation_ready_candidates.csv`) remains unchanged, and the reported 100% evaluation scores reflect internal consistency and regression integrity — not independent real-world extraction accuracy.

Phase 3 (Knowledge Retrieval) is **IN PROGRESS**. The approved scope is global
official knowledge, EN/HI/HINGLISH queries, and hybrid BM25 plus local dense
retrieval. No source is approved for ingestion merely because it appears in the
candidate registry.

The initial 10-document source drop is preserved with checksums and documented
at document level. Seven NWS/FEMA PDFs remain rights-pending. Three WHO PDFs
carry CC BY-NC-SA 3.0 IGO restrictions and are not approved for a commercial
corpus. Selected CDC Yellow Book chapter pages are approved for text-only
ingestion subject to attribution, no-endorsement disclaimer, no-substantive-change
and third-party-image exclusions.

The first controlled ingestion corpus contains exactly seven approved CDC
Yellow Book chapter pages, labelled `DEVELOPMENT_CORPUS_US_CDC_ONLY`. It contains
7 documents and 88 deterministic chunks. NWS/FEMA PDFs and WHO/WMO PDFs remain
excluded. Final retrieval benchmarks remain pending reviewed qrels.

The Phase 3 evaluation inputs are frozen. The 120-query pooled annotation
workflow contains 1,729 unique query-chunk pairs, all initially PENDING.
No human relevance decisions or benchmark metrics have been fabricated.

The repaired Phase 3 query dataset is separate from the original 120-query
dataset and prior frozen artifacts. It contains 40 aligned scenarios in EN,
HI and HINGLISH, all 12 intent IDs, and explicit static/live separation.

## Instructions for Future AI Coding Agents

- Read root [`AGENTS.md`](../AGENTS.md) and [`STATUS.md`](../STATUS.md) first.
- Never fabricate datasets, metrics, or test results; never leak evaluation data; never expose ML endpoints directly to frontend clients.
