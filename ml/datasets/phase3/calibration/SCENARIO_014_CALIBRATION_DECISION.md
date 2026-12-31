# Scenario 014 — Calibration decision

**Title:** Adapting hiking plans to reduce altitude risk

**Decision:** USER_APPROVED_CALIBRATION_STANDARD
**Approval:** User approved all proposed grades by replying “yess” to the batch approval question.
**Purpose:** Calibration standard only; not qrels human annotation.

## Summary

- Candidate pairs: 41
- Distinct chunks: 22
- Language counts: EN 17, HI 10, HINGLISH 14
- Grade counts (pair-level): 0=4, 1=11, 2=20, 3=6

## Chunk-level decisions

| Chunk ID | Languages | Grade | Rationale |
|---|---|---:|---|
| `0a105564ca21b4dd0e85f25a986125317268408d6d2304b8b4dba4916d09e759` | EN, HI, HINGLISH | 3 | Directly explains gradual ascent, staging the climb and allowing acclimatization time, which are central ways to adjust hiking plans to reduce altitude illness risk. |
| `0c804a2153354db4a576fb592c632525497b5bb61006e736a305b9f669dde9d5` | EN, HI | 1 | Focuses on rescue/insurance and general emergency preparation, not on adapting ascent or hiking schedules. |
| `215fec9fcf46b74c7d8c75c42c0d14ec379f0f2a9aabbfe9b3feabb1d126c815` | EN, HI, HINGLISH | 2 | Describes altitude susceptibility, risk factors and ascent-related exposure; useful for adapting a hike but less directly an itinerary prescription. |
| `280dbdb2a17f8b411e4740a5504055354681947fb4a9ae40fe68f8e054fafe9f` | EN | 2 | Provides a broad pre-travel risk-assessment framework that considers itinerary, duration, purpose, activities and traveler health. |
| `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | EN, HI | 2 | Discusses self-treatment choices based on remoteness, medical-care availability and itinerary-related risks, relevant to hiking preparation but not specifically ascent planning. |
| `2fa1c802d699f888f20ba5d10f7cb7d576fb5a9410eadc5b6abf581c401e7c96` | HINGLISH | 2 | Covers underlying medical conditions and altitude-related ascent risk, helping identify when a hiking plan may need modification or medical review. |
| `30089c47703c58d8749fe9b498f24d527eced41c3e4afe1ab1d8b49d2849e817` | EN, HINGLISH | 0 | Primarily covers destination-specific vaccine recommendations, not altitude-risk reduction through hiking-plan changes. |
| `31d720dbb31a6bc809c61e1d5b2573ddc4954c838ebd64c080578e0d95cb3013` | HINGLISH | 3 | Provides altitude-risk categories using prior illness, sleeping altitude and ascent rate, with recommendations for adjusting ascent and prophylaxis. |
| `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | EN, HI, HINGLISH | 1 | Lists general adventure-health emergencies, with altitude illness included as one of several topics. |
| `557d5fb7b3cbb1dfa566c93759541ba99bfc7c3d03e1cf44b3faa937ff0bfd61` | EN, HI, HINGLISH | 2 | Explains altitude exposure, hypoxia and acclimatization, providing important background for modifying ascent and overnight plans. |
| `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | EN, HINGLISH | 1 | Discusses heat and cold exposures in varied environments rather than altitude ascent planning. |
| `5dea4fe28d12687d52b4ef3d956063c9bdaf35175cd7080480a7dc6d6361cabe` | EN | 0 | Focuses on GPS, offline maps and communication equipment, rather than altitude acclimatization or ascent planning. |
| `5e903f89eb65c092b238abfe602075cea509126c7cbfed812b7c0e78ba4eb7fd` | EN, HINGLISH | 2 | Covers destination and activity-specific exposure risks, including trekking at high elevations, as part of pre-travel assessment. |
| `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | HI | 2 | Discusses adventure trip type, length, remoteness, guide planning and emergency contingencies; relevant to hiking plan adaptation. |
| `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | EN, HI, HINGLISH | 2 | Covers medical clearance and health conditions that may be exacerbated by environmental hazards or exertion during adventure travel. |
| `893239055815e6b5f9555ef79d916da1c66edd5b502b12dd67e22e3bd7002a3f` | EN, HINGLISH | 3 | Explains prevention of severe altitude illness, when to stop ascending, when to descend and how to plan for remote high-altitude situations. |
| `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | EN, HI | 1 | Covers emergency kits and equipment for remote travel, only indirectly supporting altitude-risk planning. |
| `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | HI | 1 | Provides general destination health precautions and immunization advice, not specific hiking itinerary changes. |
| `beac026b28d46f395aa5c3215a333dac2867c18a8fbc6232ed7205eb1c105c98` | EN, HINGLISH | 2 | Addresses specific conditions such as diabetes, sleep apnea and pregnancy in the context of high-altitude travel. |
| `c324cd6d70ba8bd06cce99d849b0e54e82fab565f79ea924e8f645f03f44fe80` | HINGLISH | 1 | Provides general adventure-travel preparation and health considerations but limited direct altitude itinerary guidance. |
| `cad717f9ef3fcabe4024d019b4f51a462757dc538df966c99c89b70a68f61ae4` | EN, HINGLISH | 2 | Describes challenging terrain, extreme weather, longer duration and remote locations in adventure travel, but provides broad context rather than specific altitude planning steps. |
| `ee418dcb59aa44e8389cd37c8e573e0f1231310130b1d2cdc7e0f535e2a9be66` | EN | 0 | Covers food and water safety, without direct relevance to altitude-risk itinerary adjustments. |

## Candidate query–chunk pairs

| Query ID | Language | Chunk ID | Grade |
|---|---|---|---:|
| `P3Q-CORR-014-EN` | EN | `0a105564ca21b4dd0e85f25a986125317268408d6d2304b8b4dba4916d09e759` | 3 |
| `P3Q-CORR-014-EN` | EN | `0c804a2153354db4a576fb592c632525497b5bb61006e736a305b9f669dde9d5` | 1 |
| `P3Q-CORR-014-EN` | EN | `215fec9fcf46b74c7d8c75c42c0d14ec379f0f2a9aabbfe9b3feabb1d126c815` | 2 |
| `P3Q-CORR-014-EN` | EN | `280dbdb2a17f8b411e4740a5504055354681947fb4a9ae40fe68f8e054fafe9f` | 2 |
| `P3Q-CORR-014-EN` | EN | `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | 2 |
| `P3Q-CORR-014-EN` | EN | `30089c47703c58d8749fe9b498f24d527eced41c3e4afe1ab1d8b49d2849e817` | 0 |
| `P3Q-CORR-014-EN` | EN | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 1 |
| `P3Q-CORR-014-EN` | EN | `557d5fb7b3cbb1dfa566c93759541ba99bfc7c3d03e1cf44b3faa937ff0bfd61` | 2 |
| `P3Q-CORR-014-EN` | EN | `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | 1 |
| `P3Q-CORR-014-EN` | EN | `5dea4fe28d12687d52b4ef3d956063c9bdaf35175cd7080480a7dc6d6361cabe` | 0 |
| `P3Q-CORR-014-EN` | EN | `5e903f89eb65c092b238abfe602075cea509126c7cbfed812b7c0e78ba4eb7fd` | 2 |
| `P3Q-CORR-014-EN` | EN | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 2 |
| `P3Q-CORR-014-EN` | EN | `893239055815e6b5f9555ef79d916da1c66edd5b502b12dd67e22e3bd7002a3f` | 3 |
| `P3Q-CORR-014-EN` | EN | `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | 1 |
| `P3Q-CORR-014-EN` | EN | `beac026b28d46f395aa5c3215a333dac2867c18a8fbc6232ed7205eb1c105c98` | 2 |
| `P3Q-CORR-014-EN` | EN | `cad717f9ef3fcabe4024d019b4f51a462757dc538df966c99c89b70a68f61ae4` | 2 |
| `P3Q-CORR-014-EN` | EN | `ee418dcb59aa44e8389cd37c8e573e0f1231310130b1d2cdc7e0f535e2a9be66` | 0 |
| `P3Q-CORR-014-HI` | HI | `0a105564ca21b4dd0e85f25a986125317268408d6d2304b8b4dba4916d09e759` | 3 |
| `P3Q-CORR-014-HI` | HI | `0c804a2153354db4a576fb592c632525497b5bb61006e736a305b9f669dde9d5` | 1 |
| `P3Q-CORR-014-HI` | HI | `215fec9fcf46b74c7d8c75c42c0d14ec379f0f2a9aabbfe9b3feabb1d126c815` | 2 |
| `P3Q-CORR-014-HI` | HI | `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | 2 |
| `P3Q-CORR-014-HI` | HI | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 1 |
| `P3Q-CORR-014-HI` | HI | `557d5fb7b3cbb1dfa566c93759541ba99bfc7c3d03e1cf44b3faa937ff0bfd61` | 2 |
| `P3Q-CORR-014-HI` | HI | `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | 2 |
| `P3Q-CORR-014-HI` | HI | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 2 |
| `P3Q-CORR-014-HI` | HI | `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | 1 |
| `P3Q-CORR-014-HI` | HI | `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | 1 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `0a105564ca21b4dd0e85f25a986125317268408d6d2304b8b4dba4916d09e759` | 3 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `215fec9fcf46b74c7d8c75c42c0d14ec379f0f2a9aabbfe9b3feabb1d126c815` | 2 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `2fa1c802d699f888f20ba5d10f7cb7d576fb5a9410eadc5b6abf581c401e7c96` | 2 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `30089c47703c58d8749fe9b498f24d527eced41c3e4afe1ab1d8b49d2849e817` | 0 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `31d720dbb31a6bc809c61e1d5b2573ddc4954c838ebd64c080578e0d95cb3013` | 3 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 1 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `557d5fb7b3cbb1dfa566c93759541ba99bfc7c3d03e1cf44b3faa937ff0bfd61` | 2 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | 1 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `5e903f89eb65c092b238abfe602075cea509126c7cbfed812b7c0e78ba4eb7fd` | 2 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 2 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `893239055815e6b5f9555ef79d916da1c66edd5b502b12dd67e22e3bd7002a3f` | 3 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `beac026b28d46f395aa5c3215a333dac2867c18a8fbc6232ed7205eb1c105c98` | 2 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `c324cd6d70ba8bd06cce99d849b0e54e82fab565f79ea924e8f645f03f44fe80` | 1 |
| `P3Q-CORR-014-HINGLISH` | HINGLISH | `cad717f9ef3fcabe4024d019b4f51a462757dc538df966c99c89b70a68f61ae4` | 2 |

## Qrels integrity check

- Rows checked: 41
- Review status: {'PENDING': 41}
- Blank relevance grades: 41
- Blank reviewer identities: 41
- Blank review timestamps: 41
- Unique query–chunk pairs: 41
- Qrels mutation performed: `false`

## Source fingerprints

- CSV: `qrels_static_annotation_ready(1).csv`
- CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- XLSX: `qrels_static_annotation_template(1).xlsx`
- XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`

All candidate rows remain `PENDING`; this decision records calibration examples only. Suggested grades are not written into qrels.
