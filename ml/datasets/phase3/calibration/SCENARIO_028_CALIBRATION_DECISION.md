# Scenario 028 — Calibration decision

**Title:** Meaning of weather in general travel guidance

**Decision:** USER_APPROVED_CALIBRATION_STANDARD
**Approval:** User approved all proposed grades by replying “yess” to the batch approval question.
**Purpose:** Calibration standard only; not qrels human annotation.

## Summary

- Candidate pairs: 43
- Distinct chunks: 23
- Language counts: EN 17, HI 10, HINGLISH 16
- Grade counts (pair-level): 0=3, 1=17, 2=17, 3=6

## Chunk-level decisions

| Chunk ID | Languages | Grade | Rationale |
|---|---|---:|---|
| `08783486b48e1e7907c8d128dc8c326f6e21fd522ac73a00920ff2646c6322c6` | EN, HI | 1 | Covers a narrower environmental or travel-health topic, not a direct definition or comprehensive explanation of weather. |
| `0c74fb887694edcea80b076264763ca9c8136ec037047674ed5320f9384ee951` | EN, HI, HINGLISH | 2 | Contains selected adventure health/safety information but does not define weather; limited contextual relevance to general travel guidance. |
| `1174a03c1bc81a2680f994510fdc560c7710be1a8aea8936b26e015b333d06ee` | EN | 1 | Provides general travel-health or safety context that does not directly explain weather in travel guidance. |
| `16d233b3922c4ac2cdf5bbd4f95cb12ecff52915f9b0eaf6056971d49deb7a08` | HINGLISH | 0 | Covers medications and underlying health conditions, without meaningful relevance to weather as a travel concept. |
| `215fec9fcf46b74c7d8c75c42c0d14ec379f0f2a9aabbfe9b3feabb1d126c815` | HINGLISH | 1 | Focuses on altitude illness risk and individual susceptibility, rather than general weather meaning. |
| `280dbdb2a17f8b411e4740a5504055354681947fb4a9ae40fe68f8e054fafe9f` | EN, HINGLISH | 2 | Provides a general pre-travel risk-assessment framework that includes destination and trip details; weather is only implicit in the broader assessment. |
| `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | EN, HINGLISH | 1 | Discusses self-treatment and access to medical care; weather is not a central topic. |
| `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | EN, HI, HINGLISH | 1 | Lists adventure-health emergencies and precautions, with no direct explanation of weather. |
| `56b188d03c64237541170e57798b056499420ca9acb0e1e4baba763964cc7241` | EN, HINGLISH | 2 | Explains personalized destination risk and likely exposures, which can include environmental conditions, but does not define weather. |
| `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | EN, HI, HINGLISH | 3 | Directly discusses climate extremes and heat/cold weather conditions as travel hazards, including preparation for conditions that can cause injury or illness. |
| `5dea4fe28d12687d52b4ef3d956063c9bdaf35175cd7080480a7dc6d6361cabe` | EN, HINGLISH | 2 | Mentions weather apps among travel-planning tools and communication/navigation preparation, making it practically relevant but not definitional. |
| `5e903f89eb65c092b238abfe602075cea509126c7cbfed812b7c0e78ba4eb7fd` | HI | 1 | Covers destination-specific health exposures and activity risks, not a weather definition. |
| `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | EN, HI, HINGLISH | 2 | Discusses adventure risk and trip conditions generally, with only indirect reference to weather-related planning. |
| `75a275671c3d69d14b6f00a903d9a0480b8a549bc4891184d8325ec55499492c` | EN | 2 | Describes exertional heat stroke in hot conditions; this is a concrete weather-related health effect but only one aspect of weather. |
| `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | EN, HI, HINGLISH | 1 | Focuses on traveler medical conditions and fitness for adventure travel, rather than weather. |
| `91a8a4b0842f3b7f15b0099b1e58a3058e95815959096a8ed6780d148c499e9b` | HINGLISH | 2 | Contains a broad travel risk-assessment checklist including timing, season, itinerary and trip conditions; useful context but no definition of weather. |
| `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | EN, HINGLISH | 2 | Discusses emergency equipment and preparation for conditions such as extreme temperatures in remote adventure travel. |
| `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | EN, HI, HINGLISH | 1 | Covers several destination health precautions, with limited environmental overlap but no weather definition. |
| `b70658bc76e994cdef3c9daa93934c970b71b50e6ea903d84047dc8db1f5d205` | HI | 2 | Provides recommendations for activity in hot weather, which is a specific weather-related travel precaution. |
| `cad717f9ef3fcabe4024d019b4f51a462757dc538df966c99c89b70a68f61ae4` | EN, HI, HINGLISH | 3 | Explicitly identifies extreme weather as a feature and risk of adventure travel, alongside challenging terrain, long duration and remote locations. |
| `cfcbc8418ec86f712653aaa81a8795dee401cf5f3e99509ef14a34cfc83b428d` | HINGLISH | 1 | Focuses on sunscreen performance and product information, not the meaning of weather in general travel guidance. |
| `ee418dcb59aa44e8389cd37c8e573e0f1231310130b1d2cdc7e0f535e2a9be66` | EN | 0 | Focuses on food and water safety, not weather. |
| `f56a3ff4e5221aabc2314a6643e205eb06ab2fd42179ecc6aa546c5268f0b885` | EN | 0 | Discusses melanoma and skin-cancer considerations, not weather or general weather-related travel planning. |

## Candidate query–chunk pairs

| Query ID | Language | Chunk ID | Grade |
|---|---|---|---:|
| `P3Q-CORR-028-EN` | EN | `08783486b48e1e7907c8d128dc8c326f6e21fd522ac73a00920ff2646c6322c6` | 1 |
| `P3Q-CORR-028-EN` | EN | `0c74fb887694edcea80b076264763ca9c8136ec037047674ed5320f9384ee951` | 2 |
| `P3Q-CORR-028-EN` | EN | `1174a03c1bc81a2680f994510fdc560c7710be1a8aea8936b26e015b333d06ee` | 1 |
| `P3Q-CORR-028-EN` | EN | `280dbdb2a17f8b411e4740a5504055354681947fb4a9ae40fe68f8e054fafe9f` | 2 |
| `P3Q-CORR-028-EN` | EN | `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | 1 |
| `P3Q-CORR-028-EN` | EN | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 1 |
| `P3Q-CORR-028-EN` | EN | `56b188d03c64237541170e57798b056499420ca9acb0e1e4baba763964cc7241` | 2 |
| `P3Q-CORR-028-EN` | EN | `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | 3 |
| `P3Q-CORR-028-EN` | EN | `5dea4fe28d12687d52b4ef3d956063c9bdaf35175cd7080480a7dc6d6361cabe` | 2 |
| `P3Q-CORR-028-EN` | EN | `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | 2 |
| `P3Q-CORR-028-EN` | EN | `75a275671c3d69d14b6f00a903d9a0480b8a549bc4891184d8325ec55499492c` | 2 |
| `P3Q-CORR-028-EN` | EN | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 1 |
| `P3Q-CORR-028-EN` | EN | `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | 2 |
| `P3Q-CORR-028-EN` | EN | `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | 1 |
| `P3Q-CORR-028-EN` | EN | `cad717f9ef3fcabe4024d019b4f51a462757dc538df966c99c89b70a68f61ae4` | 3 |
| `P3Q-CORR-028-EN` | EN | `ee418dcb59aa44e8389cd37c8e573e0f1231310130b1d2cdc7e0f535e2a9be66` | 0 |
| `P3Q-CORR-028-EN` | EN | `f56a3ff4e5221aabc2314a6643e205eb06ab2fd42179ecc6aa546c5268f0b885` | 0 |
| `P3Q-CORR-028-HI` | HI | `08783486b48e1e7907c8d128dc8c326f6e21fd522ac73a00920ff2646c6322c6` | 1 |
| `P3Q-CORR-028-HI` | HI | `0c74fb887694edcea80b076264763ca9c8136ec037047674ed5320f9384ee951` | 2 |
| `P3Q-CORR-028-HI` | HI | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 1 |
| `P3Q-CORR-028-HI` | HI | `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | 3 |
| `P3Q-CORR-028-HI` | HI | `5e903f89eb65c092b238abfe602075cea509126c7cbfed812b7c0e78ba4eb7fd` | 1 |
| `P3Q-CORR-028-HI` | HI | `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | 2 |
| `P3Q-CORR-028-HI` | HI | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 1 |
| `P3Q-CORR-028-HI` | HI | `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | 1 |
| `P3Q-CORR-028-HI` | HI | `b70658bc76e994cdef3c9daa93934c970b71b50e6ea903d84047dc8db1f5d205` | 2 |
| `P3Q-CORR-028-HI` | HI | `cad717f9ef3fcabe4024d019b4f51a462757dc538df966c99c89b70a68f61ae4` | 3 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `0c74fb887694edcea80b076264763ca9c8136ec037047674ed5320f9384ee951` | 2 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `16d233b3922c4ac2cdf5bbd4f95cb12ecff52915f9b0eaf6056971d49deb7a08` | 0 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `215fec9fcf46b74c7d8c75c42c0d14ec379f0f2a9aabbfe9b3feabb1d126c815` | 1 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `280dbdb2a17f8b411e4740a5504055354681947fb4a9ae40fe68f8e054fafe9f` | 2 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | 1 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 1 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `56b188d03c64237541170e57798b056499420ca9acb0e1e4baba763964cc7241` | 2 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | 3 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `5dea4fe28d12687d52b4ef3d956063c9bdaf35175cd7080480a7dc6d6361cabe` | 2 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | 2 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 1 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `91a8a4b0842f3b7f15b0099b1e58a3058e95815959096a8ed6780d148c499e9b` | 2 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | 2 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | 1 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `cad717f9ef3fcabe4024d019b4f51a462757dc538df966c99c89b70a68f61ae4` | 3 |
| `P3Q-CORR-028-HINGLISH` | HINGLISH | `cfcbc8418ec86f712653aaa81a8795dee401cf5f3e99509ef14a34cfc83b428d` | 1 |

## Qrels integrity check

- Rows checked: 43
- Review status: {'PENDING': 43}
- Blank relevance grades: 43
- Blank reviewer identities: 43
- Blank review timestamps: 43
- Unique query–chunk pairs: 43
- Qrels mutation performed: `false`

## Source fingerprints

- CSV: `qrels_static_annotation_ready(1).csv`
- CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- XLSX: `qrels_static_annotation_template(1).xlsx`
- XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`

All candidate rows remain `PENDING`; this decision records calibration examples only. Suggested grades are not written into qrels.
