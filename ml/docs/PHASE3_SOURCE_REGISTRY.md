# Shakti ML Phase 3 — Global Official Knowledge Source Registry

**Prepared:** 29 December 2026  
**Product Owner-approved Phase 3 scope:** Global knowledge coverage; query languages `EN`, `HI`, `HINGLISH`; official sources only.  
**Registry state:** Candidate registry for discovery and due diligence. An entry is **not approved for ingestion or redistribution** merely because it appears here.

## 1. Purpose and operating rule

This registry defines official source families that Shakti may use for static, durable knowledge retrieval. It is not a live weather, alert, route, closure, opening-hours, or emergency feed registry.

The system must resolve authority by **topic and jurisdiction**. An international organization may provide global terminology or general guidance; a national or sub-national authority is authoritative for its own jurisdiction and remit. Do not treat one country's advice as universal advice for every traveller.

Every source must pass these gates before ingestion:

1. Publisher identity and official-domain ownership verified.
2. Authority is appropriate for the exact content domain and geographic jurisdiction.
3. Canonical URL and stable document identity recorded.
4. Publication date, revision/update date, retrieval date, and known validity interval captured where available.
5. Terms, licence, copyright, database rights, robots/access rules, caching and redistribution permissions checked and documented.
6. Language and translation provenance recorded.
7. Source-specific review interval and expiry policy assigned by a human maintainer; do not invent a universal TTL.
8. Source content inspected for completeness, duplicates, broken tables, PDF extraction errors and unsafe embedded content.

`OFFICIAL` does not automatically mean `OPEN-LICENSED`. Do not crawl, bulk-download, mirror, or redistribute until the relevant rights and access terms are reviewed. WMO's data-exchange policy applies to the defined exchange of Earth-system data among Members; it is not blanket permission to copy every webpage or document.

## 2. Authority tiers

| Tier | Definition | Permitted role |
|---|---|---|
| A — International intergovernmental | Treaty-based / UN-system organization with a defined global remit (e.g. WMO, WHO, UNDRR, UN Tourism, UNESCO) | Global definitions, standards, general guidance, global indices and source discovery within its mandate. |
| B — National government / statutory authority | Official national meteorological, hydrological, public-health, disaster-management, tourism, foreign-affairs, transport or parks authority | Facts, rules, guidance and official information within the issuing jurisdiction and agency remit. |
| C — Sub-national public authority | Official state, provincial, regional, municipal, park or protected-area authority | Local destination, site, trail, access and safety information within its operational boundary. |
| D — Issuer-specific travel advisory | Official foreign ministry / government travel advisory | Advice for the issuing government's nationals / stated audience. Must be shown with issuer and audience context. |

Commercial travel blogs, affiliate websites, tourism aggregators, social posts, forums and user-generated reviews are outside the approved Phase 3 source policy unless the Product Owner later changes the policy.

## 3. Initial global source candidates

All entries below are `CANDIDATE_NOT_YET_APPROVED_FOR_INGESTION`. `Discovery / authority verified` means the official publisher and the page's stated role were checked; it does not mean terms, API availability, extraction stability or redistribution rights have been approved.

