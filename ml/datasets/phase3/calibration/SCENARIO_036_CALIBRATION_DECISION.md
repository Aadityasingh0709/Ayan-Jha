# Scenario 036 Calibration Decision

**Scenario ID:** `P3Q-CORR-036`  
**Title:** Weather-related preparation before international travel  
**Decision:** `USER_APPROVED_CALIBRATION_STANDARD`  
**Decision date:** 2026-12-31  
**Approval:** “yes”

## Scope and integrity

- Candidate query–chunk pairs: **42**
- Distinct chunks: **20**
- Languages: EN=16, HI=10, HINGLISH=16
- qrels: all scenario rows remain `PENDING`; relevance grades, reviewer, and review timestamp remain blank.
- Calibration grades are recorded only in this decision artifact; no qrels fields were changed.
- Source CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`

## Pair-weighted grade counts

| Grade | Meaning | Pair count |
|---:|---|---:|
| 0 | Not relevant: does not meaningfully answer the query. | 7 |
| 1 | Marginally relevant: related background or adjacent preparation, but not a direct answer. | 21 |
| 2 | Relevant: useful and connected to the query, but partial or narrower in scope. | 11 |
| 3 | Highly relevant: directly addresses the main information need with substantial or central guidance. | 3 |

## Chunk-level decisions

| Chunk ID (prefix) | Grade | Languages | Source | Rationale |
|---|---:|---|---|---|
| `0079739df1` | 2 | HINGLISH | sun-exposure-in-travelers.html | The passage provides useful partial guidance through ultraviolet exposure during outdoor travel and measures to reduce overexposure; it supports one aspect of weather-related preparation before an international trip but does not cover the full information need. |
| `046aa0185e` | 0 | EN, HINGLISH | the-pre-travel-consultation.html | The passage focuses on pre-travel self-treatment planning, malaria prophylaxis context, and carrying appropriate medicines; it does not meaningfully answer the query about weather-related preparation before an international trip. |
| `08783486b4` | 1 | HI | the-pre-travel-consultation.html | The passage offers adjacent context through seasonal and destination-related infectious-disease and vaccine information, but does not directly address the query about weather-related preparation before an international trip. |
| `0c74fb8876` | 2 | EN, HI, HINGLISH | adventure-travel.html | The passage provides useful partial guidance through wilderness clothing for hot and cold conditions, including sun-protective clothing; it supports one aspect of weather-related preparation before an international trip but does not cover the full information need. |
| `16d233b392` | 1 | EN, HINGLISH | the-pre-travel-consultation.html | The passage offers adjacent context through special health risks, medication review, medical records, and planning for underlying conditions, but does not directly address the query about weather-related preparation before an international trip. |
| `280dbdb2a1` | 1 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage offers adjacent context through the pre-travel consultation risk-assessment, risk-communication, and risk-management framework, but does not directly address the query about weather-related preparation before an international trip. |
| `2b292cb224` | 1 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage offers adjacent context through self-treatable conditions and how remoteness, destination care access, and traveler capability shape preparation, but does not directly address the query about weather-related preparation before an international trip. |
| `30089c4770` | 1 | EN | the-pre-travel-consultation.html | The passage offers adjacent context through destination-related vaccine information and recommended immunizations, but does not directly address the query about weather-related preparation before an international trip. |
| `3af8ea04f1` | 1 | EN, HI, HINGLISH | adventure-travel.html | The passage offers adjacent context through emergency documents, evacuation contacts, local medical facilities, and adventure-trip preparation, but does not directly address the query about weather-related preparation before an international trip. |
| `501d530eb7` | 1 | EN | sun-exposure-in-travelers.html | The passage offers adjacent context through chemical UV filters and sunscreen product availability and regulatory context, but does not directly address the query about weather-related preparation before an international trip. |
| `57ba7304f6` | 3 | EN, HI, HINGLISH | heat-and-cold-illness-in-travelers.html | The passage directly supports the query through heat- and cold-illness risks across climates and preparation with knowledge, clothing, and equipment, providing central guidance for weather-related preparation before an international trip. |
| `5dea4fe28d` | 0 | EN, HI, HINGLISH | adventure-travel.html | The passage focuses on GPS phones, stored documents, communications, and route-finding equipment; it does not meaningfully answer the query about weather-related preparation before an international trip. |
| `5e903f89eb` | 1 | EN, HI | the-pre-travel-consultation.html | The passage offers adjacent context through traveler characteristics, destination notices, planned activities, and anticipated exposure risks, but does not directly address the query about weather-related preparation before an international trip. |
| `61680cfdd6` | 2 | HINGLISH | adventure-travel.html | The passage provides useful partial guidance through cognitive biases that can cause adventure travelers to miss risk signals or exceed safety limits; it supports one aspect of weather-related preparation before an international trip but does not cover the full information need. |
| `82f3a54f16` | 1 | EN, HI, HINGLISH | adventure-travel.html | The passage offers adjacent context through medical clearance, screening for conditions affected by exertion or environmental hazards, and guided-trip advice, but does not directly address the query about weather-related preparation before an international trip. |
| `91a8a4b084` | 2 | EN, HINGLISH | the-pre-travel-consultation.html | The passage provides useful partial guidance through the pre-travel consultation checklist, medical history, risk assessment, and advice including sunburn; it supports one aspect of weather-related preparation before an international trip but does not cover the full information need. |
| `a9abf47c6e` | 2 | EN, HI, HINGLISH | the-pre-travel-consultation.html | The passage provides useful partial guidance through destination precautions involving water, animals, sunscreen, air quality, and immunization counseling; it supports one aspect of weather-related preparation before an international trip but does not cover the full information need. |
| `b2bd51cdb7` | 1 | EN, HINGLISH | the-pre-travel-consultation.html | The passage offers adjacent context through how destination, season, duration, and travel purpose inform vaccine needs, but does not directly address the query about weather-related preparation before an international trip. |
| `cad717f9ef` | 2 | HINGLISH | adventure-travel.html | The passage provides useful partial guidance through adventure travel involving challenging terrain, extreme weather, long duration, and remote locations; it supports one aspect of weather-related preparation before an international trip but does not cover the full information need. |
| `ee418dcb59` | 0 | EN, HINGLISH | food-and-water-precautions-for-travelers.html | The passage focuses on food safety and keeping perishable food cold during transit; it does not meaningfully answer the query about weather-related preparation before an international trip. |

## Candidate query–chunk pairs

| Query ID | Language | Chunk ID (prefix) | Grade |
|---|---|---|---:|
| `P3Q-CORR-036-EN` | EN | `046aa0185e` | 0 |
| `P3Q-CORR-036-EN` | EN | `0c74fb8876` | 2 |
| `P3Q-CORR-036-EN` | EN | `16d233b392` | 1 |
| `P3Q-CORR-036-EN` | EN | `280dbdb2a1` | 1 |
| `P3Q-CORR-036-EN` | EN | `2b292cb224` | 1 |
| `P3Q-CORR-036-EN` | EN | `30089c4770` | 1 |
| `P3Q-CORR-036-EN` | EN | `3af8ea04f1` | 1 |
| `P3Q-CORR-036-EN` | EN | `501d530eb7` | 1 |
| `P3Q-CORR-036-EN` | EN | `57ba7304f6` | 3 |
| `P3Q-CORR-036-EN` | EN | `5dea4fe28d` | 0 |
| `P3Q-CORR-036-EN` | EN | `5e903f89eb` | 1 |
| `P3Q-CORR-036-EN` | EN | `82f3a54f16` | 1 |
| `P3Q-CORR-036-EN` | EN | `91a8a4b084` | 2 |
| `P3Q-CORR-036-EN` | EN | `a9abf47c6e` | 2 |
| `P3Q-CORR-036-EN` | EN | `b2bd51cdb7` | 1 |
| `P3Q-CORR-036-EN` | EN | `ee418dcb59` | 0 |
| `P3Q-CORR-036-HI` | HI | `08783486b4` | 1 |
| `P3Q-CORR-036-HI` | HI | `0c74fb8876` | 2 |
| `P3Q-CORR-036-HI` | HI | `280dbdb2a1` | 1 |
| `P3Q-CORR-036-HI` | HI | `2b292cb224` | 1 |
| `P3Q-CORR-036-HI` | HI | `3af8ea04f1` | 1 |
| `P3Q-CORR-036-HI` | HI | `57ba7304f6` | 3 |
| `P3Q-CORR-036-HI` | HI | `5dea4fe28d` | 0 |
| `P3Q-CORR-036-HI` | HI | `5e903f89eb` | 1 |
| `P3Q-CORR-036-HI` | HI | `82f3a54f16` | 1 |
| `P3Q-CORR-036-HI` | HI | `a9abf47c6e` | 2 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `0079739df1` | 2 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `046aa0185e` | 0 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `0c74fb8876` | 2 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `16d233b392` | 1 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `280dbdb2a1` | 1 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `2b292cb224` | 1 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `3af8ea04f1` | 1 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `57ba7304f6` | 3 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `5dea4fe28d` | 0 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `61680cfdd6` | 2 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `82f3a54f16` | 1 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `91a8a4b084` | 2 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `a9abf47c6e` | 2 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `b2bd51cdb7` | 1 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `cad717f9ef` | 2 |
| `P3Q-CORR-036-HINGLISH` | HINGLISH | `ee418dcb59` | 0 |

## qrels integrity check

```json
{
  "scenario_rows_checked": 42,
  "review_status_counts": {
    "PENDING": 42
  },
  "relevance_grade_blank_count": 42,
  "reviewer_blank_count": 42,
  "reviewed_at_blank_count": 42,
  "unique_query_chunk_pairs": 42,
  "qrels_mutation_performed": false
}
```

This record is a calibration decision standard only. It is not a completed human qrels annotation.
