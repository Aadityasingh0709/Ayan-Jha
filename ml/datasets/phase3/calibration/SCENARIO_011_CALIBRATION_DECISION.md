# Scenario 011 Calibration Decision

**Scenario:** General health considerations for high-altitude destinations  
**Scenario ID:** `P3Q-CORR-011`  
**Decision:** USER_APPROVED_CALIBRATION_STANDARD  
**Decision date:** 2026-12-31  
**User approval:** "yes"

## Purpose and scope

This record captures the user-approved relevance calibration standard for Scenario 011. It is separate from the qrels human-annotation process. The approved grades below are calibration suggestions only and were not written into the qrels file.

## Query variants and candidate counts

| Language | Query | Candidate pairs |
|---|---|---:|
| EN | What general health considerations apply to high-altitude destinations? | 17 |
| HI | ऊँचाई वाले स्थानों के लिए सामान्य स्वास्थ्य विचार क्या हैं? | 10 |
| HINGLISH | High-altitude destinations ke liye general health considerations kya hain? | 18 |

**Total candidate pairs:** 45  
**Distinct chunks:** 20

## Approved grade standard

| Grade | Meaning |
|---:|---|
| 0 | Not relevant to the query. |
| 1 | Peripheral relevance; provides limited adjacent context. |
| 2 | Substantial relevance; useful but partial or narrower than the query. |
| 3 | Direct relevance; strongly addresses the query. |

## Candidate chunk decisions

