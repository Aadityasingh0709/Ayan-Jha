# Scenario 030 — Calibration Decision

**Scenario ID:** `P3Q-CORR-030`  
**Title:** Reducing UV exposure outdoors  
**Decision:** USER_APPROVED_CALIBRATION_STANDARD  
**Approval:** yes (user approval for the entire batch 029–032)  
**Decision date:** 2026-12-31

## Scope and integrity

- Candidate query–chunk pairs: **40**
- Distinct chunks: **25**
- Languages (pair rows): EN 15, HI 10, HINGLISH 15
- Pair-weighted grade counts: 0=11, 1=6, 2=14, 3=9
- Source CSV SHA-256: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- Source XLSX SHA-256: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`
- qrels rows remain `PENDING`; relevance grade, reviewer, and reviewed_at remain blank.
- `qrels_write_status=NOT_WRITTEN` for every candidate. No qrels mutation was performed.

## Queries

- **EN** (`P3Q-CORR-030-EN`): How can travelers reduce UV exposure outdoors?
- **HI** (`P3Q-CORR-030-HI`): यात्री बाहर पराबैंगनी विकिरण के जोखिम को कैसे कम करें?
- **HINGLISH** (`P3Q-CORR-030-HINGLISH`): Travelers outdoor UV exposure ko kaise reduce karein?

## Approved chunk-level calibration assignments

| Chunk ID | Source | Grade | Rationale |
|---|---|---:|---|
| `0079739df1d1f89df3442c7af8c2a49d38b04c7536f5885f6e51e147efd4fcc1` | `sun-exposure-in-travelers.html` | 2 | The passage provides a useful partial protective measure or relevant UV-risk context, but does not cover the broader set of actions a traveler can take outdoors. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `0b46c3e8caaf54affb1b4db8a95d0943fa976d4bd2ce3b6a6d3f55885f300261` | `sun-exposure-in-travelers.html` | 3 | The passage directly explains an effective outdoor UV-protection action, such as shade/timing, sunscreen use, protective clothing, hats, or sunglasses. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `0d7b28a6d68bed80fccfbe860c4b05de7ba3f40fc818a63cc08ea963dcd62db6` | `sun-exposure-in-travelers.html` | 1 | The passage is adjacent background (such as UV exposure context, product information, or a narrow related issue) but provides little direct guidance for reducing outdoor exposure. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `1583ea9441bab8cabdf7ed67a639a6fcf864ca5aea3309cd1084fdab5540779b` | `sun-exposure-in-travelers.html` | 2 | The passage provides a useful partial protective measure or relevant UV-risk context, but does not cover the broader set of actions a traveler can take outdoors. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `162d9064afd8fa4566096bd207f5d097ef9c9231799e3c1d5d903ef9a62d8513` | `sun-exposure-in-travelers.html` | 2 | The passage provides a useful partial protective measure or relevant UV-risk context, but does not cover the broader set of actions a traveler can take outdoors. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `20555c58b9135aeeba0b2c04a28aaeaf9507ac19ed0d8e1a457678a99f356dbb` | `sun-exposure-in-travelers.html` | 2 | The passage provides a useful partial protective measure or relevant UV-risk context, but does not cover the broader set of actions a traveler can take outdoors. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | `the-pre-travel-consultation.html` | 0 | The passage does not meaningfully explain how to reduce ultraviolet exposure outdoors; its focus is on an unrelated health or travel topic. Passage focus: protective clothing, hats, or eye protection. |
| `30089c47703c58d8749fe9b498f24d527eced41c3e4afe1ab1d8b49d2849e817` | `the-pre-travel-consultation.html` | 0 | The passage does not meaningfully explain how to reduce ultraviolet exposure outdoors; its focus is on an unrelated health or travel topic. Passage focus: protective clothing, hats, or eye protection. |
| `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | `adventure-travel.html` | 0 | The passage does not meaningfully explain how to reduce ultraviolet exposure outdoors; its focus is on an unrelated health or travel topic. Passage focus: protective clothing, hats, or eye protection. |
| `3dff66d61cf68d3a89325f2e51ed8144afb2e7423d2ccb7b018980865262f0e2` | `sun-exposure-in-travelers.html` | 1 | The passage is adjacent background (such as UV exposure context, product information, or a narrow related issue) but provides little direct guidance for reducing outdoor exposure. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `40ebd2787bcaf17f5f4b11722d4f1a1429ff4b3990b021759d428bfac389458a` | `the-pre-travel-consultation.html` | 0 | The passage does not meaningfully explain how to reduce ultraviolet exposure outdoors; its focus is on an unrelated health or travel topic. Passage focus: protective clothing, hats, or eye protection. |
| `4f07f0732e279f9dac7dbd00cf8f38f4639000dc3a8db468a7c93395b40039b9` | `sun-exposure-in-travelers.html` | 2 | The passage provides a useful partial protective measure or relevant UV-risk context, but does not cover the broader set of actions a traveler can take outdoors. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `54d691378c0a0c6e405d222fce80d8ae85ba07bee617868dfaf36da7cc00787f` | `sun-exposure-in-travelers.html` | 3 | The passage directly explains an effective outdoor UV-protection action, such as shade/timing, sunscreen use, protective clothing, hats, or sunglasses. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `557d5fb7b3cbb1dfa566c93759541ba99bfc7c3d03e1cf44b3faa937ff0bfd61` | `high-altitude-travel-and-altitude-illness.html` | 1 | The passage is adjacent background (such as UV exposure context, product information, or a narrow related issue) but provides little direct guidance for reducing outdoor exposure. Passage focus: protective clothing, hats, or eye protection. |
| `57ba7304f624badbe67167aff3e8f837a32b10071a2964f47c6b2321391a8479` | `heat-and-cold-illness-in-travelers.html` | 0 | The passage does not meaningfully explain how to reduce ultraviolet exposure outdoors; its focus is on an unrelated health or travel topic. Passage focus: protective clothing, hats, or eye protection. |
| `62a6c36f9554c3b56b85ea40a3254afcee73a0170041ee504c7c61ae46bbb5df` | `adventure-travel.html` | 2 | The passage provides a useful partial protective measure or relevant UV-risk context, but does not cover the broader set of actions a traveler can take outdoors. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `677981c72f0a143306cb2b02aad2141b39745519d6ab684bf0aab97557550059` | `sun-exposure-in-travelers.html` | 3 | The passage directly explains an effective outdoor UV-protection action, such as shade/timing, sunscreen use, protective clothing, hats, or sunglasses. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `82f3a54f168d1bd45997d96b9dcde9252b6086992cc45125f1df9b9ce3d067d1` | `adventure-travel.html` | 0 | The passage does not meaningfully explain how to reduce ultraviolet exposure outdoors; its focus is on an unrelated health or travel topic. Passage focus: protective clothing, hats, or eye protection. |
| `98f206e48b724956cd59805ad1a5d70e62bee81232662bc2292b8be2880e81d4` | `sun-exposure-in-travelers.html` | 1 | The passage is adjacent background (such as UV exposure context, product information, or a narrow related issue) but provides little direct guidance for reducing outdoor exposure. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | `adventure-travel.html` | 0 | The passage does not meaningfully explain how to reduce ultraviolet exposure outdoors; its focus is on an unrelated health or travel topic. Passage focus: protective clothing, hats, or eye protection. |
| `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | `the-pre-travel-consultation.html` | 2 | The passage provides a useful partial protective measure or relevant UV-risk context, but does not cover the broader set of actions a traveler can take outdoors. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `c0a2971cba56e333a05ba317fa565862ce2979c699db5c8959820fe970495968` | `sun-exposure-in-travelers.html` | 2 | The passage provides a useful partial protective measure or relevant UV-risk context, but does not cover the broader set of actions a traveler can take outdoors. Passage focus: UV exposure, sunscreen, or sun-protection measures. |
| `cffff3437339bed484819d59f388369df119981d482d540e0679e1b0cf8bc4d5` | `travel-health-kits.html` | 0 | The passage does not meaningfully explain how to reduce ultraviolet exposure outdoors; its focus is on an unrelated health or travel topic. Passage focus: unrelated adventure-travel or medical precautions. |
| `ee418dcb59aa44e8389cd37c8e573e0f1231310130b1d2cdc7e0f535e2a9be66` | `food-and-water-precautions-for-travelers.html` | 0 | The passage does not meaningfully explain how to reduce ultraviolet exposure outdoors; its focus is on an unrelated health or travel topic. Passage focus: protective clothing, hats, or eye protection. |
| `ee949a88854cba85f4022275befeb8ac40865ed0e7398a93282788eae2334baf` | `sun-exposure-in-travelers.html` | 3 | The passage directly explains an effective outdoor UV-protection action, such as shade/timing, sunscreen use, protective clothing, hats, or sunglasses. Passage focus: UV exposure, sunscreen, or sun-protection measures. |

## Pair-level accounting

The JSON record contains one candidate entry for each language-specific query–chunk pair, with the exact query text, source metadata, approved grade, rationale, and qrels non-write status.

## Calibration-only boundary

This record sets calibration examples only. It is not a human qrels annotation decision, does not mark any row reviewed, and must not be used to fill `relevance_grade`, `reviewer`, or `reviewed_at` in the source CSV/XLSX.
