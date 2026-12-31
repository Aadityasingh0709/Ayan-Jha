# Scenario 002 — Calibration Decision

**Decision:** `USER_APPROVED_SUGGESTED_GRADES_FOR_CALIBRATION`  
**Recorded date:** 2026-12-31  
**Purpose:** Establish an approved calibration example for relevance grading. This is separate from qrels annotation.

## User approval

The user explicitly approved all 39 suggested relevance grades presented for Scenario 002. The approval covers the candidate grades listed below and is recorded separately. It does not authorize or perform changes to the qrels rows.

## Scenario

**Underlying question:** What signs suggest a traveler may need urgent care for heat illness?  
**Query IDs:** `P3Q-CORR-002-EN`, `P3Q-CORR-002-HI`, `P3Q-CORR-002-HINGLISH`  
**Candidates:** 39 total — EN 16, HI 10, HINGLISH 13.

## Approved calibration grades

| Language | Query ID | Chunk ID | Grade | Calibration rationale |
|---|---|---|---:|---|
| EN | `P3Q-CORR-002-EN` | `046aa0185eedc60ec603610218ca8eb9d262d7abd104962afbf8706f250cec38` | 0 | General malaria/diarrhea self-treatment information; not heat-illness warning signs. |
| EN | `P3Q-CORR-002-EN` | `1174a03c1bc81a2680f994510fdc560c7710be1a8aea8936b26e015b333d06ee` | 0 | Travel health kit and wound-care contents; not responsive to heat-illness warning signs. |
| EN | `P3Q-CORR-002-EN` | `16d233b3922c4ac2cdf5bbd4f95cb12ecff52915f9b0eaf6056971d49deb7a08` | 0 | General pre-travel health advice and other conditions; no relevant heat warning signs. |
| EN | `P3Q-CORR-002-EN` | `1a547139697dbc1d4af9987b0d07ee1f9bd30eaef33ade51d957975f44f8af30` | 3 | Describes heat exhaustion progressing to heat stroke, activation of emergency services or urgent evacuation, and emergency treatment for severe heat-related illness. |
| EN | `P3Q-CORR-002-EN` | `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | 0 | General self-treatable conditions; not responsive to heat-illness warning signs. |
| EN | `P3Q-CORR-002-EN` | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 3 | Adventure-travel guidance explicitly identifies heat stroke at ≥40°C with mental-status changes as a medical emergency. |
| EN | `P3Q-CORR-002-EN` | `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | 1 | Provides heat-illness risk factors and background, but not specific urgent warning signs. |
| EN | `P3Q-CORR-002-EN` | `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | 0 | Adventure-travel discussion of decision-making bias; unrelated to heat illness. |
| EN | `P3Q-CORR-002-EN` | `62a6c36f9554c3b56b85ea40a3254afcee73a0170041ee504c7c61ae46bbb5df` | 0 | General adventure-travel safety equipment checklist; not heat-illness warning signs. |
| EN | `P3Q-CORR-002-EN` | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 1 | Mentions prior heat exhaustion as a recurrence risk, but does not describe current urgent warning signs. |
| EN | `P3Q-CORR-002-EN` | `893239055815e6b5f9555ef79d916da1c66edd5b502b12dd67e22e3bd7002a3f` | 0 | High-altitude illness guidance; unrelated to heat illness. |
| EN | `P3Q-CORR-002-EN` | `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | 0 | General infectious-disease and animal-contact precautions; unrelated to heat illness. |
| EN | `P3Q-CORR-002-EN` | `b70658bc76e994cdef3c9daa93934c970b71b50e6ea903d84047dc8db1f5d205` | 1 | Heat acclimatization and prevention information; only indirectly related to the warning-sign question. |
| EN | `P3Q-CORR-002-EN` | `cc2e027b145e32a6008385042fcaac34d02a0bf079386dafdfed9250bd49ae23` | 0 | Cold-water immersion and drowning safety; unrelated to heat illness. |
| EN | `P3Q-CORR-002-EN` | `f0adf6be4782863bf70a492ddc2c7ff0ec9546258c06036c07d14c078ed74084` | 3 | Describes heat-exhaustion symptoms and major neurological signs such as seizures or coma that indicate heat stroke or profound hyponatremia. |
| EN | `P3Q-CORR-002-EN` | `f56a3ff4e5221aabc2314a6643e205eb06ab2fd42179ecc6aa546c5268f0b885` | 0 | Sun-exposure and melanoma information; not responsive to urgent heat-illness signs. |
| HI | `P3Q-CORR-002-HI` | `1a547139697dbc1d4af9987b0d07ee1f9bd30eaef33ade51d957975f44f8af30` | 3 | Describes heat exhaustion progressing to heat stroke, activation of emergency services or urgent evacuation, and emergency treatment for severe heat-related illness. |
| HI | `P3Q-CORR-002-HI` | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 3 | Adventure-travel guidance explicitly identifies heat stroke at ≥40°C with mental-status changes as a medical emergency. |
| HI | `P3Q-CORR-002-HI` | `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | 1 | Provides heat-illness risk factors and background, but not specific urgent warning signs. |
| HI | `P3Q-CORR-002-HI` | `75a275671c3d69d14b6f00a903d9a0480b8a549bc4891184d8325ec55499492c` | 3 | Describes heat stroke, failure of thermoregulation, uncontrolled hyperthermia and circulatory collapse. |
| HI | `P3Q-CORR-002-HI` | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 1 | Mentions prior heat exhaustion as a recurrence risk, but does not describe current urgent warning signs. |
| HI | `P3Q-CORR-002-HI` | `893239055815e6b5f9555ef79d916da1c66edd5b502b12dd67e22e3bd7002a3f` | 0 | High-altitude illness guidance; unrelated to heat illness. |
| HI | `P3Q-CORR-002-HI` | `b70658bc76e994cdef3c9daa93934c970b71b50e6ea903d84047dc8db1f5d205` | 1 | Heat acclimatization and prevention information; only indirectly related to the warning-sign question. |
| HI | `P3Q-CORR-002-HI` | `cc2e027b145e32a6008385042fcaac34d02a0bf079386dafdfed9250bd49ae23` | 0 | Cold-water immersion and drowning safety; unrelated to heat illness. |
| HI | `P3Q-CORR-002-HI` | `f0adf6be4782863bf70a492ddc2c7ff0ec9546258c06036c07d14c078ed74084` | 3 | Describes heat-exhaustion symptoms and major neurological signs such as seizures or coma that indicate heat stroke or profound hyponatremia. |
| HI | `P3Q-CORR-002-HI` | `ffef9b6a1c1a7a8fa212c6bb3e596eb3c566792d320bd52e7548e4ea867e26c7` | 0 | High-altitude illness guidance; unrelated to heat illness. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `046aa0185eedc60ec603610218ca8eb9d262d7abd104962afbf8706f250cec38` | 0 | General malaria/diarrhea self-treatment information; not heat-illness warning signs. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `1a547139697dbc1d4af9987b0d07ee1f9bd30eaef33ade51d957975f44f8af30` | 3 | Describes heat exhaustion progressing to heat stroke, activation of emergency services or urgent evacuation, and emergency treatment for severe heat-related illness. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 3 | Adventure-travel guidance explicitly identifies heat stroke at ≥40°C with mental-status changes as a medical emergency. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | 1 | Provides heat-illness risk factors and background, but not specific urgent warning signs. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `75a275671c3d69d14b6f00a903d9a0480b8a549bc4891184d8325ec55499492c` | 3 | Describes heat stroke, failure of thermoregulation, uncontrolled hyperthermia and circulatory collapse. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `893239055815e6b5f9555ef79d916da1c66edd5b502b12dd67e22e3bd7002a3f` | 0 | High-altitude illness guidance; unrelated to heat illness. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `b70658bc76e994cdef3c9daa93934c970b71b50e6ea903d84047dc8db1f5d205` | 1 | Heat acclimatization and prevention information; only indirectly related to the warning-sign question. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `b90240f775c2c398c5978a8271e6f8330c2dace84a197455abd35064b1bc74ab` | 1 | Contains heat-related illness prevention and fluid/electrolyte guidance, but is not primarily about urgent warning signs. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `bfca62e87b365b16bd4ca4a24d5dbe74384ad1983df60df6ea3b24c4d63b5694` | 0 | High-altitude pulmonary edema guidance; unrelated to heat illness. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `e030c09ae27cb14033ecaa17fbba7ae4afa12469c81f64f420b2e5ef9e3248ad` | 2 | Describes mild heat-related illnesses and their clinical presentation, providing useful contrast with conditions needing urgent care. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `e6e210fe56cc867ef7202bb7c6a60acfaee73fd9a94f8ce9b1a804d1ef0d443b` | 3 | Explains heat-exhaustion/early hyponatremia symptoms and progression to confusion, seizures and coma; includes clinical treatment context. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `f0adf6be4782863bf70a492ddc2c7ff0ec9546258c06036c07d14c078ed74084` | 3 | Describes heat-exhaustion symptoms and major neurological signs such as seizures or coma that indicate heat stroke or profound hyponatremia. |
| HINGLISH | `P3Q-CORR-002-HINGLISH` | `ffef9b6a1c1a7a8fa212c6bb3e596eb3c566792d320bd52e7548e4ea867e26c7` | 0 | High-altitude illness guidance; unrelated to heat illness. |

## Integrity and non-mutation guarantee

- The uploaded static annotation CSV was used as the source for exact query, chunk and document identifiers.
- Source CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`
- No qrels relevance-grade cells were changed.
- No qrels review-status cells were changed; rows remain `PENDING`.
- No reviewer identity or review timestamp was entered.
- Benchmark execution remains disabled; this calibration approval does not constitute completed qrels annotation.

## Workflow instruction

Retain this calibration decision as a separate audit record. Do not copy the approved grades into qrels until a separate explicit annotation-entry step is authorized and performed. Preserve the original and frozen evaluation artifacts.
