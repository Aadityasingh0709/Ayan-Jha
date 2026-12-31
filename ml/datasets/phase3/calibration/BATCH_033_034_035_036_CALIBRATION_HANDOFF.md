# Calibration Batch 033–036 Handoff

**Decision:** `USER_APPROVED_CALIBRATION_STANDARD`  
**Decision date:** 2026-12-31  
**User approval:** “yes”  
**Scenarios:** P3Q-CORR-033, 034, 035, 036

## Batch totals

- Candidate query–chunk pairs: **161**
- Languages: EN **61**, HI **40**, HINGLISH **60**
- Distinct chunk assignments across the batch (scenario-specific): **74**

| Grade | Meaning | Pair count |
|---:|---|---:|
| 0 | Not relevant: does not meaningfully answer the query. | 17 |
| 1 | Marginally relevant: related background or adjacent preparation, but not a direct answer. | 40 |
| 2 | Relevant: useful and connected to the query, but partial or narrower in scope. | 63 |
| 3 | Highly relevant: directly addresses the main information need with substantial or central guidance. | 41 |

## Scenario summary

| Scenario | Candidate pairs | Distinct chunks | EN | HI | HINGLISH | Grade 0 | Grade 1 | Grade 2 | Grade 3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 033 | 36 | 15 | 13 | 10 | 13 | 0 | 1 | 18 | 17 |
| 034 | 40 | 19 | 15 | 10 | 15 | 2 | 5 | 18 | 15 |
| 035 | 43 | 20 | 17 | 10 | 16 | 8 | 13 | 16 | 6 |
| 036 | 42 | 20 | 16 | 10 | 16 | 7 | 21 | 11 | 3 |

## Source integrity and qrels status

- Source CSV: `qrels_static_annotation_ready(1).csv`  
  SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX: `qrels_static_annotation_template(1).xlsx`  
  SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`
- All 161 corresponding qrels rows remain `PENDING`.
- Blank relevance grades: **161**; blank reviewer fields: **161**; blank reviewed-at fields: **161**.
- `qrels_mutation_performed: false`.
- Calibration decisions are a separate standard; they do not constitute human qrels annotation.

## Integration instructions

1. Add each scenario JSON record as a separate entry in `calibration_decisions.json`, preserving every existing decision.
2. Keep the companion Markdown records and this batch handoff in the project’s calibration records location.
3. Do not copy proposed grades into qrels or change any qrels review/status/metadata fields.
4. Verify the source CSV and XLSX hashes remain identical to the values above.
5. Stay on `pre-commit`; do not create branches, commit, push, or merge.
6. Run the full test suite and report validation results, pair-weighted totals, and qrels immutability.

## Package contents

- `SCENARIO_033_CALIBRATION_DECISION.md` and `.json`
- `SCENARIO_034_CALIBRATION_DECISION.md` and `.json`
- `SCENARIO_035_CALIBRATION_DECISION.md` and `.json`
- `SCENARIO_036_CALIBRATION_DECISION.md` and `.json`
- `BATCH_033_034_035_036_CALIBRATION_HANDOFF.md` and `.json`
