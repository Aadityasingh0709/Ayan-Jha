# Scenario 035 Calibration Decision

**Scenario ID:** `P3Q-CORR-035`  
**Title:** Planning safer outdoor activity in hot conditions  
**Decision:** `USER_APPROVED_CALIBRATION_STANDARD`  
**Decision date:** 2026-12-31  
**Approval:** “yes”

## Scope and integrity

- Candidate query–chunk pairs: **43**
- Distinct chunks: **20**
- Languages: EN=17, HI=10, HINGLISH=16
- qrels: all scenario rows remain `PENDING`; relevance grades, reviewer, and review timestamp remain blank.
- Calibration grades are recorded only in this decision artifact; no qrels fields were changed.
- Source CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`

## Pair-weighted grade counts

| Grade | Meaning | Pair count |
|---:|---|---:|
| 0 | Not relevant: does not meaningfully answer the query. | 8 |
| 1 | Marginally relevant: related background or adjacent preparation, but not a direct answer. | 13 |
| 2 | Relevant: useful and connected to the query, but partial or narrower in scope. | 16 |
| 3 | Highly relevant: directly addresses the main information need with substantial or central guidance. | 6 |

## Chunk-level decisions

| Chunk ID (prefix) | Grade | Languages | Source | Rationale |
|---|---:|---|---|---|
| `0079739df1` | 2 | EN, HINGLISH | sun-exposure-in-travelers.html | The passage provides useful partial guidance through ultraviolet exposure during outdoor travel and measures to reduce overexposure; it supports one aspect of safer outdoor activity in hot conditions but does not cover the full information need. |
| `046aa0185e` | 0 | EN, HINGLISH | the-pre-travel-consultation.html | The passage focuses on pre-travel self-treatment planning, malaria prophylaxis context, and carrying appropriate medicines; it does not meaningfully answer the query about safer outdoor activity in hot conditions. |
| `0b46c3e8ca` | 2 | EN | sun-exposure-in-travelers.html | The passage provides useful partial guidance through a sun-exposure-related skin reaction associated with plant contact and UV exposure; it supports one aspect of safer outdoor activity in hot conditions but does not cover the full information need. |
| `0c74fb8876` | 2 | EN, HI, HINGLISH | adventure-travel.html | The passage provides useful partial guidance through wilderness clothing for hot and cold conditions, including sun-protective clothing; it supports one aspect of safer outdoor activity in hot conditions but does not cover the full information need. |
| `16d233b392` | 2 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage provides useful partial guidance through special health risks, medication review, medical records, and planning for underlying conditions; it supports one aspect of safer outdoor activity in hot conditions but does not cover the full information need. |
| `1a54713969` | 2 | EN, HINGLISH | heat-and-cold-illness-in-travelers.html | The passage provides useful partial guidance through heat exhaustion and heat-stroke response, including fluids, shade, cooling, and emergency actions; it supports one aspect of safer outdoor activity in hot conditions but does not cover the full information need. |
| `280dbdb2a1` | 1 | EN | the-pre-travel-consultation.html | The passage offers adjacent context through the pre-travel consultation risk-assessment, risk-communication, and risk-management framework, but does not directly address the query about safer outdoor activity in hot conditions. |
| `3af8ea04f1` | 1 | EN, HI, HINGLISH | adventure-travel.html | The passage offers adjacent context through emergency documents, evacuation contacts, local medical facilities, and adventure-trip preparation, but does not directly address the query about safer outdoor activity in hot conditions. |
| `557d5fb7b3` | 1 | HINGLISH | high-altitude-travel-and-altitude-illness.html | The passage offers adjacent context through high-altitude destinations and altitude-related travel context, but does not directly address the query about safer outdoor activity in hot conditions. |
| `56b188d03c` | 1 | HINGLISH | the-pre-travel-consultation.html | The passage offers adjacent context through personalizing travel-health advice around likely exposures and traveler circumstances, but does not directly address the query about safer outdoor activity in hot conditions. |
| `57ba7304f6` | 3 | EN, HI, HINGLISH | heat-and-cold-illness-in-travelers.html | The passage directly supports the query through heat- and cold-illness risks across climates and preparation with knowledge, clothing, and equipment, providing central guidance for safer outdoor activity in hot conditions. |
| `5dea4fe28d` | 0 | EN, HI | adventure-travel.html | The passage focuses on GPS phones, stored documents, communications, and route-finding equipment; it does not meaningfully answer the query about safer outdoor activity in hot conditions. |
| `61680cfdd6` | 1 | EN, HINGLISH | adventure-travel.html | The passage offers adjacent context through cognitive biases that can cause adventure travelers to miss risk signals or exceed safety limits, but does not directly address the query about safer outdoor activity in hot conditions. |
| `82f3a54f16` | 2 | EN, HI, HINGLISH | adventure-travel.html | The passage provides useful partial guidance through medical clearance, screening for conditions affected by exertion or environmental hazards, and guided-trip advice; it supports one aspect of safer outdoor activity in hot conditions but does not cover the full information need. |
| `a2dae539d3` | 1 | EN, HI | adventure-travel.html | The passage offers adjacent context through limitations of phones and communication equipment in remote environments, but does not directly address the query about safer outdoor activity in hot conditions. |
| `a9abf47c6e` | 1 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage offers adjacent context through destination precautions involving water, animals, sunscreen, air quality, and immunization counseling, but does not directly address the query about safer outdoor activity in hot conditions. |
| `b70658bc76` | 3 | EN, HI, HINGLISH | heat-and-cold-illness-in-travelers.html | The passage directly supports the query through heat acclimatization and limiting strenuous activity during the hottest part of the day, providing central guidance for safer outdoor activity in hot conditions. |
| `cad717f9ef` | 2 | EN, HINGLISH | adventure-travel.html | The passage provides useful partial guidance through adventure travel involving challenging terrain, extreme weather, long duration, and remote locations; it supports one aspect of safer outdoor activity in hot conditions but does not cover the full information need. |
| `cc2e027b14` | 0 | HI, HINGLISH | heat-and-cold-illness-in-travelers.html | The passage focuses on cold-water immersion, drowning risk, and cold-exposed patient response; it does not meaningfully answer the query about safer outdoor activity in hot conditions. |
| `f219cbd4e5` | 0 | EN, HINGLISH | food-and-water-precautions-for-travelers.html | The passage focuses on pool, hot-tub, and recreational-water pathogen risks and water-quality controls; it does not meaningfully answer the query about safer outdoor activity in hot conditions. |

## Candidate query–chunk pairs

| Query ID | Language | Chunk ID (prefix) | Grade |
|---|---|---|---:|
| `P3Q-CORR-035-EN` | EN | `0079739df1` | 2 |
| `P3Q-CORR-035-EN` | EN | `046aa0185e` | 0 |
| `P3Q-CORR-035-EN` | EN | `0b46c3e8ca` | 2 |
| `P3Q-CORR-035-EN` | EN | `0c74fb8876` | 2 |
| `P3Q-CORR-035-EN` | EN | `16d233b392` | 2 |
| `P3Q-CORR-035-EN` | EN | `1a54713969` | 2 |
| `P3Q-CORR-035-EN` | EN | `280dbdb2a1` | 1 |
| `P3Q-CORR-035-EN` | EN | `3af8ea04f1` | 1 |
| `P3Q-CORR-035-EN` | EN | `57ba7304f6` | 3 |
| `P3Q-CORR-035-EN` | EN | `5dea4fe28d` | 0 |
| `P3Q-CORR-035-EN` | EN | `61680cfdd6` | 1 |
| `P3Q-CORR-035-EN` | EN | `82f3a54f16` | 2 |
| `P3Q-CORR-035-EN` | EN | `a2dae539d3` | 1 |
| `P3Q-CORR-035-EN` | EN | `a9abf47c6e` | 1 |
| `P3Q-CORR-035-EN` | EN | `b70658bc76` | 3 |
| `P3Q-CORR-035-EN` | EN | `cad717f9ef` | 2 |
| `P3Q-CORR-035-EN` | EN | `f219cbd4e5` | 0 |
| `P3Q-CORR-035-HI` | HI | `0c74fb8876` | 2 |
| `P3Q-CORR-035-HI` | HI | `16d233b392` | 2 |
| `P3Q-CORR-035-HI` | HI | `3af8ea04f1` | 1 |
| `P3Q-CORR-035-HI` | HI | `57ba7304f6` | 3 |
| `P3Q-CORR-035-HI` | HI | `5dea4fe28d` | 0 |
| `P3Q-CORR-035-HI` | HI | `82f3a54f16` | 2 |
| `P3Q-CORR-035-HI` | HI | `a2dae539d3` | 1 |
| `P3Q-CORR-035-HI` | HI | `a9abf47c6e` | 1 |
| `P3Q-CORR-035-HI` | HI | `b70658bc76` | 3 |
| `P3Q-CORR-035-HI` | HI | `cc2e027b14` | 0 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `0079739df1` | 2 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `046aa0185e` | 0 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `0c74fb8876` | 2 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `16d233b392` | 2 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `1a54713969` | 2 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `3af8ea04f1` | 1 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `557d5fb7b3` | 1 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `56b188d03c` | 1 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `57ba7304f6` | 3 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `61680cfdd6` | 1 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `82f3a54f16` | 2 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `a9abf47c6e` | 1 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `b70658bc76` | 3 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `cad717f9ef` | 2 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `cc2e027b14` | 0 |
| `P3Q-CORR-035-HINGLISH` | HINGLISH | `f219cbd4e5` | 0 |

## qrels integrity check

```json
{
  "scenario_rows_checked": 43,
  "review_status_counts": {
    "PENDING": 43
  },
  "relevance_grade_blank_count": 43,
  "reviewer_blank_count": 43,
  "reviewed_at_blank_count": 43,
  "unique_query_chunk_pairs": 43,
  "qrels_mutation_performed": false
}
```

This record is a calibration decision standard only. It is not a completed human qrels annotation.
