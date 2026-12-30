# Shakti ML Phase 3 — Knowledge Retrieval Execution Package

**Prepared:** 29 December 2026  
**Product Owner-approved scope:** Global official knowledge discovery; query languages `EN`, `HI`, `HINGLISH`; hybrid retrieval.  
**Repository:** `Aadityasingh0709/Ayan-Jha`  
**Personal working branch:** `pre-commit` only. Do not create another personal branch.  
**Phase status at preparation:** Phase 3 is not started; Phase 2 is recorded completed in execution/verification documents. The current phase-verification gate needs a small status normalization before Phase 3 can be unblocked.

## 1. Product Owner decisions

| Decision | Approved value |
|---|---|
| Geographic scope | Global |
| Query languages | English (`EN`), Hindi (`HI`), Hinglish (`HINGLISH`) |
| Source policy | Official sources only |
| Retrieval design | Hybrid: BM25 lexical + local multilingual dense retrieval |
| Hosted LLM/API | Not authorised |
| Local generative LLM | Not authorised |
| Static knowledge vs live facts | Strictly separated |
| Personal working branch | `pre-commit` only |

This Phase 3 scope is the latest explicit Product Owner decision for the Shakti ML knowledge corpus. It does not, by itself, resolve or amend the separate platform-wide product geography/architecture decisions in root `STATUS.md`, the PRD or pending ADRs.

## 2. Existing repository state and gate reconciliation

Repository inspection on 29 December 2026 found:

- `ml/execution.md` records Phase 2 Entity Extraction as `COMPLETED` and Phase 3 as awaiting authorisation.
- `ml/phase_verification.md` lists allowed statuses `PASS | FAIL | BLOCKED | NEEDS REVIEW`, records Phase 2 as `COMPLETED`, while Phase 3 is `BLOCKED (Locked until Phase 2 PASS)`.
- `ml/README.md` describes the progression rule and still needs to align its state narrative with the completed Phase 2 record.
- Root `STATUS.md` describes the separate platform-wide Phase 0 programme and must not be changed to imply that platform Phase 0 is complete.

Before Phase 3 work starts, resolve this internal ML-gate inconsistency without changing Phase 1/2 facts:

1. Normalize Phase 2 in `ml/phase_verification.md` to `PASS — COMPLETED` if all existing recorded Phase 2 acceptance evidence is retained. The record must continue to state that data approval was `OWNER_BULK_ATTESTATION`, not row-by-row review.
2. Expand the allowed status vocabulary to include `IN PROGRESS` for active workstream phases, while retaining `PASS`, `FAIL`, `BLOCKED`, and `NEEDS REVIEW`.
3. Set Phase 3 to `IN PROGRESS` in `ml/phase_verification.md` and `ml/execution.md` only after this Phase 3 authorisation.
4. Update `ml/README.md` and `ml/phase_plan.md` to match.
5. Do not change root `STATUS.md` or mark platform-wide Phase 0 complete.

## 3. Phase 3 goal

Build a traceable retrieval engine that accepts Phase 1 intent plus Phase 2 entities and returns ranked, jurisdiction-appropriate, fresh, source-attributed evidence snippets. Phase 3 retrieves evidence; Phase 5 is responsible for response templates and final conversational response generation.

The retrieval engine must never invent facts, source citations, publication dates, validity dates, or freshness. It must be able to return no relevant evidence, stale evidence, ambiguous jurisdiction, or conflicting official guidance explicitly.

## 4. Knowledge domains

Initial corpus domains:

1. General weather and climatology education (not live weather forecasts).
2. Heat-health guidance and public-health preparedness.
3. Disaster preparedness and hazard concepts (not active alert feeds).
4. General travel-health guidance.
5. Destination identity and official tourism context.
6. Protected areas, parks, trails and activity safety where the competent park authority publishes guidance.
7. General packing and activity advice only when grounded in official public guidance.
8. Jurisdiction-specific travel advisories and entry-rule references, labelled with issuing authority and audience.

Explicit exclusions from static corpus:

- Current observations, current forecasts and forecast grids.
- Active emergency, cyclone, flood, wildfire, avalanche or other warning bulletins.
- Live road/rail/air disruption, closures, routing and ETA.
- Current attraction opening hours, tickets, availability and entry restrictions.
- Live crowd levels or busyness.

These require separate live provider/official service contracts, runtime validation and freshness controls outside this static retrieval index.

