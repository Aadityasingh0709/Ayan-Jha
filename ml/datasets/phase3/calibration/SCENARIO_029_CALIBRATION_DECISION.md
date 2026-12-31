# Scenario 029 — Calibration Decision

**Scenario ID:** `P3Q-CORR-029`  
**Title:** Sun protection packing for a tropical trip  
**Decision:** USER_APPROVED_CALIBRATION_STANDARD  
**Approval:** yes (user approval for the entire batch 029–032)  
**Decision date:** 2026-12-31

## Scope and integrity

- Candidate query–chunk pairs: **41**
- Distinct chunks: **23**
- Languages (pair rows): EN 16, HI 10, HINGLISH 15
- Pair-weighted grade counts: 0=8, 1=2, 2=14, 3=17
- Source CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`
- qrels rows remain `PENDING`; relevance grade, reviewer, and reviewed_at remain blank.
- `qrels_write_status=NOT_WRITTEN` for every candidate. No qrels mutation was performed.

## Queries

- **EN** (`P3Q-CORR-029-EN`): What should I pack for sun protection during a tropical trip?
- **HI** (`P3Q-CORR-029-HI`): ट्रॉपिकल यात्रा में धूप से बचाव के लिए मुझे क्या पैक करना चाहिए?
- **HINGLISH** (`P3Q-CORR-029-HINGLISH`): Tropical trip mein sun protection ke liye kya pack karun?

## Approved chunk-level calibration assignments

| Chunk ID | Source | Grade | Rationale |
|---|---|---:|---|
| `0079739df1d1f89df3442c7af8c2a49d38b04c7536f5885f6e51e147efd4fcc1` | `sun-exposure-in-travelers.html` | 1 | The passage offers limited adjacent UV or sunscreen background, but does not provide a practical packing recommendation for sun protection. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `0b46c3e8caaf54affb1b4db8a95d0943fa976d4bd2ce3b6a6d3f55885f300261` | `sun-exposure-in-travelers.html` | 3 | The passage directly identifies or explains actionable sun-protection items and measures suitable for packing, such as sunscreen, SPF lip balm, protective hats/clothing, sunglasses, or sun shelters. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `0c74fb887694edcea80b076264763ca9c8136ec037047674ed5320f9384ee951` | `adventure-travel.html` | 2 | The passage gives useful but partial sun-protection or kit context (for example, product selection, protective measures, or an item mentioned within a broader list), rather than a complete packing answer. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `1583ea9441bab8cabdf7ed67a639a6fcf864ca5aea3309cd1084fdab5540779b` | `sun-exposure-in-travelers.html` | 2 | The passage gives useful but partial sun-protection or kit context (for example, product selection, protective measures, or an item mentioned within a broader list), rather than a complete packing answer. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `15c1036ce83d178d0dd954cd51c6d1d01f3fbdf4d48cfc315dde55784076b4ec` | `travel-health-kits.html` | 3 | The passage directly identifies or explains actionable sun-protection items and measures suitable for packing, such as sunscreen, SPF lip balm, protective hats/clothing, sunglasses, or sun shelters. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `162d9064afd8fa4566096bd207f5d097ef9c9231799e3c1d5d903ef9a62d8513` | `sun-exposure-in-travelers.html` | 2 | The passage gives useful but partial sun-protection or kit context (for example, product selection, protective measures, or an item mentioned within a broader list), rather than a complete packing answer. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `16d233b3922c4ac2cdf5bbd4f95cb12ecff52915f9b0eaf6056971d49deb7a08` | `the-pre-travel-consultation.html` | 2 | The passage gives useful but partial sun-protection or kit context (for example, product selection, protective measures, or an item mentioned within a broader list), rather than a complete packing answer. Passage focus: protective clothing, hats, or eye protection. |
| `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | `the-pre-travel-consultation.html` | 0 | The passage focuses on an unrelated travel, medical, or logistical topic and does not meaningfully identify sun-protection items to pack. Passage focus: protective clothing, hats, or eye protection. |
| `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | `adventure-travel.html` | 0 | The passage focuses on an unrelated travel, medical, or logistical topic and does not meaningfully identify sun-protection items to pack. Passage focus: protective clothing, hats, or eye protection. |
| `54d691378c0a0c6e405d222fce80d8ae85ba07bee617868dfaf36da7cc00787f` | `sun-exposure-in-travelers.html` | 3 | The passage directly identifies or explains actionable sun-protection items and measures suitable for packing, such as sunscreen, SPF lip balm, protective hats/clothing, sunglasses, or sun shelters. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `5dea4fe28d12687d52b4ef3d956063c9bdaf35175cd7080480a7dc6d6361cabe` | `adventure-travel.html` | 0 | The passage focuses on an unrelated travel, medical, or logistical topic and does not meaningfully identify sun-protection items to pack. Passage focus: protective clothing, hats, or eye protection. |
| `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | `adventure-travel.html` | 0 | The passage focuses on an unrelated travel, medical, or logistical topic and does not meaningfully identify sun-protection items to pack. Passage focus: protective clothing, hats, or eye protection. |
| `62a6c36f9554c3b56b85ea40a3254afcee73a0170041ee504c7c61ae46bbb5df` | `adventure-travel.html` | 3 | The passage directly identifies or explains actionable sun-protection items and measures suitable for packing, such as sunscreen, SPF lip balm, protective hats/clothing, sunglasses, or sun shelters. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `677981c72f0a143306cb2b02aad2141b39745519d6ab684bf0aab97557550059` | `sun-exposure-in-travelers.html` | 3 | The passage directly identifies or explains actionable sun-protection items and measures suitable for packing, such as sunscreen, SPF lip balm, protective hats/clothing, sunglasses, or sun shelters. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `68252ee6c173ed7a77cbe4baccf4eef33d3e7d5606c4ba07b4f04746b30a1ffc` | `sun-exposure-in-travelers.html` | 2 | The passage gives useful but partial sun-protection or kit context (for example, product selection, protective measures, or an item mentioned within a broader list), rather than a complete packing answer. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | `adventure-travel.html` | 0 | The passage focuses on an unrelated travel, medical, or logistical topic and does not meaningfully identify sun-protection items to pack. Passage focus: protective clothing, hats, or eye protection. |
| `98f206e48b724956cd59805ad1a5d70e62bee81232662bc2292b8be2880e81d4` | `sun-exposure-in-travelers.html` | 1 | The passage offers limited adjacent UV or sunscreen background, but does not provide a practical packing recommendation for sun protection. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | `adventure-travel.html` | 2 | The passage gives useful but partial sun-protection or kit context (for example, product selection, protective measures, or an item mentioned within a broader list), rather than a complete packing answer. Passage focus: protective clothing, hats, or eye protection. |
| `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | `the-pre-travel-consultation.html` | 2 | The passage gives useful but partial sun-protection or kit context (for example, product selection, protective measures, or an item mentioned within a broader list), rather than a complete packing answer. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `b2bd51cdb71636fd3e59a702e59e2ba98e1a6345f179970f389a57edab44d15e` | `the-pre-travel-consultation.html` | 0 | The passage focuses on an unrelated travel, medical, or logistical topic and does not meaningfully identify sun-protection items to pack. Passage focus: unrelated adventure-travel or medical precautions. |
| `c0a2971cba56e333a05ba317fa565862ce2979c699db5c8959820fe970495968` | `sun-exposure-in-travelers.html` | 3 | The passage directly identifies or explains actionable sun-protection items and measures suitable for packing, such as sunscreen, SPF lip balm, protective hats/clothing, sunglasses, or sun shelters. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `ee949a88854cba85f4022275befeb8ac40865ed0e7398a93282788eae2334baf` | `sun-exposure-in-travelers.html` | 3 | The passage directly identifies or explains actionable sun-protection items and measures suitable for packing, such as sunscreen, SPF lip balm, protective hats/clothing, sunglasses, or sun shelters. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `f0034df83d2464511e517d0ca134e512c21cce3f085d8dbed635991d7feb968c` | `sun-exposure-in-travelers.html` | 2 | The passage gives useful but partial sun-protection or kit context (for example, product selection, protective measures, or an item mentioned within a broader list), rather than a complete packing answer. Passage focus: UV exposure, sunscreen, or sun-protection measures. |

## Pair-level accounting

The JSON record contains one candidate entry for each language-specific query–chunk pair, with the exact query text, source metadata, approved grade, rationale, and qrels non-write status.

## Calibration-only boundary

This record sets calibration examples only. It is not a human qrels annotation decision, does not mark any row reviewed, and must not be used to fill `relevance_grade`, `reviewer`, or `reviewed_at` in the source CSV/XLSX.
