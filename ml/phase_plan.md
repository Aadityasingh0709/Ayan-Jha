# Shakti ML Workstream — Phase Plan

**Owner:** ML Developer (Project Owner for the ML workstream)  
**Scope:** Domain-specific conversational intelligence for **Shakti** (Weather, Heat-Health, Travel & Destination Assistance, Packing & Activity Recommendations)  
**Technology Constraint:** Traditional ML, lightweight NLP, entity extraction, BM25 retrieval, conversation-state management, deterministic rules, and template-based response generation. **No local LLMs, no Ollama, no hosted/paid LLM APIs, and no custom LLM training.**

> **Rule:** The six phases below are strictly sequential. Do not begin Phase `N+1` until Phase `N` passes all checks in [`phase_verification.md`](phase_verification.md) and is recorded in [`execution.md`](execution.md).

---

## Phase 1 — Intent Classification (`COMPLETED` — Owner Bulk Attestation)

### Objective
Classify incoming English, Hindi, and Hinglish user queries into supported Shakti domain intents and reliably reject/route unknown or out-of-domain queries.

### Detailed Tasks
- Define the supported intent taxonomy (weather, heat-health, travel/destination, packing/activity, follow-up/clarification, out-of-domain/unknown).
- Design labelled English, Hindi, and Hinglish question datasets with stratified train/validation/test splits.
- Create carefully reviewed synthetic question variations (clearly marked in `datasets/synthetic/`, never leaked into evaluation).
- Build text preprocessing and TF-IDF feature pipelines.
- Train Logistic Regression and Linear SVM candidates.
- Evaluate accuracy, precision, recall, and macro/weighted F1-score, plus confidence-thresholding for unknown/out-of-domain queries.

### Input Requirements
- Approved intent list aligned with PRD (`FR-001`–`FR-013`).
- Curated, non-leaking labelled dataset in English, Hindi, and Hinglish.

### Expected Deliverables
- Intent taxonomy & labelling guidelines (`ml/docs/`).
- Stratified datasets (`datasets/raw/`, `datasets/processed/`, `datasets/synthetic/`, `datasets/evaluation/`).
- Preprocessing, TF-IDF, and classifier training/inference code (`src/intent/`).
- Evaluation report & unit tests (`experiments/`, `tests/`).

### Dependencies
- Phase 0 repository/platform alignment (`docs/engineering/TEAM_WORK_BREAKDOWN.md`).

### Tools & Techniques (Candidates)
- Python, pandas, NumPy, scikit-learn (TF-IDF, Logistic Regression, Linear SVM).

### Testing Requirements
- Stratified split verification (zero near-duplicate leakage between train and evaluation).
- Unit tests for preprocessing, edge cases (empty/noisy/Hinglish/typos), and out-of-domain rejection.

### Definition of Done
- Reproducible training & evaluation script; saved model artifact; all unit tests passing; metrics recorded in `execution.md`.

### Acceptance Criteria
- Intent classifier meets agreed F1/accuracy targets on independent evaluation set and safely flags out-of-domain queries.

### Risks
- Hinglish/spelling-variant imbalance; synthetic-to-train/test leakage; overconfident predictions on unseen topics.

---

## Phase 2 — Entity Extraction (`COMPLETED` — Owner Bulk Attestation)

### Objective
Extract and normalise structured entities (location, destination, date, duration, activity, preferences) from English, Hindi, and Hinglish queries.

### Detailed Tasks
- Define structured entity output schemas (Pydantic/JSON).
- Build dictionary-based and rule-based extractors for Indian locations, destinations, relative dates, durations, activities, and user preferences.
- Normalise locations (without silent city fallbacks) and dates (timezone/relative-date resolution).
- Handle ambiguous and missing entities explicitly.

### Input Requirements
- Phase 1 approved; agreed entity schema with Node.js Backend (`docs/engineering/INTEGRATION_WORKFLOW.md`).

### Expected Deliverables
- Entity schema specification (`ml/docs/`).
- Extractor & normaliser modules (`src/entities/`).
- Annotated entity evaluation set & unit tests (`datasets/evaluation/`, `tests/`).

