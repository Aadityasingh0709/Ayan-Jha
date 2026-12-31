# Scenario 033 Calibration Decision

**Scenario ID:** `P3Q-CORR-033`  
**Title:** Pre-trip consultation topics for traveler health-risk assessment  
**Decision:** `USER_APPROVED_CALIBRATION_STANDARD`  
**Decision date:** 2026-12-31  
**Approval:** “yes”

## Scope and integrity

- Candidate query–chunk pairs: **36**
- Distinct chunks: **15**
- Languages: EN=13, HI=10, HINGLISH=13
- qrels: all scenario rows remain `PENDING`; relevance grades, reviewer, and review timestamp remain blank.
- Calibration grades are recorded only in this decision artifact; no qrels fields were changed.
- Source CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`

## Pair-weighted grade counts

| Grade | Meaning | Pair count |
|---:|---|---:|
| 0 | Not relevant: does not meaningfully answer the query. | 0 |
| 1 | Marginally relevant: related background or adjacent preparation, but not a direct answer. | 1 |
| 2 | Relevant: useful and connected to the query, but partial or narrower in scope. | 18 |
| 3 | Highly relevant: directly addresses the main information need with substantial or central guidance. | 17 |

## Chunk-level decisions

| Chunk ID (prefix) | Grade | Languages | Source | Rationale |
|---|---:|---|---|---|
| `046aa0185e` | 2 | EN, HINGLISH | the-pre-travel-consultation.html | The passage provides useful partial guidance through pre-travel self-treatment planning, malaria prophylaxis context, and carrying appropriate medicines; it supports one aspect of pre-trip health-risk assessment and consultation topics but does not cover the full information need. |
| `16d233b392` | 3 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage directly supports the query through special health risks, medication review, medical records, and planning for underlying conditions, providing central guidance for pre-trip health-risk assessment and consultation topics. |
| `215fec9fcf` | 2 | HI, HINGLISH | high-altitude-travel-and-altitude-illness.html | The passage provides useful partial guidance through altitude illness prevention, early activity limits, and avoiding medication-withdrawal confusion; it supports one aspect of pre-trip health-risk assessment and consultation topics but does not cover the full information need. |
| `280dbdb2a1` | 3 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage directly supports the query through the pre-travel consultation risk-assessment, risk-communication, and risk-management framework, providing central guidance for pre-trip health-risk assessment and consultation topics. |
| `2b292cb224` | 2 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage provides useful partial guidance through self-treatable conditions and how remoteness, destination care access, and traveler capability shape preparation; it supports one aspect of pre-trip health-risk assessment and consultation topics but does not cover the full information need. |
| `30089c4770` | 2 | EN, HINGLISH | the-pre-travel-consultation.html | The passage provides useful partial guidance through destination-related vaccine information and recommended immunizations; it supports one aspect of pre-trip health-risk assessment and consultation topics but does not cover the full information need. |
| `3af8ea04f1` | 2 | EN | adventure-travel.html | The passage provides useful partial guidance through emergency documents, evacuation contacts, local medical facilities, and adventure-trip preparation; it supports one aspect of pre-trip health-risk assessment and consultation topics but does not cover the full information need. |
| `56b188d03c` | 3 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage directly supports the query through personalizing travel-health advice around likely exposures and traveler circumstances, providing central guidance for pre-trip health-risk assessment and consultation topics. |
| `5e903f89eb` | 3 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage directly supports the query through traveler characteristics, destination notices, planned activities, and anticipated exposure risks, providing central guidance for pre-trip health-risk assessment and consultation topics. |
| `61680cfdd6` | 2 | EN, HI, HINGLISH | adventure-travel.html | The passage provides useful partial guidance through cognitive biases that can cause adventure travelers to miss risk signals or exceed safety limits; it supports one aspect of pre-trip health-risk assessment and consultation topics but does not cover the full information need. |
| `82f3a54f16` | 2 | EN, HI, HINGLISH | adventure-travel.html | The passage provides useful partial guidance through medical clearance, screening for conditions affected by exertion or environmental hazards, and guided-trip advice; it supports one aspect of pre-trip health-risk assessment and consultation topics but does not cover the full information need. |
| `91a8a4b084` | 3 | EN, HINGLISH | the-pre-travel-consultation.html | The passage directly supports the query through the pre-travel consultation checklist, medical history, risk assessment, and advice including sunburn, providing central guidance for pre-trip health-risk assessment and consultation topics. |
| `a9abf47c6e` | 3 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage directly supports the query through destination precautions involving water, animals, sunscreen, air quality, and immunization counseling, providing central guidance for pre-trip health-risk assessment and consultation topics. |
| `b2bd51cdb7` | 2 | EN, HINGLISH | the-pre-travel-consultation.html | The passage provides useful partial guidance through how destination, season, duration, and travel purpose inform vaccine needs; it supports one aspect of pre-trip health-risk assessment and consultation topics but does not cover the full information need. |
| `c7abd12307` | 1 | HI | the-pre-travel-consultation.html | The passage offers adjacent context through pre-exposure vaccination and sexually transmitted infection counseling, but does not directly address the query about pre-trip health-risk assessment and consultation topics. |

## Candidate query–chunk pairs

| Query ID | Language | Chunk ID (prefix) | Grade |
|---|---|---|---:|
| `P3Q-CORR-033-EN` | EN | `046aa0185e` | 2 |
| `P3Q-CORR-033-EN` | EN | `16d233b392` | 3 |
| `P3Q-CORR-033-EN` | EN | `280dbdb2a1` | 3 |
| `P3Q-CORR-033-EN` | EN | `2b292cb224` | 2 |
| `P3Q-CORR-033-EN` | EN | `30089c4770` | 2 |
| `P3Q-CORR-033-EN` | EN | `3af8ea04f1` | 2 |
| `P3Q-CORR-033-EN` | EN | `56b188d03c` | 3 |
| `P3Q-CORR-033-EN` | EN | `5e903f89eb` | 3 |
| `P3Q-CORR-033-EN` | EN | `61680cfdd6` | 2 |
| `P3Q-CORR-033-EN` | EN | `82f3a54f16` | 2 |
| `P3Q-CORR-033-EN` | EN | `91a8a4b084` | 3 |
| `P3Q-CORR-033-EN` | EN | `a9abf47c6e` | 3 |
| `P3Q-CORR-033-EN` | EN | `b2bd51cdb7` | 2 |
| `P3Q-CORR-033-HI` | HI | `16d233b392` | 3 |
| `P3Q-CORR-033-HI` | HI | `215fec9fcf` | 2 |
| `P3Q-CORR-033-HI` | HI | `280dbdb2a1` | 3 |
| `P3Q-CORR-033-HI` | HI | `2b292cb224` | 2 |
| `P3Q-CORR-033-HI` | HI | `56b188d03c` | 3 |
| `P3Q-CORR-033-HI` | HI | `5e903f89eb` | 3 |
| `P3Q-CORR-033-HI` | HI | `61680cfdd6` | 2 |
| `P3Q-CORR-033-HI` | HI | `82f3a54f16` | 2 |
| `P3Q-CORR-033-HI` | HI | `a9abf47c6e` | 3 |
| `P3Q-CORR-033-HI` | HI | `c7abd12307` | 1 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `046aa0185e` | 2 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `16d233b392` | 3 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `215fec9fcf` | 2 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `280dbdb2a1` | 3 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `2b292cb224` | 2 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `30089c4770` | 2 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `56b188d03c` | 3 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `5e903f89eb` | 3 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `61680cfdd6` | 2 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `82f3a54f16` | 2 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `91a8a4b084` | 3 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `a9abf47c6e` | 3 |
| `P3Q-CORR-033-HINGLISH` | HINGLISH | `b2bd51cdb7` | 2 |

## qrels integrity check

```json
{
  "scenario_rows_checked": 36,
  "review_status_counts": {
    "PENDING": 36
  },
  "relevance_grade_blank_count": 36,
  "reviewer_blank_count": 36,
  "reviewed_at_blank_count": 36,
  "unique_query_chunk_pairs": 36,
  "qrels_mutation_performed": false
}
```

This record is a calibration decision standard only. It is not a completed human qrels annotation.
