# Shakti Phase 3 — Initial 10-Document Source Drop

Status: RECEIVED FOR REVIEW ONLY — NOT APPROVED FOR INGESTION
Prepared: 2026-12-30

## Scope note

This is an initial technical source sample, not a complete global knowledge corpus. Seven documents are US-focused NWS/FEMA preparedness material. Three documents are WHO/WHO-WMO heat-health publications. All content must retain its jurisdiction and intended audience during retrieval.

## Inventory

| ID | File | Publisher / scope | Content | Rights status |
|---|---|---|---|---|
| S001 | `flood_brochure12A.pdf` | US National Weather Service (NWS) | Flood preparedness and response | Verify document-specific reuse and third-party assets; not cleared yet |
| S002 | `HeatSafety-OnePager-11-29-2018.pdf` | US NWS | Heat safety | Verify document-specific reuse and third-party assets; not cleared yet |
| S003 | `Lightning-Brochure18.pdf` | US NWS | Lightning safety | Verify document-specific reuse and third-party assets; not cleared yet |
| S004 | `HurricaneSafety-OnePager-07-03-18.pdf` | US NWS | Hurricane preparedness and alerts | Verify document-specific reuse and third-party assets; not cleared yet |
| S005 | `TsunamiSafety-OnePager-02-28-2019.pdf` | US NWS | Tsunami preparedness and response | Verify document-specific reuse and third-party assets; not cleared yet |
| S006 | `FLYER-Safety-Tips-WINTER-WEATHER-11-06-25-WEB.pdf` | US NWS | Winter weather safety | Verify document-specific reuse and third-party assets; not cleared yet |
| S007 | `fema_hm-emergency-supply-kit-checklist_english.pdf` | US Federal Emergency Management Agency (FEMA) / Ready campaign | Emergency supply kit checklist | Verify document-specific reuse and third-party assets; not cleared yet |
| S008 | `9789289062930-eng.pdf` | WHO Regional Office for Europe; second edition, 2026 | Heat–health action plans guidance, 296 pages | CC BY-NC-SA 3.0 IGO; non-commercial reuse; attribution; ShareAlike for adaptations; no WHO logo; third-party materials need separate permission. Tailored to WHO European Region but described as adaptable to other contexts. Electronic file incorporates a corrigendum dated 29 October 2026. |
| S009 | `who-heat-infosheet-eng-2026.pdf` | WHO European Region, 2026 | Health advice for hot weather, 1 page | CC BY-NC-SA 3.0 IGO; last updated 4 June 2026. Non-commercial reuse; attribution and ShareAlike obligations apply. |
| S010 | `9789240099814-eng.pdf` | WHO and WMO, 2025 | Climate change and workplace heat stress: technical report and guidance, 96 pages | CC BY-NC-SA 3.0 IGO; non-commercial reuse; attribution; ShareAlike for adaptations; no WHO/WMO logos; third-party photographs/materials need separate permission. |

## Handling rules

1. Do not ingest any document into the production or approved retrieval corpus solely because it was uploaded.
2. Keep the source PDFs immutable and retain their SHA-256 values in `SHA256SUMS.txt`.
3. Record publisher, jurisdiction, audience, publication/update date, canonical URL, licence, permissions, and third-party asset notes at document and chunk level.
4. For WHO CC BY-NC-SA 3.0 IGO documents, do not use in a commercial corpus or product without explicit rights clearance. Adaptations must comply with ShareAlike and attribution conditions. Translations require the licence-prescribed disclaimer. Check each publication's front matter and third-party notices.
5. NWS/FEMA files are US-jurisdiction materials. Do not generalise their thresholds, alert terminology, emergency numbers, evacuation instructions or agency references globally.
6. No licence or reuse permission is assumed for NWS/FEMA files in this manifest. Verify source-level and embedded third-party rights before copying, extracting, adapting, embedding, translating, displaying or redistributing.
7. A document may be approved for link-only reference even when full-text ingestion is not allowed.
8. Uploading a document to this source drop does not itself constitute Product Owner clearance for ingestion.

## Initial content coverage

- US flood, heat, lightning, hurricane, tsunami and winter-weather safety.
- US emergency supply checklist.
- WHO heat-health planning and public heat advice.
- WHO/WMO occupational heat stress.

## Known coverage gaps

- Global country-by-country national meteorological agency publications.
- Country-specific official disaster agencies and alert terminology.
- Official national travel advisories and destination safety guidance.
- Official tourism, heritage and protected-area information.
- Broad activity, packing and destination content.
- Reviewed Hindi and Hinglish source documents.

## Checksum file

See `SHA256SUMS.txt` for the SHA-256 digest of each received PDF.