| Source ID | Publisher / official source | Scope and useful content | Phase 3 use | Boundaries / status |
|---|---|---|---|---|
| `SRC-WMO-001` | [World Meteorological Organization — About](https://wmo.int/about-us) | Global weather, climate, hydrology remit and Member cooperation. | Authority context and source discovery. | Do not use as a substitute for a country's operational warning authority. Candidate. |
| `SRC-WMO-002` | [WMO World Weather Information Service](https://worldweather.wmo.int/en/home.html) | Official observations, forecasts and climatological information supplied by National Meteorological and Hydrological Services for selected cities. | Discover official NMHS sources; possible link-out / service metadata. | Treat forecast and observation records as live/time-bound data, not evergreen static knowledge. Coverage is not universal. Candidate. |
| `SRC-WMO-003` | [WMO NMHS members directory](https://worldweather.wmo.int/en/members.html) | Country/territory-to-national meteorological service discovery. | Seed and maintain the global national meteorological authority registry. | Directory completeness and links must be rechecked; follow each agency's own terms. Candidate. |
| `SRC-WMO-004` | [WMO Unified Data Policy](https://public.wmo.int/wmo-unified-data-policy) | Policy for international exchange of Earth-system data among WMO Members. | Data-governance context for meteorological data projects. | Not a blanket copyright or web-scraping licence for all WMO/NMHS pages. Candidate. |
| `SRC-WHO-001` | [WHO — Climate change, heat and health](https://www.who.int/news-room/fact-sheets/detail/climate-change-heat-and-health) | General health risks and public-health framing for extreme heat. | General heat-health knowledge, with clinical-safety restrictions. | Not an individual diagnosis or personalized clinical plan. Revisions and local public-health guidance must be checked. Candidate. |
| `SRC-WHO-002` | [WHO — Travel and health](https://www.who.int/health-topics/travel-and-health) | General traveller health precautions before, during and after travel. | General travel-health knowledge and pointers to authoritative resources. | Not personalized medical advice; preserve the target audience and any regional limits. Candidate. |
| `SRC-WHO-003` | [WHO — International travel and health, Module 1 (2024)](https://www.who.int/publications/i/item/9789240093584) | General health risks and considerations for international travellers. | Candidate durable reference document. | Publication dated 30 July 2024; check for superseding modules/guidance and content rights before ingesting. Candidate. |
| `SRC-WHO-004` | [WHO Europe — Heat–health action plans, second edition (2026)](https://www.who.int/europe/publications/i/item/9789289062930) | Operational framework for national/regional heat-health action plans. | Policy and programme design reference; potentially adaptable concepts. | WHO European Region publication. Never present it as universally binding or automatically applicable outside its intended region. Candidate. |
| `SRC-UNDRR-001` | [UNDRR — Disaster Risk Reduction Glossary](https://www.undrr.org/drr-glossary) | Disaster terminology and Hazard Information Profiles, including 282 hazard profiles described on the page. | Standardized hazard vocabulary and general disaster-risk concepts. | Definitions are not location-specific warnings or evacuation orders. Candidate. |
| `SRC-UNDRR-002` | [UNDRR — Sendai Framework terminology](https://www.undrr.org/drr-glossary/terminology) | Common terminology for disaster-risk reduction. | Controlled vocabulary / knowledge reference. | Distinguish conceptual definitions from operational instructions issued by local authorities. Candidate. |
| `SRC-UNDRR-003` | [UNDRR — Early warning system definition](https://www.undrr.org/terminology/early-warning-system) | Describes the components of people-centred early-warning systems. | Explainer and safety-system context. | Does not provide current hazard alerts. Candidate. |
| `SRC-UNTOURISM-001` | [UN Tourism — Resources](https://www.untourism.int/resources-un-tourism) | Tourism dashboard, tourism statistics database, publications and datasets. | Global tourism context, statistics and methodological references. | Statistics are not live destination conditions, attraction opening hours or individual travel advice. Check publication-specific licence/terms. Candidate. |
| `SRC-UNTOURISM-002` | [UN Tourism — Member States](https://www.untourism.int/member-states) | Member-State list and, where supplied, links to national tourism administrations. | Discover national official tourism sources by country. | Directory lists UN Tourism members, not necessarily every sovereign state or territory. Do not treat as globally exhaustive. Candidate. |
| `SRC-UNTOURISM-003` | [UN Tourism — Destination factsheets](https://wtr.untourism.int/destinations/) | Destination-level socio-economic and international-tourism indicators. | Destination context where factsheets are current and relevant. | Not an attraction-level guide, safety authority, route status or visitor operating-hours source. Candidate. |
| `SRC-UNESCO-001` | [UNESCO World Heritage Sites Navigator](https://whc.unesco.org/en/wh-gis/) | Verified georeferenced boundaries and contextual data for designated heritage properties and other UNESCO sites. | Heritage designation and site identity/context. | Not a source for current access, ticketing, opening hours, local hazards or trail conditions. Candidate. |
| `SRC-TRAVEL-001` | [UK FCDO — Foreign travel advice](https://www.gov.uk/foreign-travel-advice) | Country-specific travel advice issued by the UK government. | Example of official issuer-specific travel advisories. | Advice is issued by the UK for its audience; retain issuer, audience and update date. Never universalize it. Candidate. |
| `SRC-TRAVEL-002` | [UK FCDO — About its travel advice](https://www.gov.uk/guidance/about-foreign-commonwealth-development-office-travel-advice) | Explains purpose and risk framing of FCDO advice. | Understand advisory scope and limitations. | Not a universal safety guarantee. Candidate. |
| `SRC-PARKS-US-001` | [US National Park Service — Hiking safety](https://www.nps.gov/articles/hiking-safety.htm) | Hiking preparation and safety guidance from a US federal park authority. | Example of park-agency activity and packing guidance. | US National Park Service jurisdiction only; do not apply local park rules to other countries. Candidate. |
| `SRC-PARKS-CA-001` | [Parks Canada — How to prepare for a hike](https://parks.canada.ca/voyage-travel/experiences/sports/randonnee-hiking/preparer-prepare) | Hiking preparation, ability, trail-condition checks and trip planning. | Example of national park-authority hiking guidance. | Parks Canada jurisdiction only. Candidate. |
| `SRC-MET-JP-001` | [Japan Meteorological Agency — Forecast services](https://www.jma.go.jp/jma/en/Activities/forecast.html) | JMA forecast, warnings, advisories and severe-weather preparedness information. | Example national meteorological authority source and source pattern. | Japan jurisdiction only. Current warnings are live/time-bound and must not be placed in evergreen retrieval index. Candidate. |
| `SRC-MET-JP-002` | [JMA — Emergency Warning System](https://www.jma.go.jp/jma/en/Emergency_Warning/ew_index.html) | Explanation of Japan's emergency warning system and public actions. | Static explainer, if reviewed and versioned. | Japan-specific alert levels and procedures. Active warnings must come from live official systems. Candidate. |

## 4. Global country-source expansion method

The global source registry must be built country by country, not by assuming one global website covers every topic.

1. **Meteorology / hydrology:** use the WMO NMHS directory as the discovery starting point, then verify the official national agency and its jurisdiction. Add authoritative sub-national agencies where the national service delegates local warnings or hydrology.
2. **Disaster management:** discover the national civil-protection / disaster-management authority through official national-government portals and UNDRR country references. Confirm which agency legally issues alerts and evacuation instructions.
3. **Public health:** identify the national ministry of health / public-health agency. Use WHO for international baseline material; localize health and heat guidance where official local guidance differs.
4. **Tourism:** use UN Tourism's Member-State directory as a discovery aid, then verify the current official ministry / national tourism administration and relevant state/provincial authority.
5. **Parks and activities:** use the official park, protected-area, forestry or land-management authority responsible for the particular site. UNESCO designation data alone is not visitor guidance.
6. **Travel advisories / entry rules:** use the traveller's issuing-country foreign ministry for outbound advisory context and the destination government's official immigration / border / foreign-affairs authority for entry requirements. Preserve the issuer and intended audience.

Every country-source record must include ISO 3166-1 alpha-2/alpha-3 where applicable, official agency name, jurisdiction, remit, canonical URL, verified date, language coverage, access/terms status and responsible review interval.

Do not claim global coverage is complete until the country-by-country matrix records covered, partially covered, unavailable and not-yet-verified jurisdictions for each domain.

## 5. Source metadata contract

Every ingested document and chunk must retain, at minimum:

- `source_id`
- `publisher_name`
- `publisher_type` (`INTERGOVERNMENTAL`, `NATIONAL_GOVERNMENT`, `SUBNATIONAL_GOVERNMENT`, `STATUTORY_AUTHORITY`)
- `authority_tier`
- `jurisdiction_country_codes`
- `jurisdiction_region`
- `content_domain`
- `source_title`
- `canonical_url`
- `document_id` / stable source identifier where available
- `document_version` / content hash
- `language_original`
- `translation_language` and `translation_source` when translated
- `published_at`
- `updated_at`
- `retrieved_at`
- `valid_from` / `valid_until` when stated
- `review_interval_days` and `next_review_at` when assigned
- `licence_or_terms_url`
- `reuse_permission_status`
- `ingestion_status`
- `document_class` (`EVERGREEN`, `JURISDICTIONAL_REFERENCE`, `LIVE_DATA_EXCLUDED`)
- `page_number`, `section_heading`, `paragraph_or_anchor` where available

A chunk must always be traceable to its parent document and canonical source. Preserve source text and original language. Any human-approved translation must be a separate linked derivative, never overwrite the original.

## 6. Freshness and conflict policy

- Store `published_at`, `updated_at` and `retrieved_at` separately. A recent retrieval date does not make an old document current.
- Use a source/domain-specific review interval approved by the knowledge maintainer. There is no universal TTL for all official information.
- Mark missing/unknown update dates as `UNKNOWN`, not current.
- Mark content `STALE` when its assigned review interval is exceeded; stale content must be filtered or returned only with an explicit stale warning according to domain policy.
- Preserve document revisions; do not overwrite an older version without retaining its hash and supersession relation.
- For safety/legal conflicts, prefer the competent authority for the affected jurisdiction and topic. If two competent official sources conflict or scope is unclear, return a conflict state and require human review; do not silently choose.
- Live observations, forecasts, warning bulletins, closures, road conditions, opening hours and entry restrictions are excluded from the static knowledge index. They require a separate verified live provider / official endpoint contract and runtime freshness checks.

## 7. Language policy

The retrieval interface must accept `EN`, `HI` and `HINGLISH` queries. Official source material may not exist in all three languages for every jurisdiction or topic.

- Preserve original source language and scripts.
- Use multilingual semantic retrieval for cross-language matching.
- BM25 lexical retrieval must use Unicode-safe, language-aware tokenization and may use only curated synonym expansions with provenance.
- Do not machine-translate an official source and label it as an official translation unless the publisher provides that translation.
- Any system-generated translation must be marked `MACHINE_TRANSLATION_UNVERIFIED` and must not be used as the only evidence for safety-critical or legal guidance.
- Hinglish is a supported query language, not an assumed language of official source documents.

## 8. Approval workflow

Use these statuses:

- `DISCOVERED`
- `AUTHORITY_VERIFIED`
- `RIGHTS_PENDING`
- `APPROVED_FOR_INGESTION`
- `INGESTED`
- `SUSPENDED`
- `REJECTED`

Only `APPROVED_FOR_INGESTION` sources may enter the production Phase 3 corpus. Keep the evidence for authority verification and rights review. The initial candidates in this document must remain pending until each gate is completed.

## 9. Source references checked for this registry

The initial candidate URLs were checked on 29 December 2026. Principal supporting pages:

- WMO remit and Member services: https://wmo.int/about-us
- WMO official information for selected cities: https://worldweather.wmo.int/en/home.html
- WMO NMHS directory: https://worldweather.wmo.int/en/members.html
- WMO data policy: https://public.wmo.int/wmo-unified-data-policy
- WHO heat and health: https://www.who.int/news-room/fact-sheets/detail/climate-change-heat-and-health
- WHO travel health: https://www.who.int/health-topics/travel-and-health
- WHO international travel guidance: https://www.who.int/publications/i/item/9789240093584
- UNDRR DRR glossary: https://www.undrr.org/drr-glossary
- UN Tourism resources and member discovery: https://www.untourism.int/resources-un-tourism and https://www.untourism.int/member-states
- UNESCO Sites Navigator: https://whc.unesco.org/en/wh-gis/

**Registry maintainer note:** Recheck every URL, authority, licence and document version at ingestion time. Web search presence is not ingestion or redistribution permission.

## 10. Initial 10-document drop and CDC online chapters

See [`PHASE3_DOCUMENT_SOURCE_REGISTRY.md`](PHASE3_DOCUMENT_SOURCE_REGISTRY.md)
for document-level publisher, jurisdiction, date, licence, reuse permissions,
attribution and ingestion decisions for all 10 received PDFs and the reviewed
CDC Yellow Book chapter pages.
