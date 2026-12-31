# Shakti Phase 3 Calibration Batch 037–040 Handoff

**Decision:** `USER_APPROVED_CALIBRATION_STANDARD`  
**Approval:** user replied “yes”  
**Decision date:** 2026-12-31

## Batch summary

- Scenarios: 037, 038, 039, 040
- Candidate query–chunk pairs: **156**
- Distinct chunks across the batch: **53**
- Languages: EN **59**, HI **40**, HINGLISH **57**
- Pair-weighted grade totals: Grade 0 **31**, Grade 1 **51**, Grade 2 **38**, Grade 3 **36**

## Scenario summaries

| Scenario | Title | Pairs | Distinct chunks | EN | HI | HINGLISH | Grade 0 | Grade 1 | Grade 2 | Grade 3 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 037 | Basic food and water precautions to reduce illness while traveling | 39 | 19 | 15 | 10 | 14 | 10 | 9 | 11 | 9 |
| 038 | Responding to symptoms of altitude illness | 38 | 17 | 14 | 10 | 14 | 9 | 17 | 6 | 6 |
| 039 | Clothing and equipment for sun and heat exposure | 41 | 21 | 15 | 10 | 16 | 3 | 12 | 12 | 14 |
| 040 | Weather preparation for an adventure itinerary | 38 | 17 | 15 | 10 | 13 | 9 | 13 | 9 | 7 |

## Qrels integrity

- All **156** corresponding qrels rows remain `PENDING`.
- Relevance-grade fields remain blank for all 156 rows.
- Reviewer fields remain blank for all 156 rows.
- Review timestamps remain blank for all 156 rows.
- All query–chunk pairs are unique within this batch.
- `qrels_mutation_performed=false`; all candidate records carry `qrels_write_status=NOT_WRITTEN` and `annotation_review_status_at_recording=PENDING`.

## Immutable source file checksums

- CSV `qrels_static_annotation_ready(1).csv` SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- XLSX `qrels_static_annotation_template(1).xlsx` SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`

## Files in this package

- `SCENARIO_037_CALIBRATION_DECISION.md`
- `SCENARIO_037_CALIBRATION_DECISION.json`
- `SCENARIO_038_CALIBRATION_DECISION.md`
- `SCENARIO_038_CALIBRATION_DECISION.json`
- `SCENARIO_039_CALIBRATION_DECISION.md`
- `SCENARIO_039_CALIBRATION_DECISION.json`
- `SCENARIO_040_CALIBRATION_DECISION.md`
- `SCENARIO_040_CALIBRATION_DECISION.json`
- `BATCH_037_038_039_040_CALIBRATION_HANDOFF.md`
- `BATCH_037_038_039_040_CALIBRATION_HANDOFF.json`

## Integration instructions

1. Append each scenario decision as a separate entry to calibration_decisions.json, preserving all existing records.
2. Copy the four SCENARIO_NNN_CALIBRATION_DECISION.md and .json records into the same calibration decision-record location used by earlier scenarios.
3. Do not write suggested_relevance_grade values into qrels.
4. Do not change review_status, relevance_grade, reviewer, reviewed_at, reviewer_notes, or corpus_coverage_status in qrels.
5. Preserve the source annotation CSV and XLSX byte-for-byte and retain their SHA-256 hashes.
6. Keep all work on the existing pre-commit branch; do not create branches, commit, push, or merge.
7. Run the full test suite and report per-scenario record validation, pair-weighted grade totals, qrels immutability, and updated calibration register hash.

This batch completes the planned set of 28 calibration scenarios (001–015 and 028–040). Scenarios 016–026 are absent from the static source package, and 027 is a conversational follow-up rather than a standalone static-knowledge scenario; neither is added by this calibration batch.
