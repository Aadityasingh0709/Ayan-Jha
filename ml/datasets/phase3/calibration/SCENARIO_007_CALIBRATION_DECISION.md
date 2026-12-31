# Scenario 007 Calibration Decision

**Decision:** `USER_APPROVED_CALIBRATION_STANDARD`  
**Scenario:** `P3Q-CORR-007` — Basic items in a personal travel health kit  
**Decision date:** 2026-12-31  
**Approved candidate pairs in the actual pool:** 40

## User approval

> I approve all 40 suggested relevance grades for calibration Scenario 007. Record my approval separately. Do not change qrels rows.

This records approval of calibration suggestions only. It is not completed human relevance annotation.

## Counts from the 40 actual candidate pairs

| Language | Pairs |
|---|---:|
| EN | 15 |
| HI | 10 |
| HINGLISH | 15 |

| Grade | Recomputed count | Meaning |
|---:|---:|---|
| 0 | 3 | Not relevant |
| 1 | 16 | Marginally relevant |
| 2 | 9 | Relevant |
| 3 | 12 | Highly relevant |

The previous assistant summary reported `0=3, 1=17, 2=9, 3=11`. Recomputing the explicit grades in the prior language-specific tables against the 40 existing query–chunk pairs yields `0=3, 1=16, 2=9, 3=12`. The row-level table assignments are preserved below; the discrepancy is flagged rather than silently corrected.

## Approved row-level suggestions

| Language | Query ID | Chunk ID | Grade | Rationale |
|---|---|---|---:|---|
| EN | `P3Q-CORR-007-EN` | `046aa0185eedc60ec603610218ca8eb9d262d7abd104962afbf8706f250cec38` | 2 | Explicitly recommends prescription and nonprescription medications in a travel health kit. |
| EN | `P3Q-CORR-007-EN` | `04907ff2ad5cee07d4f691926a2edbc22bc39e7e45d662cc103a177f01951985` | 1 | Expanded-kit anti-infectives and cardiac medications; specialised rather than basic personal-kit content. |
| EN | `P3Q-CORR-007-EN` | `1174a03c1bc81a2680f994510fdc560c7710be1a8aea8936b26e015b333d06ee` | 1 | Advanced wound-care equipment for expanded kits. |
| EN | `P3Q-CORR-007-EN` | `15c1036ce83d178d0dd954cd51c6d1d01f3fbdf4d48cfc315dde55784076b4ec` | 3 | Lists personal-kit preventive items such as insect repellent, sunscreen, hygiene supplies and water purification. |
| EN | `P3Q-CORR-007-EN` | `16d233b3922c4ac2cdf5bbd4f95cb12ecff52915f9b0eaf6056971d49deb7a08` | 2 | Discusses kit medications and personal medical information. |
| EN | `P3Q-CORR-007-EN` | `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | 0 | General pre-travel consultation topics rather than actual kit contents. |
| EN | `P3Q-CORR-007-EN` | `303d450cdf14c886ad8e5e2290219cda91b2495814d6e1b515aa32490b9e68c7` | 3 | Lists personal-kit medications, instruments, documentation and preventive items. |
| EN | `P3Q-CORR-007-EN` | `31523c563f91a0ed64891b2ed7bcc1f5e0321856c7404735c320342acb5dd690` | 3 | Directly introduces the basic personal travel health kit and its contents. |
| EN | `P3Q-CORR-007-EN` | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 1 | Travel documents, emergency contacts and evacuation information rather than basic kit contents. |
| EN | `P3Q-CORR-007-EN` | `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | 1 | Discusses medical kits and supplies carried on adventure trips without listing basic personal-kit contents. |
| EN | `P3Q-CORR-007-EN` | `62a6c36f9554c3b56b85ea40a3254afcee73a0170041ee504c7c61ae46bbb5df` | 2 | Lists useful adventure safety and emergency supplies, but as additional equipment. |
| EN | `P3Q-CORR-007-EN` | `77d2c8f101cc7b2fdb002540721dbc296a7ca72f3cdd1e10cd5233e735b0e714` | 1 | Diagnostic and specialist equipment for expanded group kits. |
| EN | `P3Q-CORR-007-EN` | `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | 1 | Describes an expanded emergency/survival kit for remote adventure travel, not the basic personal kit. |
| EN | `P3Q-CORR-007-EN` | `b8dbb78e683df22e210f7e2ee7797bdc756fd1ab55994e3b79a1a92215bd0d83` | 1 | Specialised emergency and miscellaneous equipment for expanded kits. |
| EN | `P3Q-CORR-007-EN` | `d6a7072bf45874ea1653dfe36052724882e8a0b4f67ffdbabba8c5ac9e9a18e7` | 3 | Lists personal-kit wound-care and topical-medicine items. |
| HI | `P3Q-CORR-007-HI` | `046aa0185eedc60ec603610218ca8eb9d262d7abd104962afbf8706f250cec38` | 2 | Recommends prescription and nonprescription travel-health medications. |
| HI | `P3Q-CORR-007-HI` | `15c1036ce83d178d0dd954cd51c6d1d01f3fbdf4d48cfc315dde55784076b4ec` | 3 | Lists personal-kit hygiene, insect-protection, sun-protection and water-treatment items. |
| HI | `P3Q-CORR-007-HI` | `16d233b3922c4ac2cdf5bbd4f95cb12ecff52915f9b0eaf6056971d49deb7a08` | 2 | Discusses medication and medical-information preparation. |
| HI | `P3Q-CORR-007-HI` | `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | 0 | General pre-travel consultation topics, not kit contents. |
| HI | `P3Q-CORR-007-HI` | `303d450cdf14c886ad8e5e2290219cda91b2495814d6e1b515aa32490b9e68c7` | 3 | Lists personal-kit medicines, equipment and documentation. |
| HI | `P3Q-CORR-007-HI` | `31523c563f91a0ed64891b2ed7bcc1f5e0321856c7404735c320342acb5dd690` | 3 | Direct explanation of basic personal travel-health kit contents. |
| HI | `P3Q-CORR-007-HI` | `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | 1 | General adventure-trip planning and medical-kit discussion. |
| HI | `P3Q-CORR-007-HI` | `62a6c36f9554c3b56b85ea40a3254afcee73a0170041ee504c7c61ae46bbb5df` | 2 | Useful supplementary safety and emergency equipment. |
| HI | `P3Q-CORR-007-HI` | `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | 3 | Lists emergency kits and safety supplies; the prior Scenario 007 table explicitly assigned grade 3 here, but this conflicts with grade 1 for the identical chunk in EN and Hinglish. |
| HI | `P3Q-CORR-007-HI` | `a9abf47c6e39d35a22dd126b8f52817c553b4acf0c3e10db905a144a54100f5a` | 1 | General preventive travel precautions, including sunscreen and masks. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `046aa0185eedc60ec603610218ca8eb9d262d7abd104962afbf8706f250cec38` | 2 | Recommends prescription and nonprescription medications for a travel kit. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `04907ff2ad5cee07d4f691926a2edbc22bc39e7e45d662cc103a177f01951985` | 1 | Expanded-kit medications rather than basic personal supplies. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `15c1036ce83d178d0dd954cd51c6d1d01f3fbdf4d48cfc315dde55784076b4ec` | 3 | Lists personal-kit preventive items and hygiene supplies. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `16d233b3922c4ac2cdf5bbd4f95cb12ecff52915f9b0eaf6056971d49deb7a08` | 2 | Discusses medication and medical-information preparation. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `2b292cb224e8bf6656615f21f7033b72d3bd3ddb3fc34d8e6282f153d60a1526` | 0 | General pre-travel consultation topics, not kit contents. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `303d450cdf14c886ad8e5e2290219cda91b2495814d6e1b515aa32490b9e68c7` | 3 | Lists personal-kit medications, instruments and documentation. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `31523c563f91a0ed64891b2ed7bcc1f5e0321856c7404735c320342acb5dd690` | 3 | Direct explanation of basic personal travel-health kit contents. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `3af8ea04f1ff473e6fa85b20400a21c71defbcecebce56ab660d3cbed1d5cbfe` | 1 | Emergency travel documents and evacuation information. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `61680cfdd627549f54c04bf4d2eb47f1eed9d5bc3d670a53948efb3800903290` | 1 | General adventure preparation and medical-kit discussion. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `62a6c36f9554c3b56b85ea40a3254afcee73a0170041ee504c7c61ae46bbb5df` | 2 | Useful additional safety and emergency equipment. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `77d2c8f101cc7b2fdb002540721dbc296a7ca72f3cdd1e10cd5233e735b0e714` | 1 | Expanded-kit diagnostic equipment. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `89cfb0bacd5a0c19a6ccad8f1d1f750051dc512872d92956fe232f4e50ef6af8` | 1 | Expanded anti-infective and prescription-medication list. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `a2dae539d3abdf73e8ad03ed5cf0caa032e4806a21463b3249adb465529bf30b` | 1 | Expanded emergency and survival kit rather than the basic personal health kit. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `b8dbb78e683df22e210f7e2ee7797bdc756fd1ab55994e3b79a1a92215bd0d83` | 1 | Specialist wound-care and miscellaneous supplies. |
| HINGLISH | `P3Q-CORR-007-HINGLISH` | `d6a7072bf45874ea1653dfe36052724882e8a0b4f67ffdbabba8c5ac9e9a18e7` | 3 | Direct personal-kit wound-care and topical-medicine items. |