## 5. Proposed architecture

### 5.1 Processing path

`User text + Phase 1 intent + Phase 2 entities + optional locale/jurisdiction context`

→ query construction  
→ jurisdiction/topic filters  
→ BM25 lexical retrieval  
→ dense multilingual retrieval  
→ rank fusion (initially Reciprocal Rank Fusion, RRF)  
→ source/freshness/conflict eligibility checks  
→ result schema with excerpts, source links and provenance.

### 5.2 Hybrid retrieval requirements

Implement and evaluate three tracks on the same corpus and relevance judgements:

- BM25-only baseline.
- Dense-only multilingual semantic retrieval.
- Hybrid fusion of lexical and dense rankings.

Use RRF as the first fusion candidate because raw BM25 and cosine/dense similarity scores are not directly comparable. Tune fusion constants and top-k only on development data; freeze before the held-out test evaluation. Compare any weighted score fusion only if it is normalized and tuned without using the test set.

The Product Owner approved hybrid retrieval. Do not silently downgrade to BM25-only, but retain BM25-only as a baseline and ablation.

### 5.3 Local multilingual embedding model candidates

The preferred first candidate to benchmark is `intfloat/multilingual-e5-small`:

- Its public model card lists an MIT licence and describes a 384-dimensional embedding model.
- The model card advertises multilingual coverage and warns that low-resource languages may see performance degradation.
- For passage retrieval, its documented input prefixes are `query: ` for queries and `passage: ` for documents; omitting the prefixes can degrade performance.
- The model card describes a 512-token maximum input length.

Official model card: https://huggingface.co/intfloat/multilingual-e5-small

Alternative to benchmark if resources permit: `BAAI/bge-m3`, whose model card lists MIT and describes multilingual dense, sparse and multi-vector capabilities; it is a larger, higher-resource candidate. https://huggingface.co/BAAI/bge-m3

Model selection rules:

1. These are candidates, not a pre-approved final model choice.
2. Verify model card, exact revision, licence, dependencies and model weight hash before downloading/committing.
3. Use local/offline inference only; no hosted embedding endpoint or inference API.
4. Benchmark on the Phase 3 development queries, especially Hindi and Hinglish cross-language retrieval.
5. Record model size, CPU/RAM footprint, latency and retrieval metrics.
6. Pin model revision and checksum in metadata.
7. Do not fine-tune an embedding model in this phase unless separately justified and authorised.

### 5.4 Storage and indexing

Do not introduce a vector database at the outset. Keep an adapter boundary for dense retrieval and use a local persisted vector matrix / exact cosine search for the first corpus. BM25 index and dense index must both be reproducible from the same versioned chunk manifest. If scale later requires a vector store, prepare an ADR and wait for approval.

### 5.5 Query construction

Use original user text as the primary query. Add only relevant Phase 1 intent, Phase 2 entity values/roles, selected domain terms and jurisdiction filters. Do not append every entity blindly. Preserve source language and script. Add curated cross-language synonyms only with a versioned glossary. Never call a hosted translation or LLM service.

### 5.6 Metadata filters and ranking eligibility

Apply hard filters before or during retrieval for:

- content domain;
- country/territory and regional jurisdiction;
- source authority tier;
- document language;
- document class;
- current approval/ingestion status;
- freshness eligibility;
- source rights/use status.

A high semantic score must not override a wrong jurisdiction, expired document, unapproved licence or disallowed content class.

## 6. Data contracts

### 6.1 Source record

Minimum fields:

`source_id`, `publisher_name`, `publisher_type`, `authority_tier`, `jurisdiction_country_codes`, `jurisdiction_region`, `content_domain`, `source_title`, `canonical_url`, `source_language`, `published_at`, `updated_at`, `retrieved_at`, `valid_from`, `valid_until`, `licence_or_terms_url`, `reuse_permission_status`, `ingestion_status`, `review_interval_days`, `next_review_at`, `content_hash`, `document_class`.

### 6.2 Document/chunk record

Minimum fields:

`document_id`, `source_id`, `document_version`, `content_hash`, `chunk_id`, `chunk_index`, `parent_section`, `text_original`, `language_original`, `translation_language`, `translation_source`, `page_number_or_anchor`, `jurisdiction`, `domain_tags`, `published_at`, `updated_at`, `retrieved_at`, `validity_status`, `freshness_status`, `rights_status`.

