# Shakti Phase 3 — Retrieval Schema

Phase 3 retrieval preserves source, document, chunk, rights, jurisdiction,
freshness and result provenance. End offsets are exclusive for text spans.
No source candidate becomes ingestible unless authority, canonical identity,
terms/licence and reuse rights are explicitly verified.

The source, chunk and retrieval contracts are implemented in
`ml/src/retrieval/schemas.py`. Retrieval results include BM25 rank, dense rank,
RRF fusion score/rank, canonical URL, source metadata, freshness, validity,
rights and index version.
