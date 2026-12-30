# Shakti Phase 3 — Document-Level Source Registry

Status: **RECEIVED FOR REVIEW — NOT ALL APPROVED FOR INGESTION**

The machine-readable registry is
[`ml/datasets/phase3/document_source_registry.json`](../datasets/phase3/document_source_registry.json).
The original PDFs and manifest/checksum files are preserved under
[`ml/datasets/phase3/source_pdfs/`](../datasets/phase3/source_pdfs),
[`SOURCE_MANIFEST.md`](../datasets/phase3/SOURCE_MANIFEST.md), and
[`SHA256SUMS.txt`](../datasets/phase3/SHA256SUMS.txt).

## Initial 10-PDF decisions

| IDs | Publisher / jurisdiction | Licence and reuse decision |
|---|---|---|
| S001–S007 | US NWS/FEMA; United States | `RIGHTS_PENDING`. Publisher authority is clear, but reuse permissions and third-party/embedded image permissions are not verified. Link-only reference only. |
| S008 | WHO Regional Office for Europe; WHO European Region | `CC BY-NC-SA 3.0 IGO`. Non-commercial use only. Adaptations require ShareAlike. No WHO logo. Third-party material requires separate permission. |
| S009 | WHO European Region; WHO European Region | `CC BY-NC-SA 3.0 IGO`. Non-commercial use, attribution and ShareAlike conditions apply. |
| S010 | WHO and WMO; global | `CC BY-NC-SA 3.0 IGO`. Non-commercial use, attribution and ShareAlike apply. No WHO/WMO logos. Photographs require prior permission. |

No WHO PDF is approved for a commercial corpus or product. Any future use
requires explicit rights clearance and compliance with attribution,
ShareAlike, logo and third-party-material requirements.

## CDC decisions

CDC Yellow Book 2026 online chapters were inspected through the CDC online
chapter pages. CDC's
[Use of Agency Materials](https://www.cdc.gov/other/agencymaterials.html)
statement says that most CDC/ATSDR website material is public domain, subject
to:

1. attribution to CDC/ATSDR/HHS;
2. a prominent disclaimer that use does not imply endorsement;
3. no substantive changes;
4. a statement that the material is otherwise available on the agency website
   for no charge.

CDC logos and marks require express written permission. Images may be licensed
from third parties or contractors and are excluded unless permission is
verified.

The following CDC 2026 text pages are approved for text-only ingestion:

- [The Pre-Travel Consultation](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/the-pre-travel-consultation.html)
- [Food and Water Precautions for Travelers](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/food-and-water-precautions-for-travelers.html)
- [Travel Health Kits](https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/travel-health-kits.html)
- [Sun Exposure in Travelers](https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/sun-exposure-in-travelers.html)
- [Heat and Cold Illness in Travelers](https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/heat-and-cold-illness-in-travelers.html)
- [High-Altitude Travel and Altitude Illness](https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html)
- [Adventure Travel](https://www.cdc.gov/yellow-book/hcp/travel-for-work-other/adventure-travel.html)

Destination-specific chapter indexes were reviewed for Africa and the Middle
East, the Americas and the Caribbean, and Asia. Destination chapters are
US CDC travel-health guidance, not a substitute for destination-country
official recommendations. Individual destination chapter text can be considered
for later text-only ingestion after page-specific review and without images.

The Oxford University Press edition is not treated as an approved text-mining
source. No manual PDF download was required for the CDC online chapter pages.

## Required result and chunk attribution

CDC text-only chunks must retain the canonical URL, edition, chapter title,
publication date, publisher, source attribution, public-domain reuse statement,
the no-endorsement disclaimer and an explicit exclusion of third-party images.
