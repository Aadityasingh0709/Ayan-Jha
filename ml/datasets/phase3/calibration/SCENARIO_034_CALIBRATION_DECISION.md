# Scenario 034 Calibration Decision

**Scenario ID:** `P3Q-CORR-034`  
**Title:** Health information for high-altitude destinations  
**Decision:** `USER_APPROVED_CALIBRATION_STANDARD`  
**Decision date:** 2026-12-31  
**Approval:** “yes”

## Scope and integrity

- Candidate query–chunk pairs: **40**
- Distinct chunks: **19**
- Languages: EN=15, HI=10, HINGLISH=15
- qrels: all scenario rows remain `PENDING`; relevance grades, reviewer, and review timestamp remain blank.
- Calibration grades are recorded only in this decision artifact; no qrels fields were changed.
- Source CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`

## Pair-weighted grade counts

| Grade | Meaning | Pair count |
|---:|---|---:|
| 0 | Not relevant: does not meaningfully answer the query. | 2 |
| 1 | Marginally relevant: related background or adjacent preparation, but not a direct answer. | 5 |
| 2 | Relevant: useful and connected to the query, but partial or narrower in scope. | 18 |
| 3 | Highly relevant: directly addresses the main information need with substantial or central guidance. | 15 |

## Chunk-level decisions

| Chunk ID (prefix) | Grade | Languages | Source | Rationale |
|---|---:|---|---|---|
| `046aa0185e` | 0 | EN | the-pre-travel-consultation.html | The passage focuses on pre-travel self-treatment planning, malaria prophylaxis context, and carrying appropriate medicines; it does not meaningfully answer the query about health preparation and risks specific to high-altitude travel. |
| `04907ff2ad` | 1 | HINGLISH | travel-health-kits.html | The passage offers adjacent context through a list of medicines and treatment options for travel-health-kit use, but does not directly address the query about health preparation and risks specific to high-altitude travel. |
| `0a105564ca` | 3 | EN | high-altitude-travel-and-altitude-illness.html | The passage directly supports the query through altitude acclimatization and the timing and development of altitude illness, providing central guidance for health preparation and risks specific to high-altitude travel. |
| `16d233b392` | 2 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage provides useful partial guidance through special health risks, medication review, medical records, and planning for underlying conditions; it supports one aspect of health preparation and risks specific to high-altitude travel but does not cover the full information need. |
| `215fec9fcf` | 3 | EN, HI, HINGLISH | high-altitude-travel-and-altitude-illness.html | The passage directly supports the query through altitude illness prevention, early activity limits, and avoiding medication-withdrawal confusion, providing central guidance for health preparation and risks specific to high-altitude travel. |
| `280dbdb2a1` | 2 | EN, HINGLISH | the-pre-travel-consultation.html | The passage provides useful partial guidance through the pre-travel consultation risk-assessment, risk-communication, and risk-management framework; it supports one aspect of health preparation and risks specific to high-altitude travel but does not cover the full information need. |
| `2b292cb224` | 2 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage provides useful partial guidance through self-treatable conditions and how remoteness, destination care access, and traveler capability shape preparation; it supports one aspect of health preparation and risks specific to high-altitude travel but does not cover the full information need. |
| `31d720dbb3` | 3 | HINGLISH | high-altitude-travel-and-altitude-illness.html | The passage directly supports the query through risk categories and factors for acute mountain sickness, providing central guidance for health preparation and risks specific to high-altitude travel. |
| `3af8ea04f1` | 2 | EN, HI, HINGLISH | adventure-travel.html | The passage provides useful partial guidance through emergency documents, evacuation contacts, local medical facilities, and adventure-trip preparation; it supports one aspect of health preparation and risks specific to high-altitude travel but does not cover the full information need. |
| `557d5fb7b3` | 3 | EN, HI, HINGLISH | high-altitude-travel-and-altitude-illness.html | The passage directly supports the query through high-altitude destinations and altitude-related travel context, providing central guidance for health preparation and risks specific to high-altitude travel. |
| `56b188d03c` | 3 | HINGLISH | the-pre-travel-consultation.html | The passage directly supports the query through personalizing travel-health advice around likely exposures and traveler circumstances, providing central guidance for health preparation and risks specific to high-altitude travel. |
| `5e903f89eb` | 2 | EN, HINGLISH | the-pre-travel-consultation.html | The passage provides useful partial guidance through traveler characteristics, destination notices, planned activities, and anticipated exposure risks; it supports one aspect of health preparation and risks specific to high-altitude travel but does not cover the full information need. |
| `82f3a54f16` | 2 | EN, HI, HINGLISH | adventure-travel.html | The passage provides useful partial guidance through medical clearance, screening for conditions affected by exertion or environmental hazards, and guided-trip advice; it supports one aspect of health preparation and risks specific to high-altitude travel but does not cover the full information need. |
| `8932390558` | 3 | EN, HI, HINGLISH | high-altitude-travel-and-altitude-illness.html | The passage directly supports the query through the potential for severe altitude illness, evacuation, and serious outcomes, providing central guidance for health preparation and risks specific to high-altitude travel. |
| `91a8a4b084` | 2 | EN, HINGLISH | the-pre-travel-consultation.html | The passage provides useful partial guidance through the pre-travel consultation checklist, medical history, risk assessment, and advice including sunburn; it supports one aspect of health preparation and risks specific to high-altitude travel but does not cover the full information need. |
| `a2dae539d3` | 1 | HI | adventure-travel.html | The passage offers adjacent context through limitations of phones and communication equipment in remote environments, but does not directly address the query about health preparation and risks specific to high-altitude travel. |
| `a9abf47c6e` | 1 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage offers adjacent context through destination precautions involving water, animals, sunscreen, air quality, and immunization counseling, but does not directly address the query about health preparation and risks specific to high-altitude travel. |
| `beac026b28` | 3 | EN, HI, HINGLISH | high-altitude-travel-and-altitude-illness.html | The passage directly supports the query through diabetes-related considerations and monitoring during high-altitude exertion, providing central guidance for health preparation and risks specific to high-altitude travel. |
| `f56a3ff4e5` | 0 | EN | sun-exposure-in-travelers.html | The passage focuses on melanoma evaluation and skin-cancer considerations rather than travel preparation; it does not meaningfully answer the query about health preparation and risks specific to high-altitude travel. |

## Candidate query–chunk pairs

| Query ID | Language | Chunk ID (prefix) | Grade |
|---|---|---|---:|
| `P3Q-CORR-034-EN` | EN | `046aa0185e` | 0 |
| `P3Q-CORR-034-EN` | EN | `0a105564ca` | 3 |
| `P3Q-CORR-034-EN` | EN | `16d233b392` | 2 |
| `P3Q-CORR-034-EN` | EN | `215fec9fcf` | 3 |
| `P3Q-CORR-034-EN` | EN | `280dbdb2a1` | 2 |
| `P3Q-CORR-034-EN` | EN | `2b292cb224` | 2 |
| `P3Q-CORR-034-EN` | EN | `3af8ea04f1` | 2 |
| `P3Q-CORR-034-EN` | EN | `557d5fb7b3` | 3 |
| `P3Q-CORR-034-EN` | EN | `5e903f89eb` | 2 |
| `P3Q-CORR-034-EN` | EN | `82f3a54f16` | 2 |
| `P3Q-CORR-034-EN` | EN | `8932390558` | 3 |
| `P3Q-CORR-034-EN` | EN | `91a8a4b084` | 2 |
| `P3Q-CORR-034-EN` | EN | `a9abf47c6e` | 1 |
| `P3Q-CORR-034-EN` | EN | `beac026b28` | 3 |
| `P3Q-CORR-034-EN` | EN | `f56a3ff4e5` | 0 |
| `P3Q-CORR-034-HI` | HI | `16d233b392` | 2 |
| `P3Q-CORR-034-HI` | HI | `215fec9fcf` | 3 |
| `P3Q-CORR-034-HI` | HI | `2b292cb224` | 2 |
| `P3Q-CORR-034-HI` | HI | `3af8ea04f1` | 2 |
| `P3Q-CORR-034-HI` | HI | `557d5fb7b3` | 3 |
| `P3Q-CORR-034-HI` | HI | `82f3a54f16` | 2 |
| `P3Q-CORR-034-HI` | HI | `8932390558` | 3 |
| `P3Q-CORR-034-HI` | HI | `a2dae539d3` | 1 |
| `P3Q-CORR-034-HI` | HI | `a9abf47c6e` | 1 |
| `P3Q-CORR-034-HI` | HI | `beac026b28` | 3 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `04907ff2ad` | 1 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `16d233b392` | 2 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `215fec9fcf` | 3 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `280dbdb2a1` | 2 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `2b292cb224` | 2 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `31d720dbb3` | 3 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `3af8ea04f1` | 2 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `557d5fb7b3` | 3 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `56b188d03c` | 3 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `5e903f89eb` | 2 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `82f3a54f16` | 2 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `8932390558` | 3 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `91a8a4b084` | 2 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `a9abf47c6e` | 1 |
| `P3Q-CORR-034-HINGLISH` | HINGLISH | `beac026b28` | 3 |

## qrels integrity check

```json
{
  "scenario_rows_checked": 40,
  "review_status_counts": {
    "PENDING": 40
  },
  "relevance_grade_blank_count": 40,
  "reviewer_blank_count": 40,
  "reviewed_at_blank_count": 40,
  "unique_query_chunk_pairs": 40,
  "qrels_mutation_performed": false
}
```

This record is a calibration decision standard only. It is not a completed human qrels annotation.
