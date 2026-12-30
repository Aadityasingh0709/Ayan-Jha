# Phase 3 Relevance Annotation Guidelines

## Objective

Judge whether a retrieved chunk actually answers or substantially supports the
user query. The annotation is genuine reviewer judgement, not an algorithmic
score.

## Grades

- `0` — Not relevant.
- `1` — Marginally relevant.
- `2` — Relevant.
- `3` — Highly relevant.

## Judgement rules

1. Judge actual passage content, not the title alone.
2. Reward answering content, not keyword overlap.
3. Consider language equivalence across English, Hindi and Hinglish.
4. Do not treat US CDC guidance as universally applicable.
5. Mark partially relevant passages with grade `1` or `2` as appropriate.
6. Record ambiguity, missing information and jurisdiction limitations in notes.
7. Do not invent facts to make a passage relevant.
8. A query with no relevant CDC passage must be marked as a coverage gap.

## Coverage status

- `COVERED`
- `PARTIALLY_COVERED`
- `NO_RELEVANT_SOURCE`
- `OUT_OF_CORPUS_SCOPE`
- `NEEDS_REVIEW`

The absence of a relevant CDC passage does not prove that no authoritative
global source exists.

## Review metadata

Rows begin `PENDING` with blank reviewer and timestamp fields. Reviewers must
enter their identity, timestamp and notes only after making a judgement.
Product Owner bulk attestation must not be used to manufacture relevance scores.
