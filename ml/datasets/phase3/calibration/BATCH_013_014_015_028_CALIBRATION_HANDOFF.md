# Calibration batch handoff — Scenarios 013, 014, 015 and 028

**Approval:** User approved all four scenarios by replying “yess”.

**Total candidate pairs:** 173

| Scenario | Candidate pairs | Distinct chunks | EN | HI | HINGLISH | Grade 0 | Grade 1 | Grade 2 | Grade 3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 013 | 46 | 24 | 19 | 10 | 17 | 7 | 18 | 12 | 9 |
| 014 | 41 | 22 | 17 | 10 | 14 | 4 | 11 | 20 | 6 |
| 015 | 43 | 23 | 16 | 10 | 17 | 7 | 10 | 11 | 15 |
| 028 | 43 | 23 | 17 | 10 | 16 | 3 | 17 | 17 | 6 |

## Pair-level totals

| Grade | Candidate pairs |
|---:|---:|
| 0 | 21 |
| 1 | 56 |
| 2 | 60 |
| 3 | 36 |

## qrels integrity

- Rows checked: 173
- Every row remains `PENDING`.
- Relevance grades, reviewer identities and timestamps remain blank.
- No qrels mutation was performed.
- Source CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`

## Files included

- `SCENARIO_013_CALIBRATION_DECISION.md`
- `SCENARIO_013_CALIBRATION_DECISION.json`
- `SCENARIO_014_CALIBRATION_DECISION.md`
- `SCENARIO_014_CALIBRATION_DECISION.json`
- `SCENARIO_015_CALIBRATION_DECISION.md`
- `SCENARIO_015_CALIBRATION_DECISION.json`
- `SCENARIO_028_CALIBRATION_DECISION.md`
- `SCENARIO_028_CALIBRATION_DECISION.json`
- `BATCH_013_014_015_028_CALIBRATION_HANDOFF.md`
- `BATCH_013_014_015_028_CALIBRATION_HANDOFF.json`

## Agent instructions

Append the four separate scenario entries to the existing `calibration_decisions.json`. Preserve Scenarios 001–012. Do not change qrels. Do not commit, push, merge or create branches; remain on `pre-commit`. Run the full test suite and report the results.
