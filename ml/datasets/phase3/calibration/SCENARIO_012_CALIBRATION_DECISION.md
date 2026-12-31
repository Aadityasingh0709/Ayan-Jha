# Scenario 012 — Calibration Decision

**Decision:** USER_APPROVED_CALIBRATION_STANDARD  
**Approval:** User approved all proposed grades (“yes”)  
**Date:** 2026-12-31  
**Scenario ID:** `P3Q-CORR-012`

## Query variants

| Language | Query | Candidate pairs |
|---|---|---:|
| EN | What should travelers know before visiting remote adventure destinations? | 14 |
| HI | दूरदराज़ साहसिक गंतव्य जाने से पहले यात्रियों को क्या जानना चाहिए? | 10 |
| HINGLISH | Remote adventure destination visit karne se pehle kya jaana chahiye? | 14 |

## Approved grade standard

| Grade | Candidate pairs | Meaning |
|---:|---:|---|
| 0 | 0 | Not relevant |
| 1 | 1 | Peripheral relevance |
| 2 | 19 | Substantial but partial or narrower relevance |
| 3 | 18 | Direct relevance |
| **Total** | **38** | **18 distinct chunks** |

## Distinct chunk decisions

| Chunk ID prefix | Language(s) | Grade | Rationale |
|---|---|---:|---|
| `0c804a215335` | EN, HI, HINGLISH | 2 | Covers insurance, rescue, evacuation, repatriation, first-aid training and emergency resources for adventure travel; useful preparation guidance, although it is not a complete overview of destination hazards. |
| `16d233b3922c` | EN, HI | 2 | Covers health conditions, medication preparation, allergies and special health risks related to destinations and activities; relevant health preparation but narrower than the full remote-adventure question. |
| `215fec9fcf46` | HI | 2 | Explains altitude-illness susceptibility and risk factors, including previous response, sleeping altitude and rate of ascent; relevant but specific to high-altitude travel. |
| `3af8ea04f1ff` | EN, HI, HINGLISH | 3 | Provides adventure-specific health and safety topics including altitude illness, anaphylaxis, wound care, frostbite, heat stroke, hypothermia and rabies, alongside emergency-resource preparation. |
| `40ebd2787bca` | EN | 2 | Provides destination- and activity-dependent vaccine considerations, including tick-borne encephalitis, typhoid and yellow fever; a useful but narrower infectious-disease topic. |
| `57ba7304f624` | EN, HINGLISH | 2 | Explains heat and cold exposure risks in mountains, deserts and strenuous outdoor activities, including preparation with knowledge, clothing and equipment; one important subset of remote-adventure health risks. |
| `5dea4fe28d12` | EN, HI, HINGLISH | 2 | Covers communication and route-finding equipment such as GPS, offline maps and communication backups for adventure travel; useful logistical preparation for remote destinations. |
| `5e903f89eb65` | HINGLISH | 3 | Directly addresses traveler characteristics, destination outbreak notices, planned activities and anticipated exposures, then describes communicating destination-specific risks and preventive measures. |
| `61680cfdd627` | EN, HI, HINGLISH | 3 | Covers adventure-travel risk assessment, trip type, duration and remoteness, guide experience, contingency plans, medical supplies and emergency preparedness. |
| `62a6c36f9554` | EN, HINGLISH | 2 | Provides a concrete additional safety-equipment checklist for adventure travelers; useful preparation guidance, but limited to equipment rather than all destination considerations. |
| `82f3a54f168d` | EN, HI, HINGLISH | 2 | Covers medical clearance, chronic conditions, prior environmental illness, medication needs and health risks associated with strenuous or stressful travel. |
| `893239055815` | EN | 2 | Explains serious altitude-illness prevention, descent and emergency considerations for remote high-altitude travel; directly relevant to one important adventure setting. |
| `91a8a4b0842f` | EN, HINGLISH | 3 | Provides a broad pre-travel consultation checklist spanning medical history, allergies, immunizations, prior travel, destination, itinerary, timing, duration, travel style and activities. |
| `a2dae539d3ab` | EN, HI, HINGLISH | 3 | Explains emergency kits for adventure travel and how equipment and medications may need to be augmented for high elevation, jungle, open ocean, polar and other remote environments. |
| `a9abf47c6e39` | EN, HI, HINGLISH | 3 | Covers a range of destination-specific health precautions, immunizations, vector-borne disease risks, food and water exposure, environmental hazards and personal safety. |
| `b2bd51cdb716` | HINGLISH | 2 | Explains how vaccine needs depend on destination, season, duration and purpose of travel; relevant to destination health preparation, but limited to immunization planning. |
| `c7abd12307b0` | HINGLISH | 1 | Discusses sexual-health, STI, travelers’ diarrhea and food- and water-borne illness counseling; relevant health topics but a narrow subset of the broader remote-adventure question. |
| `cad717f9ef3f` | EN, HI, HINGLISH | 3 | Directly describes adventure travel and why its challenging terrain, extreme weather, long duration and remote locations raise illness and injury risks; it is a core overview of the scenario topic. |

## Candidate-pair ledger

Each source query–chunk pair is listed separately. The query, document and chunk identifiers below are taken from the frozen static annotation CSV.