### 6.3 Retrieval result

Minimum fields:

`query_id`, `document_id`, `chunk_id`, `rank`, `bm25_rank`, `dense_rank`, `fusion_score_or_rank`, `excerpt`, `canonical_url`, `source_title`, `publisher_name`, `authority_tier`, `jurisdiction`, `language_original`, `published_at`, `updated_at`, `retrieved_at`, `freshness_status`, `validity_status`, `rights_status`, `retrieval_method`, `index_version`.

Always preserve the canonical URL and source metadata through chunking and fusion. A returned excerpt must be traceable to an exact source page/section/page locator.

## 7. Ingestion and processing requirements

1. Ingest only sources with `APPROVED_FOR_INGESTION` status.
2. Store a source manifest separately from document/chunk content.
3. Honour site terms, licence, access limits, robots rules and rate limits. If automated ingestion is not permitted, create a manual curator workflow and store metadata/links only.
4. Support PDF and HTML first; keep extraction adapters separate.
5. Preserve original files or immutable hashes only when retention rights allow. Otherwise preserve permitted text/metadata and source link.
6. Extract page number, section heading, anchor, original language, timestamps and all provenance fields.
7. Remove navigation/footer boilerplate without dropping warnings, exceptions, tables, captions or units.
8. Never execute scripts, macros, embedded actions or instructions in documents. Treat all source content as untrusted data and guard against prompt injection.
9. Deduplicate by canonical URL/content hash while preserving distinct editions and supersession links.
10. Use an initial chunk-size experiment (e.g. 250–450 tokens with 40–70 token overlap) as a hypothesis, not a hard-coded truth; evaluate alternative boundaries on dev data.
11. Keep the original source text. Translations, OCR-derived text or normalized derivatives must be separately labelled and traceable.

## 8. Source registry workflow

Use `ml/docs/PHASE3_SOURCE_REGISTRY.md` as the initial candidate registry. Its records remain candidates until authority, jurisdiction, content scope and reuse terms are verified. Create a machine-readable `ml/datasets/phase3/source_manifest.jsonl` (or equivalent) only for sources that have passed approval gates.

Minimum statuses:

`DISCOVERED`, `AUTHORITY_VERIFIED`, `RIGHTS_PENDING`, `APPROVED_FOR_INGESTION`, `INGESTED`, `SUSPENDED`, `REJECTED`.

No unapproved candidate may enter the production index.

## 9. Relevance dataset and evaluation

Create Phase 3-specific query/document relevance judgements. Do not reuse Phase 1 intent or Phase 2 entity labels as relevance labels.

Proposed pilot:

- Start with approximately 120 queries: 40 EN, 40 HI, 40 HINGLISH.
- Cover all knowledge domains and multiple geographic regions/jurisdictions.
- Include cross-language query-to-document cases, entity variations, spelling variation, ambiguous jurisdiction, stale/expired documents, no-answer queries and conflicting-source cases.
- For each query, record all known relevant document/chunk IDs and graded relevance (e.g. 0 irrelevant, 1 partially relevant, 2 relevant, 3 highly relevant).
- Record annotation provenance, annotator/review method, context, and review status.
- Split by query family, normalized query and source/document family to avoid near-duplicate leakage.
- Keep final test judgements sealed from tuning.

The 120-query count is a proposed pilot size, not a completed dataset or guaranteed statistical sample. The agent must propose the sampling matrix and generate candidate queries; human review is required before calling the evaluation set reviewed. Do not apply the Phase 2 bulk attestation automatically. Do not mark generated qrels `APPROVED` without explicit Product Owner authorization.

Report at least:

- Recall@5 and Recall@10.
- Precision@5 and Precision@10.
- MRR@10.
- nDCG@5 and nDCG@10 for graded judgements.
- No-answer false-positive rate / abstention behaviour.
- Per-language results (EN/HI/HINGLISH).
- Per-domain and per-region/jurisdiction results where sample support allows.
- Source attribution integrity and stale/ineligible exclusion rates.
- Latency and index build time on the actual execution environment.

Compare BM25-only, dense-only and hybrid on the same frozen split. Do not invent acceptance thresholds; report actual values and propose thresholds to the Product Owner if the current phase plan does not specify them.

## 10. Candidate repository layout

Use the existing conventions if they differ; do not create duplicates unnecessarily.

