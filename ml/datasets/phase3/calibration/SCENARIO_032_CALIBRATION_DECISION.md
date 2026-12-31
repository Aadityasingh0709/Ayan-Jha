# Scenario 032 — Calibration Decision

**Scenario ID:** `P3Q-CORR-032`  
**Title:** Common emergency supplies for a basic kit  
**Decision:** USER_APPROVED_CALIBRATION_STANDARD  
**Approval:** yes (user approval for the entire batch 029–032)  
**Decision date:** 2026-12-31

## Scope and integrity

- Candidate query–chunk pairs: **34**
- Distinct chunks: **16**
- Languages (pair rows): EN 12, HI 10, HINGLISH 12
- Pair-weighted grade counts: 0=4, 1=7, 2=17, 3=6
- Source CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`
- qrels rows remain `PENDING`; relevance grade, reviewer, and reviewed_at remain blank.
- `qrels_write_status=NOT_WRITTEN` for every candidate. No qrels mutation was performed.

## Queries

- **EN** (`P3Q-CORR-032-EN`): What emergency supplies are commonly recommended for a basic kit?
- **HI** (`P3Q-CORR-032-HI`): बुनियादी किट के लिए सामान्य आपातकालीन सामान क्या सुझाए जाते हैं?
- **HINGLISH** (`P3Q-CORR-032-HINGLISH`): Basic emergency kit mein commonly recommended supplies kya hain?

## Approved chunk-level calibration assignments

| Chunk ID | Source | Grade | Rationale |
|---|---|---:|---|
| `046aa0185eedc60ec603610218ca8eb9d262d7abd104962afbf8706f250cec38` | `the-pre-travel-consultation.html` | 2 | The passage gives useful but partial kit context or additional/extended supplies; it contributes to preparation but is narrower or more specialized than a basic inventory. Passage focus: medicines or rehydration supplies. |
| `0c74fb887694edcea80b076264763ca9c8136ec037047674ed5320f9384ee951` | `adventure-travel.html` | 1 | The passage mentions emergency preparation or a narrow health concern but does not provide a meaningful list of basic kit supplies. Passage focus: logistics, rescue, or travel preparation rather than kit inventory. |
| `0c804a2153354db4a576fb592c632525497b5bb61006e736a305b9f669dde9d5` | `adventure-travel.html` | 0 | The passage is unrelated to the requested emergency-kit contents and does not provide a usable supply recommendation. Passage focus: logistics, rescue, or travel preparation rather than kit inventory. |
| `1174a03c1bc81a2680f994510fdc560c7710be1a8aea8936b26e015b333d06ee` | `travel-health-kits.html` | 2 | The passage gives useful but partial kit context or additional/extended supplies; it contributes to preparation but is narrower or more specialized than a basic inventory. Passage focus: specialized first-aid or extended medical supplies. |
| `15c1036ce83d178d0dd954cd51c6d1d01f3fbdf4d48cfc315dde55784076b4ec` | `travel-health-kits.html` | 3 | The passage provides a direct, concrete inventory of commonly recommended personal travel-health or emergency-kit supplies, closely answering the query. Passage focus: personal travel-health-kit contents. |
| `16d233b3922c4ac2cdf5bbd4f95cb12ecff52915f9b0eaf6056971d49deb7a08` | `the-pre-travel-consultation.html` | 2 | The passage gives useful but partial kit context or additional/extended supplies; it contributes to preparation but is narrower or more specialized than a basic inventory. Passage focus: medicines or rehydration supplies. |
| `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | `the-pre-travel-consultation.html` | 1 | The passage mentions emergency preparation or a narrow health concern but does not provide a meaningful list of basic kit supplies. Passage focus: medicines or rehydration supplies. |
| `303d450cdf14c886ad8e5e2290219cda91b2495814d6e1b515aa32490b9e68c7` | `travel-health-kits.html` | 3 | The passage provides a direct, concrete inventory of commonly recommended personal travel-health or emergency-kit supplies, closely answering the query. Passage focus: personal travel-health-kit contents. |
| `31523c563f91a0ed64891b2ed7bcc1f5e0321856c7404735c320342acb5dd690` | `travel-health-kits.html` | 2 | The passage gives useful but partial kit context or additional/extended supplies; it contributes to preparation but is narrower or more specialized than a basic inventory. Passage focus: personal travel-health-kit contents. |
| `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | `adventure-travel.html` | 1 | The passage mentions emergency preparation or a narrow health concern but does not provide a meaningful list of basic kit supplies. Passage focus: specialized first-aid or extended medical supplies. |
| `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | `adventure-travel.html` | 0 | The passage is unrelated to the requested emergency-kit contents and does not provide a usable supply recommendation. Passage focus: medicines or rehydration supplies. |
| `62a6c36f9554c3b56b85ea40a3254afcee73a0170041ee504c7c61ae46bbb5df` | `adventure-travel.html` | 2 | The passage gives useful but partial kit context or additional/extended supplies; it contributes to preparation but is narrower or more specialized than a basic inventory. Passage focus: medicines or rehydration supplies. |
| `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | `adventure-travel.html` | 1 | The passage mentions emergency preparation or a narrow health concern but does not provide a meaningful list of basic kit supplies. Passage focus: medicines or rehydration supplies. |
| `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | `adventure-travel.html` | 2 | The passage gives useful but partial kit context or additional/extended supplies; it contributes to preparation but is narrower or more specialized than a basic inventory. Passage focus: medicines or rehydration supplies. |
| `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | `the-pre-travel-consultation.html` | 0 | The passage is unrelated to the requested emergency-kit contents and does not provide a usable supply recommendation. Passage focus: medicines or rehydration supplies. |
| `b8dbb78e683df22e210f7e2ee7797bdc756fd1ab55994e3b79a1a92215bd0d83` | `travel-health-kits.html` | 2 | The passage gives useful but partial kit context or additional/extended supplies; it contributes to preparation but is narrower or more specialized than a basic inventory. Passage focus: specialized first-aid or extended medical supplies. |

## Pair-level accounting

The JSON record contains one candidate entry for each language-specific query–chunk pair, with the exact query text, source metadata, approved grade, rationale, and qrels non-write status.

## Calibration-only boundary

This record sets calibration examples only. It is not a human qrels annotation decision, does not mark any row reviewed, and must not be used to fill `relevance_grade`, `reviewer`, or `reviewed_at` in the source CSV/XLSX.