| Query ID | Language | Chunk ID | Grade |
|---|---|---|---:|
| `P3Q-CORR-012-EN` | EN | `0c804a2153354db4a576fb592c632525497b5bb61006e736a305b9f669dde9d5` | 2 |
| `P3Q-CORR-012-EN` | EN | `16d233b3922c4ac2cdf5bbd4f95cb12ecff52915f9b0eaf6056971d49deb7a08` | 2 |
| `P3Q-CORR-012-EN` | EN | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 3 |
| `P3Q-CORR-012-EN` | EN | `40ebd2787bcaf17f5f4b11722d4f1a1429ff4b3990b021759d428bfac389458a` | 2 |
| `P3Q-CORR-012-EN` | EN | `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | 2 |
| `P3Q-CORR-012-EN` | EN | `5dea4fe28d12687d52b4ef3d956063c9bdaf35175cd7080480a7dc6d6361cabe` | 2 |
| `P3Q-CORR-012-EN` | EN | `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | 3 |
| `P3Q-CORR-012-EN` | EN | `62a6c36f9554c3b56b85ea40a3254afcee73a0170041ee504c7c61ae46bbb5df` | 2 |
| `P3Q-CORR-012-EN` | EN | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 2 |
| `P3Q-CORR-012-EN` | EN | `893239055815e6b5f9555ef79d916da1c66edd5b502b12dd67e22e3bd7002a3f` | 2 |
| `P3Q-CORR-012-EN` | EN | `91a8a4b0842f3b7f15b0099b1e58a3058e95815959096a8ed6780d148c499e9b` | 3 |
| `P3Q-CORR-012-EN` | EN | `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | 3 |
| `P3Q-CORR-012-EN` | EN | `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | 3 |
| `P3Q-CORR-012-EN` | EN | `cad717f9ef3fcabe4024d019b4f51a462757dc538df966c99c89b70a68f61ae4` | 3 |
| `P3Q-CORR-012-HI` | HI | `0c804a2153354db4a576fb592c632525497b5bb61006e736a305b9f669dde9d5` | 2 |
| `P3Q-CORR-012-HI` | HI | `16d233b3922c4ac2cdf5bbd4f95cb12ecff52915f9b0eaf6056971d49deb7a08` | 2 |
| `P3Q-CORR-012-HI` | HI | `215fec9fcf46b74c7d8c75c42c0d14ec379f0f2a9aabbfe9b3feabb1d126c815` | 2 |
| `P3Q-CORR-012-HI` | HI | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 3 |
| `P3Q-CORR-012-HI` | HI | `5dea4fe28d12687d52b4ef3d956063c9bdaf35175cd7080480a7dc6d6361cabe` | 2 |
| `P3Q-CORR-012-HI` | HI | `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | 3 |
| `P3Q-CORR-012-HI` | HI | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 2 |
| `P3Q-CORR-012-HI` | HI | `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | 3 |
| `P3Q-CORR-012-HI` | HI | `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | 3 |
| `P3Q-CORR-012-HI` | HI | `cad717f9ef3fcabe4024d019b4f51a462757dc538df966c99c89b70a68f61ae4` | 3 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `0c804a2153354db4a576fb592c632525497b5bb61006e736a305b9f669dde9d5` | 2 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 3 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | 2 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `5dea4fe28d12687d52b4ef3d956063c9bdaf35175cd7080480a7dc6d6361cabe` | 2 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `5e903f89eb65c092b238abfe602075cea509126c7cbfed812b7c0e78ba4eb7fd` | 3 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | 3 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `62a6c36f9554c3b56b85ea40a3254afcee73a0170041ee504c7c61ae46bbb5df` | 2 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | 2 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `91a8a4b0842f3b7f15b0099b1e58a3058e95815959096a8ed6780d148c499e9b` | 3 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | 3 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | 3 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `b2bd51cdb71636fd3e59a702e59e2ba98e1a6345f179970f389a57edab44d15e` | 2 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `c7abd12307b0347f183aa771f68ebfa8686f8ec5e09ce78f7ebe1f417f2fee66` | 1 |
| `P3Q-CORR-012-HINGLISH` | HINGLISH | `cad717f9ef3fcabe4024d019b4f51a462757dc538df966c99c89b70a68f61ae4` | 3 |

## Qrels integrity check

- Candidate rows checked: **38**.
- Review status: **38 `PENDING`**.
- Blank relevance grades: **38**.
- Blank reviewer identities: **38**.
- Blank review timestamps: **38**.
- Unique query–chunk pairs: **38**.
- Qrels mutation performed: **No**.
- Every candidate has `qrels_write_status=NOT_WRITTEN` and `annotation_review_status_at_recording=PENDING`.

## Source artifacts

- Static annotation CSV: `qrels_static_annotation_ready(1).csv` — SHA-256 `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`.
- Static annotation XLSX: `qrels_static_annotation_template(1).xlsx` — SHA-256 `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`.

## Scope note

The supplied corpus rows identify the jurisdiction as `US` and the source documents as CDC Yellow Book chapters. This calibration record evaluates relevance against the existing development corpus; it does not claim global source coverage or production readiness.

## Preservation note

This approved calibration record is separate from human qrels annotation. Do not write the proposed grades, reviewer identities or timestamps into the qrels CSV/XLSX. Existing qrels rows remain `PENDING` with those fields blank.