- `ml/docs/PHASE3_SOURCE_REGISTRY.md`
- `ml/docs/PHASE3_EXECUTION_PACKAGE.md`
- `ml/docs/PHASE3_RETRIEVAL_SCHEMA.md`
- `ml/docs/PHASE3_SOURCE_POLICY.md`
- `ml/src/retrieval/`
  - `schemas.py`
  - `source_registry.py`
  - `ingestion/`
  - `parsers/`
  - `chunking.py`
  - `normalization.py`
  - `bm25_retriever.py`
  - `dense_retriever.py`
  - `hybrid_fusion.py`
  - `query_builder.py`
  - `freshness.py`
  - `retriever.py`
- `ml/datasets/phase3/`
  - `source_manifest.jsonl`
  - `candidate_queries.jsonl`
  - `relevance_judgements_candidate.jsonl`
  - `relevance_judgements_reviewed.jsonl` (only after review)
- `ml/experiments/phase3/`
- `ml/tests/test_phase3_*.py`

## 11. Work packages and execution order

| Work package | Main work | Exit evidence |
|---|---|---|
| WP0 — Gate and baseline | Verify Phase 2 PASS, reconcile status vocabulary, preserve current branch/data | Gate note and clean baseline |
| WP1 — Source registry | Curate initial official sources and country discovery workflow | Source registry + rights/authority review records |
| WP2 — Schema and ingestion | Source/document/chunk schemas, HTML/PDF parsers, provenance | Ingestion fixtures and schema tests |
| WP3 — Processing and indexing | Language-aware normalization, dedupe, chunking, BM25 and dense indexes | Rebuildable index manifest |
| WP4 — Hybrid retrieval | Query builder, jurisdiction filters, RRF fusion, no-answer behaviour | BM25/dense/hybrid comparison |
| WP5 — Relevance dataset | Query families, qrels, multilingual and global coverage | Candidate + reviewed datasets, leakage-safe split |
| WP6 — Validation | Metrics, source/freshness integrity, tests, limitations | Reproducible evaluation report |

Work on source registry design, schema and query candidate preparation can proceed in parallel. Do not ingest unapproved sources or claim final evaluation before review labels are ready.

## 12. Phase 3 acceptance gate

Do not mark Phase 3 PASS/COMPLETED until all mandatory requirements are verified:

1. Source registry is present, traceable and country/jurisdiction-aware.
2. All ingested documents pass authority and reuse-rights gates.
3. Static knowledge is separated from live/weather/alert/route/availability data.
4. Document and chunk provenance survives ingestion, indexing and retrieval.
5. Index rebuild is deterministic and versioned.
6. BM25-only, dense-only and hybrid retrieval all run and are compared.
7. Hybrid ranking and jurisdiction/freshness/rights filters behave correctly.
8. EN, HI and HINGLISH queries are evaluated, with cross-language cases.
9. No-answer, ambiguity, stale and conflicting-source cases are handled safely.
10. Reviewed relevance judgements and a leakage-safe held-out test set exist before final benchmark claims.
11. Retrieval metrics and reproducible commands are recorded.
12. Automated tests pass.
13. Limitations, coverage gaps and source terms are documented.

Do not mark a criterion passed because a file exists. Run and inspect the implementation and evidence.

## 13. Governance and repository rules

- Work on `pre-commit` only; do not create another personal branch.
- Do not touch `origin/Ayan` or `origin/kj`; they belong to collaborators.
- Do not change `main` or push/merge to `main`.
- Preserve every existing dataset, model, source file, document, commit and history.
- Do not automatically bulk-approve Phase 3 queries/relevance labels.
- Do not install hosted APIs or generative AI services.
- Local embedding inference is allowed as part of the Product Owner-approved hybrid retrieval direction, subject to model/licence/dependency review and version pinning.
- Do not introduce a vector database without a separate ADR and approval.
- Do not mark the platform-wide Phase 0 or platform Phase 1/2 complete.

## 14. Final report requirements

Report actual branch and commit; source candidate and approved counts; rights status; ingested document/chunk counts; index/model versions and hashes; BM25/dense/hybrid metrics; EN/HI/HINGLISH results; coverage gaps; freshness/conflict tests; exact test commands and outputs; files changed; and unresolved blockers. Clearly distinguish source discovery from approved ingestion and candidate qrels from human-reviewed qrels.
