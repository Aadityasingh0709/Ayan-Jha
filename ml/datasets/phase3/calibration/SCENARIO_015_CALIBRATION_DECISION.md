# Scenario 015 — Calibration decision

**Title:** Precautions for outdoor travel in strong sun

**Decision:** USER_APPROVED_CALIBRATION_STANDARD
**Approval:** User approved all proposed grades by replying “yess” to the batch approval question.
**Purpose:** Calibration standard only; not qrels human annotation.

## Summary

- Candidate pairs: 43
- Distinct chunks: 23
- Language counts: EN 16, HI 10, HINGLISH 17
- Grade counts (pair-level): 0=7, 1=10, 2=11, 3=15

## Chunk-level decisions

| Chunk ID | Languages | Grade | Rationale |
|---|---|---:|---|
| `0079739df1d1f89df3442c7af8c2a49d38b04c7536f5885f6e51e147efd4fcc1` | EN, HI, HINGLISH | 2 | Explains UV exposure in outdoor activities and related risks, providing useful context but less direct precaution detail than the highest-grade candidates. |
| `0b46c3e8caaf54affb1b4db8a95d0943fa976d4bd2ce3b6a6d3f55885f300261` | EN, HI, HINGLISH | 3 | Provides explicit measures to prevent UV overexposure during outdoor travel, including protective clothing and sun-protection behaviors. |
| `0c74fb887694edcea80b076264763ca9c8136ec037047674ed5320f9384ee951` | EN, HINGLISH | 2 | Contains a limited sun-exposure or UV-related advisory within broader travel-health material. |
| `0c804a2153354db4a576fb592c632525497b5bb61006e736a305b9f669dde9d5` | EN, HINGLISH | 0 | Focuses on insurance, rescue and emergency preparation rather than sun-protection measures. |
| `15c1036ce83d178d0dd954cd51c6d1d01f3fbdf4d48cfc315dde55784076b4ec` | EN, HI, HINGLISH | 3 | Lists personal travel-kit sun-protection items such as sunscreen, lip protection, hats, sunglasses and related supplies. |
| `162d9064afd8fa4566096bd207f5d097ef9c9231799e3c1d5d903ef9a62d8513` | EN, HINGLISH | 3 | Directly discusses sun-protective practices and equipment for travelers exposed to strong sunlight. |
| `20555c58b9135aeeba0b2c04a28aaeaf9507ac19ed0d8e1a457678a99f356dbb` | HI | 2 | Provides useful but partial sun-protection or UV-exposure information for travelers. |
| `303d450cdf14c886ad8e5e2290219cda91b2495814d6e1b515aa32490b9e68c7` | EN, HINGLISH | 1 | Provides a broader travel-health kit inventory, with sun protection as only one part of the content. |
| `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | EN, HI, HINGLISH | 1 | Lists multiple adventure-health hazards and emergency topics, not specifically sun exposure precautions. |
| `40ebd2787bcaf17f5f4b11722d4f1a1429ff4b3990b021759d428bfac389458a` | HINGLISH | 0 | Covers vaccine and infectious-disease risk, not strong-sun precautions. |
| `54d691378c0a0c6e405d222fce80d8ae85ba07bee617868dfaf36da7cc00787f` | EN, HI, HINGLISH | 3 | Explains ways to reduce UV exposure during outdoor travel, including shade, clothing and behavioral precautions. |
| `56b188d03c64237541170e57798b056499420ca9acb0e1e4baba763964cc7241` | HINGLISH | 1 | Provides general pre-travel risk personalization but no focused instructions for strong-sun exposure. |
| `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | HINGLISH | 1 | Addresses general adventure risk assessment and preparation without specific sun-protection instructions. |
| `664ca6458ff2040f4d7952df696d9f2fd7937d981e53fcb8ef3364ffc39910f3` | HINGLISH | 0 | Addresses a separate travel-health topic without meaningful sun-protection guidance. |
| `677981c72f0a143306cb2b02aad2141b39745519d6ab684bf0aab97557550059` | EN, HINGLISH | 3 | Provides practical guidance on sun protection and selecting/using protective measures during exposure. |
| `769e5e955975e9373951964ac0e27f7cf8ccebdfb39bb44a2f0e59c82689126f` | EN | 3 | Covers sun-exposure risk and specific protective actions for travelers, directly addressing strong-sun precautions. |
| `77d2c8f101cc7b2fdb002540721dbc296a7ca72f3cdd1e10cd5233e735b0e714` | EN | 2 | Includes selected sun-protective personal-kit supplies, but does not provide a comprehensive set of outdoor sun precautions. |
| `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | HI, HINGLISH | 1 | Focuses on traveler medical fitness and underlying conditions, with little direct sun-protection content. |
| `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | HI | 1 | Covers emergency and survival equipment for remote adventure travel; only indirectly relevant to sun exposure. |
| `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | EN, HI, HINGLISH | 2 | Includes sunscreen and other destination-health precautions, but covers multiple unrelated health topics. |
| `b1d524ab193aafc17df7d114e7dbed001be6d895f227533d6c6a37ec0ef4d459` | EN | 2 | Discusses UV exposure and related protective considerations, but with narrower coverage than a complete sun-safety answer. |
| `beac026b28d46f395aa5c3215a333dac2867c18a8fbc6232ed7205eb1c105c98` | EN, HI, HINGLISH | 0 | Focuses on altitude-related conditions and pregnancy considerations, not UV or strong-sun precautions. |
| `c0a2971cba56e333a05ba317fa565862ce2979c699db5c8959820fe970495968` | EN | 3 | Directly covers sunscreen and sun-protective measures relevant to travel in high-UV environments. |

## Candidate query–chunk pairs

| Query ID | Language | Chunk ID | Grade |
|---|---|---|---:|
| `P3Q-CORR-015-EN` | EN | `0079739df1d1f89df3442c7af8c2a49d38b04c7536f5885f6e51e147efd4fcc1` | 2 |
| `P3Q-CORR-015-EN` | EN | `0b46c3e8caaf54affb1b4db8a95d0943fa976d4bd2ce3b6a6d3f55885f300261` | 3 |
| `P3Q-CORR-015-EN` | EN | `0c74fb887694edcea80b076264763ca9c8136ec037047674ed5320f9384ee951` | 2 |
| `P3Q-CORR-015-EN` | EN | `0c804a2153354db4a576fb592c632525497b5bb61006e736a305b9f669dde9d5` | 0 |
| `P3Q-CORR-015-EN` | EN | `15c1036ce83d178d0dd954cd51c6d1d01f3fbdf4d48cfc315dde55784076b4ec` | 3 |
| `P3Q-CORR-015-EN` | EN | `162d9064afd8fa4566096bd207f5d097ef9c9231799e3c1d5d903ef9a62d8513` | 3 |
| `P3Q-CORR-015-EN` | EN | `303d450cdf14c886ad8e5e2290219cda91b2495814d6e1b515aa32490b9e68c7` | 1 |
| `P3Q-CORR-015-EN` | EN | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 1 |
| `P3Q-CORR-015-EN` | EN | `54d691378c0a0c6e405d222fce80d8ae85ba07bee617868dfaf36da7cc00787f` | 3 |
| `P3Q-CORR-015-EN` | EN | `677981c72f0a143306cb2b02aad2141b39745519d6ab684bf0aab97557550059` | 3 |
| `P3Q-CORR-015-EN` | EN | `769e5e955975e9373951964ac0e27f7cf8ccebdfb39bb44a2f0e59c82689126f` | 3 |
| `P3Q-CORR-015-EN` | EN | `77d2c8f101cc7b2fdb002540721dbc296a7ca72f3cdd1e10cd5233e735b0e714` | 2 |
| `P3Q-CORR-015-EN` | EN | `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | 2 |
| `P3Q-CORR-015-EN` | EN | `b1d524ab193aafc17df7d114e7dbed001be6d895f227533d6c6a37ec0ef4d459` | 2 |
| `P3Q-CORR-015-EN` | EN | `beac026b28d46f395aa5c3215a333dac2867c18a8fbc6232ed7205eb1c105c98` | 0 |
| `P3Q-CORR-015-EN` | EN | `c0a2971cba56e333a05ba317fa565862ce2979c699db5c8959820fe970495968` | 3 |
| `P3Q-CORR-015-HI` | HI | `0079739df1d1f89df3442c7af8c2a49d38b04c7536f5885f6e51e147efd4fcc1` | 2 |
| `P3Q-CORR-015-HI` | HI | `0b46c3e8caaf54affb1b4db8a95d0943fa976d4bd2ce3b6a6d3f55885f300261` | 3 |
| `P3Q-CORR-015-HI` | HI | `15c1036ce83d178d0dd954cd51c6d1d01f3fbdf4d48cfc315dde55784076b4ec` | 3 |
| `P3Q-CORR-015-HI` | HI | `20555c58b9135aeeba0b2c04a28aaeaf9507ac19ed0d8e1a457678a99f356dbb` | 2 |
| `P3Q-CORR-015-HI` | HI | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 1 |
| `P3Q-CORR-015-HI` | HI | `54d691378c0a0c6e405d222fce80d8ae85ba07bee617868dfaf36da7cc00787f` | 3 |
| `P3Q-CORR-015-HI` | HI | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 1 |
| `P3Q-CORR-015-HI` | HI | `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | 1 |
| `P3Q-CORR-015-HI` | HI | `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | 2 |
| `P3Q-CORR-015-HI` | HI | `beac026b28d46f395aa5c3215a333dac2867c18a8fbc6232ed7205eb1c105c98` | 0 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `0079739df1d1f89df3442c7af8c2a49d38b04c7536f5885f6e51e147efd4fcc1` | 2 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `0b46c3e8caaf54affb1b4db8a95d0943fa976d4bd2ce3b6a6d3f55885f300261` | 3 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `0c74fb887694edcea80b076264763ca9c8136ec037047674ed5320f9384ee951` | 2 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `0c804a2153354db4a576fb592c632525497b5bb61006e736a305b9f669dde9d5` | 0 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `15c1036ce83d178d0dd954cd51c6d1d01f3fbdf4d48cfc315dde55784076b4ec` | 3 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `162d9064afd8fa4566096bd207f5d097ef9c9231799e3c1d5d903ef9a62d8513` | 3 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `303d450cdf14c886ad8e5e2290219cda91b2495814d6e1b515aa32490b9e68c7` | 1 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 1 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `40ebd2787bcaf17f5f4b11722d4f1a1429ff4b3990b021759d428bfac389458a` | 0 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `54d691378c0a0c6e405d222fce80d8ae85ba07bee617868dfaf36da7cc00787f` | 3 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `56b188d03c64237541170e57798b056499420ca9acb0e1e4baba763964cc7241` | 1 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | 1 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `664ca6458ff2040f4d7952df696d9f2fd7937d981e53fcb8ef3364ffc39910f3` | 0 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `677981c72f0a143306cb2b02aad2141b39745519d6ab684bf0aab97557550059` | 3 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 1 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | 2 |
| `P3Q-CORR-015-HINGLISH` | HINGLISH | `beac026b28d46f395aa5c3215a333dac2867c18a8fbc6232ed7205eb1c105c98` | 0 |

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