## Reconciliation issues requiring review before clean merge

1. **Nonexistent Hindi pair in the prior response:** The prior Scenario 007 table included `P3Q-CORR-007-HI` + chunk prefix `3af8ea04f1ff` at grade 1. That pair is absent from the uploaded annotation pool and has not been recorded as a candidate. The record contains only the 40 real pairs.
2. **Cross-language grade inconsistency:** The identical chunk `a2dae539d3ab...` was assigned grade 1 for EN, grade 3 for HI and grade 1 for HINGLISH. The underlying passage is the same and the three questions are aligned translations. The grades are preserved as originally suggested and approved; they have not been harmonised.
3. **Grade-count discrepancy:** The previous summary counts (3,17,9,11) do not match the explicit table assignments for the 40 actual rows. Recomputed row-level counts are (3,16,9,12).

## Qrels integrity check

- Rows checked: 40
- Review statuses: `{'PENDING': 40}`
- Blank relevance grades: 40/40
- Blank reviewer identities: 40/40
- Blank review timestamps: 40/40
- Qrels mutation performed: **No**
- All 40 actual query–chunk pairs are present and unique.

## Source artifact hashes

- CSV `qrels_static_annotation_ready(1).csv`: `617bdc8b1e8c139ff89bcae60f911bb10289276002e7d99b730e1a5b0f8fec60`
- XLSX `qrels_static_annotation_template(1).xlsx`: `fa4bbf6292fc1797934928aad0e46dc988fef61b59a6946f826c137c373d2900`

## Decision handling

Keep this record separate from qrels. Do not populate `relevance_grade`, change `review_status`, or add `reviewer` / `reviewed_at` values. Resolve the reconciliation issues before treating Scenario 007 as a clean cross-language calibration example.
