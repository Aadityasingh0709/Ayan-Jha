# Scenario 031 — Calibration Decision

**Scenario ID:** `P3Q-CORR-031`  
**Title:** Environmental factors increasing heat risk while hiking  
**Decision:** USER_APPROVED_CALIBRATION_STANDARD  
**Approval:** yes (user approval for the entire batch 029–032)  
**Decision date:** 2026-12-31

## Scope and integrity

- Candidate query–chunk pairs: **39**
- Distinct chunks: **21**
- Languages (pair rows): EN 15, HI 10, HINGLISH 14
- Pair-weighted grade counts: 0=11, 1=14, 2=9, 3=5
- Source CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`
- qrels rows remain `PENDING`; relevance grade, reviewer, and reviewed_at remain blank.
- `qrels_write_status=NOT_WRITTEN` for every candidate. No qrels mutation was performed.

## Queries

- **EN** (`P3Q-CORR-031-EN`): Which environmental factors increase heat risk while hiking?
- **HI** (`P3Q-CORR-031-HI`): पैदल यात्रा में कौन से पर्यावरणीय कारक गर्मी के जोखिम बढ़ाते हैं?
- **HINGLISH** (`P3Q-CORR-031-HINGLISH`): Hiking mein kaunse environmental factors heat risk badhate hain?

## Approved chunk-level calibration assignments

| Chunk ID | Source | Grade | Rationale |
|---|---|---:|---|
| `0c74fb887694edcea80b076264763ca9c8136ec037047674ed5320f9384ee951` | `adventure-travel.html` | 1 | The passage is adjacent to heat risk (for example, a specific illness, individual susceptibility, or general adventure preparation) but does not directly identify the requested environmental factors. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `1583ea9441bab8cabdf7ed67a639a6fcf864ca5aea3309cd1084fdab5540779b` | `sun-exposure-in-travelers.html` | 0 | The passage does not identify environmental causes of hiking-related heat risk; it addresses unrelated travel, medical, or safety information. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `1a547139697dbc1d4af9987b0d07ee1f9bd30eaef33ade51d957975f44f8af30` | `heat-and-cold-illness-in-travelers.html` | 1 | The passage is adjacent to heat risk (for example, a specific illness, individual susceptibility, or general adventure preparation) but does not directly identify the requested environmental factors. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `215fec9fcf46b74c7d8c75c42c0d14ec379f0f2a9aabbfe9b3feabb1d126c815` | `high-altitude-travel-and-altitude-illness.html` | 0 | The passage does not identify environmental causes of hiking-related heat risk; it addresses unrelated travel, medical, or safety information. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `2fa1c802d699f888f20ba5d10f7cb7d576fb5a9410eadc5b6abf581c401e7c96` | `high-altitude-travel-and-altitude-illness.html` | 0 | The passage does not identify environmental causes of hiking-related heat risk; it addresses unrelated travel, medical, or safety information. Passage focus: altitude-related risk rather than environmental heat factors. |
| `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | `adventure-travel.html` | 1 | The passage is adjacent to heat risk (for example, a specific illness, individual susceptibility, or general adventure preparation) but does not directly identify the requested environmental factors. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `557d5fb7b3cbb1dfa566c93759541ba99bfc7c3d03e1cf44b3faa937ff0bfd61` | `high-altitude-travel-and-altitude-illness.html` | 1 | The passage is adjacent to heat risk (for example, a specific illness, individual susceptibility, or general adventure preparation) but does not directly identify the requested environmental factors. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | `heat-and-cold-illness-in-travelers.html` | 3 | The passage directly explains heat illness or the environmental/physiological conditions that make strenuous outdoor activity in hot environments dangerous, closely answering the query. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | `adventure-travel.html` | 0 | The passage does not identify environmental causes of hiking-related heat risk; it addresses unrelated travel, medical, or safety information. Passage focus: general adventure-travel risk or equipment preparation. |
| `62a6c36f9554c3b56b85ea40a3254afcee73a0170041ee504c7c61ae46bbb5df` | `adventure-travel.html` | 0 | The passage does not identify environmental causes of hiking-related heat risk; it addresses unrelated travel, medical, or safety information. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `75a275671c3d69d14b6f00a903d9a0480b8a549bc4891184d8325ec55499492c` | `heat-and-cold-illness-in-travelers.html` | 1 | The passage is adjacent to heat risk (for example, a specific illness, individual susceptibility, or general adventure preparation) but does not directly identify the requested environmental factors. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | `adventure-travel.html` | 1 | The passage is adjacent to heat risk (for example, a specific illness, individual susceptibility, or general adventure preparation) but does not directly identify the requested environmental factors. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | `the-pre-travel-consultation.html` | 0 | The passage does not identify environmental causes of hiking-related heat risk; it addresses unrelated travel, medical, or safety information. Passage focus: sun/UV protection rather than heat-risk drivers. |
| `b70658bc76e994cdef3c9daa93934c970b71b50e6ea903d84047dc8db1f5d205` | `heat-and-cold-illness-in-travelers.html` | 2 | The passage covers a relevant but partial component of heat risk, such as heat exposure, exertion, humidity, acclimatization, or a related environmental condition, without giving a complete factor overview. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `b90240f775c2c398c5978a8271e6f8330c2dace84a197455abd35064b1bc74ab` | `heat-and-cold-illness-in-travelers.html` | 2 | The passage covers a relevant but partial component of heat risk, such as heat exposure, exertion, humidity, acclimatization, or a related environmental condition, without giving a complete factor overview. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `cad717f9ef3fcabe4024d019b4f51a462757dc538df966c99c89b70a68f61ae4` | `adventure-travel.html` | 2 | The passage covers a relevant but partial component of heat risk, such as heat exposure, exertion, humidity, acclimatization, or a related environmental condition, without giving a complete factor overview. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `cc2e027b145e32a6008385042fcaac34d02a0bf079386dafdfed9250bd49ae23` | `heat-and-cold-illness-in-travelers.html` | 0 | The passage does not identify environmental causes of hiking-related heat risk; it addresses unrelated travel, medical, or safety information. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `cfcbc8418ec86f712653aaa81a8795dee401cf5f3e99509ef14a34cfc83b428d` | `sun-exposure-in-travelers.html` | 0 | The passage does not identify environmental causes of hiking-related heat risk; it addresses unrelated travel, medical, or safety information. Passage focus: sun/UV protection rather than heat-risk drivers. |
| `e030c09ae27cb14033ecaa17fbba7ae4afa12469c81f64f420b2e5ef9e3248ad` | `heat-and-cold-illness-in-travelers.html` | 3 | The passage directly explains heat illness or the environmental/physiological conditions that make strenuous outdoor activity in hot environments dangerous, closely answering the query. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `e6e210fe56cc867ef7202bb7c6a60acfaee73fd9a94f8ce9b1a804d1ef0d443b` | `heat-and-cold-illness-in-travelers.html` | 1 | The passage is adjacent to heat risk (for example, a specific illness, individual susceptibility, or general adventure preparation) but does not directly identify the requested environmental factors. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |
| `f0adf6be4782863bf70a492ddc2c7ff0ec9546258c06036c07d14c078ed74084` | `heat-and-cold-illness-in-travelers.html` | 1 | The passage is adjacent to heat risk (for example, a specific illness, individual susceptibility, or general adventure preparation) but does not directly identify the requested environmental factors. Passage focus: heat exposure, sweating, dehydration, or heat acclimatization. |

## Pair-level accounting

The JSON record contains one candidate entry for each language-specific query–chunk pair, with the exact query text, source metadata, approved grade, rationale, and qrels non-write status.

## Calibration-only boundary

This record sets calibration examples only. It is not a human qrels annotation decision, does not mark any row reviewed, and must not be used to fill `relevance_grade`, `reviewer`, or `reviewed_at` in the source CSV/XLSX.
