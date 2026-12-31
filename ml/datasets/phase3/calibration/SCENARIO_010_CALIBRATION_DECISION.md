# Scenario 010 — Calibration Decision Record

**Scenario ID:** `P3Q-CORR-010`  
**Decision:** `USER_APPROVED_CALIBRATION_STANDARD`  
**Decision date:** `2026-12-31`  
**User approval:** `yes`

## Query variants

- **EN:** What official travel-health topics should I review before choosing a destination?
- **HI:** किसी जगह को चुनने से पहले कौन से आधिकारिक यात्रा-स्वास्थ्य विषय देखें?
- **HINGLISH:** Destination choose karne se pehle official travel-health topics kya review karun?

## Approved calibration summary

- Candidate pairs: **38**
- Distinct candidate chunks: **17**
- Languages: **EN 15, HI 10, HINGLISH 13**
- Grade counts: **0=1, 1=7, 2=15, 3=15**

## Grading scale

- **3 — Direct:** directly supports reviewing official travel-health topics and destination-specific risks before selecting a destination.
- **2 — Substantial:** provides useful destination-health or pre-travel considerations, but with partial coverage.
- **1 — Peripheral:** narrowly or indirectly related to the requested travel-health topic review.
- **0 — Not relevant:** does not meaningfully answer the query.

## Candidate decisions

| Chunk ID prefix | Languages | Grade | Rationale |
|---|---|---:|---|
| `046aa0185eed` | EN, HI, HINGLISH | 1 | Discusses self-treatment, advance medicines and limited access to reliable care. Related to destination health preparation, but it is narrower than a broad review of official destination-health topics. |
| `0c804a215335` | EN | 1 | Covers travel insurance, rescue, evacuation and repatriation. It is adjacent to destination planning and safety, but does not provide the core health-topic review. |
| `16d233b3922c` | EN, HI, HINGLISH | 2 | Covers health conditions, allergies, medication preparation and destination/activity-linked risks. It contributes several relevant health-review topics, though not a comprehensive destination checklist. |
| `280dbdb2a17f` | EN, HI, HINGLISH | 3 | Directly describes the pre-travel consultation and travel-risk assessment, including health background, itinerary, duration, travel purpose and planned activities. |
| `2b292cb224e8` | EN, HI, HINGLISH | 2 | Covers self-treatable conditions and how remoteness, difficulty of travel, availability of reliable medical care and the traveler’s ability shape preparation. |
| `501d530eb7b1` | EN | 1 | Focuses on sunscreen filter availability across regions. This is a relevant but narrow environmental-health consideration. |
| `56b188d03c64` | EN, HI, HINGLISH | 3 | Directly addresses destination-specific risks, likely exposures, traveler characteristics, individual risk and prioritization of health advice. |
| `5dea4fe28d12` | EN | 0 | Focuses on phone compatibility, navigation apps, offline maps and communication equipment. It does not meaningfully address official travel-health topics. |
| `5e903f89eb65` | EN, HI, HINGLISH | 3 | Covers outbreak and safety notices for destinations plus activity-related exposures such as rafting, spelunking, street food and high-altitude travel. |
| `61680cfdd627` | EN, HI, HINGLISH | 2 | Covers adventure-trip type, length, remoteness, participant experience, guide preparedness and medical arrangements. It is relevant to specialist destination planning. |
| `68252ee6c173` | EN | 1 | Explains sunscreen selection and UV protection, but addresses only one narrow topic rather than a broad travel-health review. |
| `82f3a54f168d` | EN, HI, HINGLISH | 2 | Covers medical clearance, chronic conditions, allergies, prior environmental illness and health-related preparation for adventure travel. |
| `91a8a4b0842f` | EN, HI, HINGLISH | 3 | Provides a broad pre-travel checklist spanning medical history, allergies, medications, immunizations, itinerary, season, duration, travel style and activities. |
| `a9abf47c6e39` | EN, HI, HINGLISH | 3 | Lists multiple official pre-travel discussion areas: environmental hazards, immunizations, vector-borne disease, personal safety, respiratory illness and sexual health. |
| `b2bd51cdb716` | EN, HINGLISH | 2 | Covers vaccine considerations linked to travel purpose, season, duration and specific destination. It is one important part of the wider destination-health review. |
| `3dff66d61cf6` | HINGLISH | 1 | Discusses sunscreen-related environmental considerations and destination restrictions. Relevant but narrow and not a general travel-health checklist. |
| `beac026b28d4` | HINGLISH | 2 | Covers health considerations for high-altitude destinations, including diabetes, sleep apnea and pregnancy. Relevant as a destination-specific health topic. |

## Qrels integrity

- Source CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`
- Checked qrels rows: **38**
- All 38 rows remain `PENDING`.
- All relevance-grade fields remain blank.
- Reviewer identities and review timestamps remain blank.
- All 38 query–chunk pairs are unique.
- `qrels_mutation_performed: false`.
- Suggested grades are stored only in this separate calibration decision record; they are not written to qrels.

## Scope note

The candidates are drawn from the current `DEVELOPMENT_CORPUS_US_CDC_ONLY` corpus. This calibration decision does not establish global source coverage or production readiness.

## Candidate-level record

The companion JSON file contains every query–chunk pair with its exact query text, language, full chunk and document IDs, source title and URL, jurisdiction, suggested grade, rationale, and explicit `qrels_write_status: NOT_WRITTEN`.