### Dependencies
- Phase 1 complete; Backend location/date contract alignment.

### Tools & Techniques (Candidates)
- Python, regex/rule-based extractors, curated gazetteers/dictionaries, lightweight NLP.

### Testing Requirements
- Unit tests for multi-entity queries, relative dates ("tomorrow", "kal", "weekend"), missing/ambiguous entities, and zero silent defaults.

### Definition of Done
- Deterministic entity extraction producing validated structured schemas; all tests passing.

### Acceptance Criteria
- All required entity types extracted and normalised accurately on independent evaluation queries; missing/ambiguous entities flagged cleanly.

### Risks
- Ambiguous place names, relative-date edge cases, Hinglish transliteration variants.

---

## Phase 3 — Knowledge Retrieval (`PASS — LIMITED DEVELOPMENT BASELINE`)

### Objective
Retrieve relevant, source-grounded knowledge snippets for weather, heat-health, travel, packing, and safety using BM25 as the initial baseline.

### Detailed Tasks
- Identify trusted knowledge sources and preserve original source URLs, dates, and freshness metadata.
- Build document ingestion and cleaning pipelines.
- Organise knowledge into weather, heat-health, travel, packing, and safety collections.
- Implement BM25 as the initial retrieval baseline.
- Evaluate retrieval quality and relevance (e.g., Recall@k, MRR).
- Document whether multilingual semantic embeddings are necessary; introduce embeddings/vector DB **only** if BM25 evaluation demonstrates a concrete gap.

### Input Requirements
- Phase 2 complete; verified knowledge sources approved by Product Owner.

### Expected Deliverables
- Knowledge source registry with provenance/freshness metadata (`ml/docs/`).
- Ingestion, cleaning, and BM25 retriever (`src/retrieval/`).
- Retrieval evaluation report (`experiments/`, `tests/`).

### Dependencies
- Phase 2 complete; `docs/data/DATA_PROVENANCE_AND_FRESHNESS.md` compliance.

### Tools & Techniques (Candidates)
- Python, BM25 (`rank_bm25` or equivalent lightweight implementation).

### Testing Requirements
- Retrieval relevance tests, source-attribution preservation tests, and stale-document filtering tests.

### Definition of Done
- BM25 baseline evaluated on independent queries; source provenance preserved; decision on embeddings documented.

### Acceptance Criteria
- Retrieval returns relevant, attributed snippets without inventing facts or dropping source/freshness metadata.

### Risks
- Vocabulary mismatch between Hindi/Hinglish queries and English knowledge documents; stale knowledge entries.

---

## Phase 4 — Conversation Management (`IN PROGRESS`)

### Objective
Maintain bounded multi-turn conversation state, resolve follow-ups, handle corrections, and ask clarification questions when required entities are missing.

### Detailed Tasks
- Design conversation-state schema (active intent, resolved locations/dates/preferences, pending clarifications, TTL).
- Resolve follow-up questions ("What about tomorrow?", "And packing for it?").
- Handle user corrections and changed locations/dates.
- Generate structured clarification prompts when required entities are missing or ambiguous.
- Implement session expiration and state validation.

### Subphase Status
- **4.1 State schema & validator:** Implemented and independently reviewed.
- **4.2 Follow-up & correction resolver:** Implemented and independently reviewed.
- **4.3 Clarification manager:** Implemented and independently reviewed.
- **4.4 Session lifecycle, TTL, ownership, idempotency & concurrency:** Implemented and independently reviewed using the injectable `SessionStore` boundary and `InMemorySessionStore` test/local-development implementation.
- **4.5 Orchestrator, Phase 5 handoff & multi-turn evaluation:** **NOT STARTED**; separate authorization is required.

Phase 4 overall remains `IN PROGRESS` until 4.5 has implementation and acceptance evidence.

### Input Requirements
- Phase 3 complete; Backend session/storage contract agreed.

### Expected Deliverables
- Conversation-state manager (`src/conversation/`).
- Multi-turn dialogue test scenarios (`datasets/evaluation/`, `tests/`).

### Dependencies
- Phases 1–3 complete; Backend session/auth boundary.

