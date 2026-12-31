# Calibration Batch Handoff — Scenarios 029–032

**Batch ID:** `P3Q-CORR-BATCH-029-030-031-032`  
**Decision:** USER_APPROVED_CALIBRATION_STANDARD  
**Approval statement:** yes  
**Decision date:** 2026-12-31

## Batch summary

| Scenario | Title | Pairs | Chunks | EN | HI | HINGLISH | Grade 0 | Grade 1 | Grade 2 | Grade 3 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 029 | Sun protection packing for a tropical trip | 41 | 23 | 16 | 10 | 15 | 8 | 2 | 14 | 17 |
| 030 | Reducing UV exposure outdoors | 40 | 25 | 15 | 10 | 15 | 11 | 6 | 14 | 9 |
| 031 | Environmental factors increasing heat risk while hiking | 39 | 21 | 15 | 10 | 14 | 11 | 14 | 9 | 5 |
| 032 | Common emergency supplies for a basic kit | 34 | 16 | 12 | 10 | 12 | 4 | 7 | 17 | 6 |
| **Total** | **Four scenarios** | **154** | — | **58** | **40** | **56** | **34** | **29** | **54** | **37** |

## Source and qrels integrity

- Source CSV: `qrels_static_annotation_ready(1).csv`  
  SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX: `qrels_static_annotation_template(1).xlsx`  
  SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`
- All 154 source rows for these scenarios are still `PENDING`.
- Blank `relevance_grade`: 154; blank `reviewer`: 154; blank `reviewed_at`: 154.
- Unique query–chunk pairs: 154; all source pairs remain unannotated.
- qrels mutation performed: **false**. Every decision-record candidate has `qrels_write_status=NOT_WRITTEN`.

## Package contents

- `SCENARIO_029_CALIBRATION_DECISION.md` and `.json`
- `SCENARIO_030_CALIBRATION_DECISION.md` and `.json`
- `SCENARIO_031_CALIBRATION_DECISION.md` and `.json`
- `SCENARIO_032_CALIBRATION_DECISION.md` and `.json`
- `BATCH_029_030_031_032_CALIBRATION_HANDOFF.md` and `.json`

## Integration instructions

1. Add the four scenario decision records to the repository calibration-decision record location used by the prior scenarios.
2. Merge (do not replace) these four records into the existing calibration register.
3. Keep both qrels source artifacts byte-for-byte unchanged. Do not put calibration grades or reviewer metadata into qrels.
4. Verify all candidate entries remain `NOT_WRITTEN` and `PENDING` at recording time.
5. Run the test suite and report test counts, calibration-register SHA-256, and unchanged CSV/XLSX hashes.
6. Do not commit, push, merge, create branches, or otherwise perform Git operations unless separately authorized.

## Calibration-only boundary

These records capture the approved relevance calibration standard only. Human qrels annotation remains pending and must be performed separately.