| Chunk ID | Languages | Grade | Source | Rationale |
|---|---|---:|---|---|
| `046aa0185eedc60ec603610218ca8eb9d262d7abd104962afbf8706f250cec38` | EN, HINGLISH | 1 | the-pre-travel-consultation.html | Covers self-treatment, carrying medicines, and difficulty accessing reliable medical care in remote settings; useful general context but not specific to high-altitude health. |
| `04907ff2ad5cee07d4f691926a2edbc22bc39e7e45d662cc103a177f01951985` | EN, HINGLISH | 2 | travel-health-kits.html | The expanded travel-health-kit passage explicitly lists high-altitude additions, including items for altitude illness and monitoring; a substantial but kit-focused subset of the broader health considerations. |
| `0a105564ca21b4dd0e85f25a986125317268408d6d2304b8b4dba4916d09e759` | EN, HI, HINGLISH | 3 | high-altitude-travel-and-altitude-illness.html | Directly explains acclimatization, staged ascent, sleeping-altitude limits, and practical prevention steps for altitude illness. |
| `16d233b3922c4ac2cdf5bbd4f95cb12ecff52915f9b0eaf6056971d49deb7a08` | EN, HINGLISH | 1 | the-pre-travel-consultation.html | Discusses underlying health conditions, medication planning, allergies, and destination/activity risks, but does not specifically address altitude-related health considerations. |
| `215fec9fcf46b74c7d8c75c42c0d14ec379f0f2a9aabbfe9b3feabb1d126c815` | EN, HI, HINGLISH | 3 | high-altitude-travel-and-altitude-illness.html | Directly discusses altitude-illness susceptibility, previous response to altitude, altitude exposure, ascent, and traveler risk factors. |
| `31d720dbb31a6bc809c61e1d5b2573ddc4954c838ebd64c080578e0d95cb3013` | EN, HI, HINGLISH | 3 | high-altitude-travel-and-altitude-illness.html | Provides altitude-illness risk categories based on history, sleeping altitude, and ascent rate, with corresponding prevention and medication considerations. |
| `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | EN, HINGLISH | 2 | adventure-travel.html | A broad adventure-travel health checklist that includes altitude illness and related danger signs, but altitude is only one of several topics. |
| `405eb1de9752ebf203188b7cc771fdb5814a4c2da3051507c429d89ffcc55bef` | EN, HI, HINGLISH | 3 | high-altitude-travel-and-altitude-illness.html | Covers altitude-illness syndromes and clinical features, including acute mountain sickness; directly relevant medical information, though focused on illness recognition rather than the full range of planning considerations. |
| `557d5fb7b3cbb1dfa566c93759541ba99bfc7c3d03e1cf44b3faa937ff0bfd61` | EN, HI, HINGLISH | 3 | high-altitude-travel-and-altitude-illness.html | Introduces high-altitude destinations and the environmental and physiological exposures they create, including hypoxia and acclimatization. |
| `5e903f89eb65c092b238abfe602075cea509126c7cbfed812b7c0e78ba4eb7fd` | EN, HI, HINGLISH | 2 | the-pre-travel-consultation.html | Connects destination-specific risks and planned activities with high-elevation travel and altitude illness in a pre-travel assessment; useful but part of a broader risk discussion. |
| `893239055815e6b5f9555ef79d916da1c66edd5b502b12dd67e22e3bd7002a3f` | EN, HI, HINGLISH | 3 | high-altitude-travel-and-altitude-illness.html | Directly covers prevention of severe altitude illness, ascent/descent decisions, remote-area contingencies, and preparation for pre-existing medical conditions. |
| `91a8a4b0842f3b7f15b0099b1e58a3058e95815959096a8ed6780d148c499e9b` | EN, HI, HINGLISH | 2 | the-pre-travel-consultation.html | Provides a broad pre-travel health and risk-assessment checklist, including high-elevation travel and mountain climbing among prior experience and trip details. |
| `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | EN | 2 | adventure-travel.html | Describes expedition-kit additions for high-elevation travel, including altitude-related medicines and emergency equipment; relevant but limited to equipment and preparation. |
| `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | EN, HINGLISH | 1 | the-pre-travel-consultation.html | Covers general destination health topics such as environmental exposure, immunization, vector-borne disease, and personal safety, without a meaningful altitude-specific focus. |
| `beac026b28d46f395aa5c3215a333dac2867c18a8fbc6232ed7205eb1c105c98` | EN, HI, HINGLISH | 3 | high-altitude-travel-and-altitude-illness.html | Directly addresses health considerations for specific conditions at high altitude, including diabetes, sleep apnea, and pregnancy. |
| `bfca62e87b365b16bd4ca4a24d5dbe74384ad1983df60df6ea3b24c4d63b5694` | EN, HINGLISH | 2 | high-altitude-travel-and-altitude-illness.html | Explains recognition and urgent management of high-altitude pulmonary edema; highly relevant to altitude health but narrowly focused on one emergency syndrome. |
| `f2e943c1448a190afb656026267d12a64b031e6e25e940f5a272735238f8b80f` | EN, HINGLISH | 2 | high-altitude-travel-and-altitude-illness.html | Discusses assessment and management of acute mountain sickness, oxygen saturation, and acclimatization progress; relevant but focused on one altitude-illness syndrome. |
| `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | HI | 1 | adventure-travel.html | Provides general adventure-travel pre-trip risk and logistics considerations, including trip type, length, remoteness, and guide preparedness; only indirectly related to high-altitude health. |
| `280dbdb2a17f8b411e4740a5504055354681947fb4a9ae40fe68f8e054fafe9f` | HINGLISH | 2 | the-pre-travel-consultation.html | Outlines general pre-travel health-risk assessment and highlights high-altitude travel as a special-risk example; relevant framework but not altitude-specific guidance. |
| `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | HINGLISH | 2 | adventure-travel.html | Covers medical clearance, chronic conditions, and previous environmental illness including altitude illness; useful traveler-specific context but not detailed altitude guidance. |

## Grade distribution

| Language | Grade 0 | Grade 1 | Grade 2 | Grade 3 | Total |
|---|---:|---:|---:|---:|---:|
| EN | 0 | 3 | 7 | 7 | 17 |
| HI | 0 | 1 | 2 | 7 | 10 |
| HINGLISH | 0 | 3 | 8 | 7 | 18 |
| **Total** | **0** | **7** | **17** | **21** | **45** |

## Qrels integrity verification

- Scenario rows checked: 45
- Review status: all `PENDING`
- Relevance grades blank: 45 of 45
- Reviewer identities blank: 45 of 45
- Review timestamps blank: 45 of 45
- Unique query–chunk pairs: 45
- qrels mutation performed: **false**

The CSV remains an annotation-ready qrels file. Approved grades in this calibration record must not be mistaken for completed human relevance annotations.

## Source file hashes

- `qrels_static_annotation_ready(1).csv`: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- `qrels_static_annotation_template(1).xlsx`: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`

## Candidate-pair ledger

The JSON record contains all 45 exact query–chunk rows, including query IDs and text, language, full chunk and document IDs, source title and URL, jurisdiction, suggested grade, rationale, and qrels-write status.
