# Phase 3 Corrected Relevance Annotation Guidelines

Use [qrels_annotation_ready.csv](qrels_annotation_ready.csv) or the Excel template.
Each row is PENDING. Do not assign grades or reviewer metadata until genuine
human review begins.

Judge actual chunk content, not title or keyword overlap. Consider cross-language
equivalence. Do not treat US CDC guidance as universally applicable. Mark
missing or ambiguous support explicitly. A query can have no relevant source in
the US CDC-only corpus; that is coverage-gap evidence, not proof that no global
authoritative source exists.

Relevance grades are 0 (not relevant), 1 (marginal), 2 (relevant), and 3
(highly relevant). Coverage statuses are COVERED, PARTIALLY_COVERED,
NO_RELEVANT_SOURCE, OUT_OF_CORPUS_SCOPE, and NEEDS_REVIEW.