### Tools & Techniques (Candidates)
- Python deterministic state machine + schema validation.

### Testing Requirements
- Multi-turn state persistence, follow-up resolution, correction override, clarification trigger, and session expiration tests.

### Definition of Done
- Multi-turn state transitions are deterministic, validated, and covered by automated tests.

### Acceptance Criteria
- Follow-ups, corrections, clarifications, and expired sessions behave predictably without leaking state across users.

### Risks
- Stale context carried across topic switches; ambiguous follow-ups.

---

## Phase 5 — Response Generation Engine

### Objective
Combine intent, entities, retrieval, conversation state, and **verified Node.js Backend data** into structured, grounded responses in English, Hindi, and Hinglish.

### Detailed Tasks
- Integrate Phases 1–4 into a unified pipeline.
- Connect to verified Node.js Backend data and specialised ML service contracts (never invent weather, alerts, closures, or crowd counts).
- Create structured domain-specific response templates for English, Hindi, and Hinglish.
- Handle unavailable information, stale data, and unsupported/out-of-domain queries honestly.
- Prevent unsupported claims and fabricated values.

### Input Requirements
- Phase 4 complete; Backend data/provenance contracts (`WeatherRecord`, `AlertRecord`, `Trip`, `PackingList`).

### Expected Deliverables
- Response engine & multilingual templates (`src/response_engine/`).
- FastAPI service contract for Backend ↔ ML integration (`ml/docs/`).
- Grounding & unavailable-data tests (`tests/`).

### Dependencies
- Phase 4 complete; Node.js Backend APIs ready for integration.

### Tools & Techniques (Candidates)
- Python, FastAPI, Pydantic, deterministic template engine.

### Testing Requirements
- Grounding tests (every number/alert/place matches backend input), unavailable/stale-data fallback tests, English/Hindi/Hinglish template tests.

### Definition of Done
- End-to-end pipeline produces grounded, honest responses via documented FastAPI contract; zero fabricated values.

### Acceptance Criteria
- Shakti never fabricates weather, alerts, routes, or crowd counts, and degrades gracefully when backend data is unavailable.

### Risks
- Template rigidity, tone mismatches across English/Hindi/Hinglish, stale backend data surfaced without warnings.

---

## Phase 6 — Testing and Evaluation

### Objective
Validate the complete Shakti ML pipeline end-to-end against independent test datasets, language variations, edge cases, and latency targets.

### Detailed Tasks
- Build independent end-to-end test datasets (held-out from all training/tuning).
- Test intent classification, entity extraction, retrieval relevance, and multi-turn conversations together.
- Test English/Hindi/Hinglish variations, spelling errors, and ambiguous/unknown questions.
- Measure end-to-end latency and correctness on target hardware.
- Document all known limitations and complete final acceptance.

### Input Requirements
- Phase 5 complete; independent evaluation suite.

### Expected Deliverables
- Independent evaluation dataset (`datasets/evaluation/`).
- End-to-end & latency benchmark report (`experiments/`).
- Completed Phase 6 sign-off in [`phase_verification.md`](phase_verification.md).

### Dependencies
- Phases 1–5 complete; Backend integration environment available.

### Tools & Techniques (Candidates)
- pytest, benchmark scripts, confusion/error analysis.

### Testing Requirements
- Full regression suite, adversarial/out-of-domain/typo tests, latency measurements (real observed numbers only).

### Definition of Done
- All tests pass; latency and accuracy measured and documented; known limitations recorded.

### Acceptance Criteria
- Joint sign-off by ML Developer, Backend Developer, Frontend Developer, and Product Owner.

### Risks
- Unseen real-world phrasing, latency spikes under load, undocumented edge cases.

---

## Separate Future Extensions (Not Mandatory Shakti Phases)

The following specialised models are **separate extensions** and must **not** be added as mandatory Shakti phases:
- Custom weather forecasting models (only if provider forecasts are proven insufficient).
- Specialised heat-health models (beyond Taap Chetna's existing isolated macro XGBoost service, subject to `ADR-0008` and `ADR-0016`).
- ML-based travel/crowd recommendation models (only after adequate licensed/real data exists; start with transparent deterministic rules).
