# Phase 3 Query Dataset Repair Report

The original 120-query dataset is preserved unchanged at
`candidate_queries.jsonl`. Its SHA-256 hash remains
`f6603ded8142b1789a79dc4897bb9eac4201788ec56bc0c709544a4548ce6a8d`.

The original audit found 102 exact duplicate rows and 18 distinct exact texts.
The semantic template audit found 16 duplicate groups. The corrected dataset
contains 40 underlying scenarios represented in EN, HI and HINGLISH:
120 distinct query texts and 120 unique query IDs.

The corrected dataset contains all 12 approved intent IDs. It separates
static knowledge questions from live weather, alert, routing and external-data
queries. Live queries are not expected to be answered by the static CDC-only
corpus and must be represented as explicit coverage gaps or out-of-corpus scope.

The unintended leading whitespace in `P3Q-CORR-004-HI` was removed on
2026-12-31. The normalized text is
`साहसिक यात्रा से पहले सामान्य सुरक्षा कदम क्या हैं?`. The corrected query
dataset, corrected pooled annotation artifacts and frozen manifest were
regenerated from the normalized dataset.

The corrected candidate pool contains 1,620 unique query-chunk pairs from
BM25, dense and hybrid RRF top-10 retrieval. All rows remain PENDING and
unreviewed. Benchmarking is disabled by the frozen manifest.
