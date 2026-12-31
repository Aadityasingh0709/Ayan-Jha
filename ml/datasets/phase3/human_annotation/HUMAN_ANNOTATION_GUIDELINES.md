# Shakti Phase 3 — Human Annotation Guidelines

Use the static-only annotation batches. These rows are candidate retrieval
results from the US CDC-only development corpus, not completed judgments.

## Relevance grades

- `0` — Not relevant. The passage does not meaningfully answer the query.
- `1` — Marginally relevant. It provides tangential or adjacent context.
- `2` — Relevant but partial or narrower. It materially helps, but does not fully answer.
- `3` — Highly relevant. It directly and substantially answers the query.

Judge the passage, not the title or keyword overlap. Consider language
equivalence across English, Hindi and Hinglish. Do not treat US CDC guidance as
universally applicable. Preserve ambiguity and missing information in
`reviewer_notes`.

Do not invent facts to make a passage relevant. If a query has no relevant
passage, use the query-level coverage status rather than forcing a grade.

## Submission requirements

Once a judgment is submitted:

- `relevance_grade` must be 0, 1, 2 or 3.
- `reviewer` must identify the human reviewer.
- `reviewed_at` must be an ISO 8601 UTC timestamp.
- `review_status` must move from `PENDING` to `APPROVED`,
  `NEEDS_ADJUDICATION`, or `REJECTED`.

Calibration decisions are reference standards only. They must not be copied
into qrels as completed judgments.
