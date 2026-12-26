---
title: "Product Requirements Document"
subtitle: "Unified Weather Intelligence, Travel Planning & Everyday Assistance Platform"
date: "26 December 2026"
lang: en-US
---

**Working concept:** Taap Chetna + Weatherise  
**Document status:** Draft v1.0 — product discovery and planning baseline  
**Product category:** Context-aware lifestyle, weather intelligence, travel planning and safety platform  
**Initial market assumption:** India-first; international expansion to be evaluated  
**Primary platforms:** Mobile-first; web companion to be evaluated  
**Product owner / stakeholder:** To be confirmed  
**Date:** 26 December 2026

> **Product vision:** Build an intelligent everyday companion that helps people understand their surroundings, plan their activities, travel more confidently and adapt when real-world conditions change.

---

# Executive Summary

## Product overview

The proposed product combines the everyday utility of weather intelligence with the planning and in-trip assistance of a travel platform. Its purpose is to stay useful when the user is at home, commuting, planning a local outing, travelling to another city or exploring an unfamiliar destination.

The platform is not intended to be a weather screen and a travel planner placed side by side. It is a connected decision-support system. Weather, official alerts, route conditions, points of interest, estimated crowd information and user plans should inform one another and produce useful actions.

The platform will have two primary operating contexts:

- **Everyday mode:** Personalised weather, daily activity suggestions, local conditions, practical clothing or carry recommendations, and relevant alerts.
- **Travel mode:** Destination discovery, itinerary creation, weather-aware scheduling, route guidance, crowd insights, smart packing, disruption notifications and itinerary adaptation.

The same user profile, preferences, saved places and context can support both modes. The application should transition naturally from everyday use to trip planning and back again.

## Problem statement

People currently use separate services to check forecasts, read alerts, find attractions, estimate travel times, assess traffic and plan activities. These services often present information without connecting it to a user's actual plans.

For example, knowing that heavy rain is forecast is useful, but the user still needs to decide whether to leave home, change an outdoor activity, carry rain protection or choose an indoor alternative. Similarly, a traveller may know that a route is delayed but may not receive a coordinated update to the rest of their itinerary.

The opportunity is to move from **information display** to **context-aware decision support**.

## Proposed solution

Create one platform with six connected capabilities:

| Capability | User value | Primary context |
|---|---|---|
| Weather intelligence | Understand current and upcoming conditions | Everyday + travel |
| Everyday activity planner | Choose suitable activities and timings | Everyday |
| Intelligent travel planner | Build personalised, weather-aware itineraries | Travel |
| Crowd intelligence | Make better decisions about when and where to visit | Travel |
| Adaptive travel guide | Respond to disruptions and adjust plans | Travel |
| Smart packing assistant | Prepare for the destination, forecast and activities | Travel + everyday outings |

## Product positioning

**Not another weather app. Not another travel app. An intelligent companion for everyday life and every journey.**

The product's differentiator is not any single forecast, map or recommendation. It is the ability to combine trusted information sources with a user's context and convert them into practical, explainable actions.

## Product principles

1. **Useful every day:** The product must provide value when the user is not travelling.
2. **Context before content:** Prioritise information that affects the user's location, schedule, saved places or active trip.
3. **Safety before convenience:** Never optimise for speed or sightseeing at the expense of verified safety information.
4. **Explain recommendations:** Show why an activity, time, route or alternative is being suggested.
5. **Be honest about uncertainty:** Distinguish official alerts, provider data, historical patterns, estimates and user reports.
6. **User remains in control:** Significant itinerary changes require user approval.
7. **One coherent platform:** Everyday planning and travel planning should share data and intelligence without creating confusing navigation.

# Product Background, Assumptions and Scope

## Background

The project proposes a combination of Taap Chetna and Weatherise. The supplied brief describes Weatherise as a weather-and-travel concept with general weather updates, location-based safety alerts, trip planning, rerouting, crowd-aware recommendations, disruption response and weather-based packing.

The current feature set, codebase, data sources, technical architecture, user base and ownership of Taap Chetna have not been provided. These must be validated before deciding which existing assets can be reused.

## Assumptions

| Topic | Provisional assumption | Validation required |
|---|---|---|
| Brand | Combined product name is undecided | Brand and naming decision |
| Taap Chetna | Existing capabilities are unknown | Product walkthrough, documentation and code review |
| Weatherise | Capabilities are based on the supplied concept | Confirm existing implementation versus proposed features |
| Geography | India-first launch | Confirm launch regions and local language needs |
| Platform | Mobile-first application | Confirm Android/iOS priority and web requirements |
| User segment | Everyday users plus domestic travellers | Validate through interviews and prototype tests |
| Integrations | External weather, alert, map and POI providers will be needed | Provider approval, pricing, coverage and terms |
| Business model | Not yet decided | Research subscription, partnership, B2B and other options |

## Product goals

- Give users a reason to use the application in normal daily life, not only during holidays.
- Help users create realistic plans using weather and location context.
- Reduce avoidable disruption to travel plans through timely, relevant information.
- Provide useful, clearly qualified crowd and destination insights.
- Help users prepare with destination- and activity-aware packing lists.
- Establish a reliable platform architecture that can expand to more regions and data providers.

## Non-goals

The initial product is not intended to:

- Replace government emergency services, official warnings or local authorities.
- Guarantee that any route, destination or activity is safe.
- Provide emergency dispatch, rescue coordination or medical advice.
- Track identifiable individuals or expose individual movement patterns.
- Guarantee live crowd counts for every destination.
- Operate as a full booking marketplace for flights, hotels and activities in the MVP.
- Automatically change a user's plans without consent.
- Claim global coverage before the relevant data and licensing have been validated.

# Product Vision and Mission

## Vision

Become a trusted everyday companion that understands weather, place, time and travel context to help people make better decisions.

## Mission

Connect environmental intelligence, official safety information, travel discovery and personal planning so users can prepare ahead, act confidently and adapt when circumstances change.

## Product promise

The platform helps users answer:

1. What is happening around me?
2. How could current and upcoming conditions affect my plans?
3. Where should I go, and when is a suitable time?
4. What should I wear, carry or prepare?
5. What alternatives are available if my original plan changes?

# Target Audience and User Personas

## Primary segments

- Everyday users who want local weather context and activity suggestions.
- Frequent domestic travellers who plan trips independently.
- Families and groups who need practical itineraries and preparation checklists.
- Solo travellers exploring unfamiliar places.

## Secondary segments

- Outdoor and adventure enthusiasts.
- Tourists visiting weather-sensitive or remote regions.
- Students and young adults planning budget trips.
- Local tourism operators or destination partners, subject to a separate business and privacy assessment.

## Personas

### Persona A — Everyday Planner

**Context:** Lives in a city and has a regular schedule. Does not travel frequently.  
**Goals:** Know whether rain, heat, storms or other conditions affect commuting and outdoor plans.  
**Pain points:** Weather apps provide data but do not tell the user what to do with it.  
**Product value:** A concise daily outlook, relevant alerts, activity suggestions and practical carry or clothing advice.

### Persona B — Independent Traveller

**Context:** Plans trips using multiple apps and websites.  
**Goals:** Create a realistic itinerary, reduce wasted travel time and make informed decisions.  
**Pain points:** Static itineraries do not account for weather, opening hours, crowds or disruptions.  
**Product value:** Weather-aware planning, destination context, travel time estimates and itinerary updates.

### Persona C — Family Trip Organiser

**Context:** Plans trips for people with different ages, interests and needs.  
**Goals:** Coordinate activities, packing and timings while avoiding unnecessary risk.  
**Pain points:** Too many disconnected details and changes are hard to communicate.  
**Product value:** Shared itinerary, group preferences, packing checklist and understandable disruption updates.

### Persona D — Outdoor Explorer

**Context:** Visits hills, trails, beaches or other weather-sensitive destinations.  
**Goals:** Understand conditions and identify feasible alternatives.  
**Pain points:** Conditions can change quickly and data may be incomplete.  
**Product value:** Relevant official alerts, risk context, source timestamps and clear statements when route safety cannot be verified.

## User research questions

- Which daily weather decisions do users currently make, and which apps do they use?
- What would make users open the product on a day without a trip?
- Which trip-planning tasks are most frustrating today?
- How much trust do users place in crowd estimates and user-submitted observations?
- What types of alerts are useful versus intrusive?
- Which languages, accessibility needs and low-connectivity scenarios matter most?

# Product Architecture and Module Breakdown

## Shared intelligence layer

All major modules should use a common context and data layer. The shared layer should manage:

- User preferences and consent.
- Current and saved locations.
- Weather observations and forecasts.
- Official alert and advisory records.
- Trip dates, destinations and itinerary stops.
- Place and route metadata.
- Crowd information with provenance and confidence.
- Recommendation reasons and user feedback.
- Data freshness, provider health and fallback status.

The shared layer prevents the application from becoming a set of disconnected mini-applications.

## Module map

| Module | Main responsibility | Key outputs |
|---|---|---|
| Weather Intelligence | Collect and normalise weather data | Current conditions, forecasts, advisories |
| Everyday Activity Planner | Apply weather and user context to daily plans | Activity and departure suggestions |
| Travel Planner | Create and edit trips and itineraries | Day plans, places and schedules |
| Crowd Intelligence | Display sourced crowd signals and estimates | Busyness labels, visit-time suggestions |
| Adaptive Guide | Assess disruptions against planned routes and stops | Impact alerts, alternatives, proposed itinerary changes |
| Smart Packing | Convert trip, forecast and activity context into a checklist | Personalised packing checklist |
| Alert Centre | Prioritise and deliver relevant alerts | In-app, push and notification history |
| Profile and Preferences | Store consent, interests and preferences | Personalisation context |

# Detailed Feature Specifications

## Weather Intelligence

**Objective:** Provide useful, location-aware weather information and clearly distinguish ordinary forecasts from advisories and emergencies.

### Functional scope

- Show current weather for the user's selected or permitted location.
- Provide hourly and daily forecasts where the provider supports them.
- Display temperature, feels-like temperature where available, precipitation probability/amount, humidity, wind, visibility and other provider-supported indicators.
- Allow users to search, save and switch locations.
- Show the source and last-updated time for weather data.
- Ingest official warnings and advisories where access is approved.
- Map a relevant alert to a user location, saved place or active itinerary using its published geographic scope.
- Provide a plain-language explanation without changing the official meaning or severity.
- Offer weather-based suggestions for activities, clothing and trip schedules.

### UX requirements

The home weather view should prioritise the next actionable decision, not an oversized wall of metrics. The detailed weather view can contain charts and extended information.

### Rules

- Never label a forecast as a live observation.
- Never silently substitute a forecast from a different provider without indicating the source change.
- Display stale-data status when data exceeds a configured freshness threshold.
- Preserve official alert wording and source attribution alongside any simplified explanation.

## Everyday Activity Planner

**Objective:** Make the application useful on ordinary days.

### Functional scope

- Generate a daily summary using location, forecast and user preferences.
- Suggest suitable outdoor or indoor activities based on weather conditions.
- Suggest practical departure windows when forecast data supports it.
- Provide weather-aware reminders for rain, heat, cold, wind or other relevant conditions.
- Let users save routine places such as home, work, campus or gym.
- Let users dismiss, save or provide feedback on suggestions.

### Recommendation examples

- “Rain is more likely during your usual evening walk. Consider going earlier.”
- “Carry an umbrella today; showers are forecast near your selected area.”
- “Outdoor plans may be uncomfortable during the hottest part of the day.”

Recommendations must be framed as guidance, not certainty. The exact wording and thresholds should be configurable by region and validated with domain expertise.

## Intelligent Travel Planning

**Objective:** Help users create practical itineraries using destination, date, budget, preferences, weather and travel-time context.

### Trip creation inputs

- Origin and destination(s).
- Start and end dates.
- Number of travellers.
- Budget range and currency.
- Interests and preferred pace.
- Mobility or accessibility needs, where voluntarily supplied.
- Transport preferences.
- Fixed bookings or must-visit places.
- Preferred activity times and other constraints.

### Functional scope

- Create, edit, duplicate and delete trips.
- Search for destinations and points of interest.
- Build day-wise itineraries.
- Estimate travel time between stops.
- Suggest order and time windows for activities.
- Consider weather forecasts and opening hours when available.
- Show why a place or time is recommended.
- Allow manual rearrangement and pinning of itinerary items.
- Save the itinerary for low-connectivity access.
- Support multi-destination trips in a later phase if the MVP schedule requires a narrower scope.

### Itinerary generation rules

The planner should treat user-fixed events as constraints. It should optimise flexible activities around them. It must not infer that a venue is open, accessible or bookable without reliable data.

## Crowd Intelligence

**Objective:** Help users choose suitable visit times and alternatives using clearly sourced busyness information.

### Data classes

1. **Provider-reported live busyness:** A provider explicitly identifies current busyness as live.
2. **Historical popularity:** A typical pattern for a day or time, not a live count.
3. **Model estimate:** A forecast generated from historical and contextual data.
4. **Community observation:** An anonymised user-submitted report with time and confidence metadata.

The interface must label these data classes distinctly. It must never present a historical pattern or model estimate as a confirmed real-time crowd count.

### Functional scope

- Display crowd/busyness information only when provider terms and availability permit.
- Show data type, timestamp and confidence where available.
- Suggest alternative time windows when historical or predictive data is useful.
- Recommend alternatives if a location appears busy, while considering distance, weather and user interests.
- Allow users to report broad busyness levels in later phases, with anti-abuse and privacy controls.

### Limitations

There is no assumption that a complete, free, real-time crowd feed exists for every tourist location. Provider coverage, terms of use and redistribution rights must be validated before launch.

## Adaptive Travel Guide and Rerouting

**Objective:** Detect relevant disruptions, assess their impact on the user's plan and propose safer, practical alternatives.

### Disruption categories

- Severe weather alerts.
- Heavy rainfall, snowfall, heat or strong winds.
- Landslide or flood warnings.
- Official road closure or highway advisories.
- Transport disruption.
- Attraction closure or access restriction.
- Severe crowding or queue conditions when reliable information exists.

### Functional workflow

1. Ingest an alert or disruption record from an approved source.
2. Validate source, issue time, expiry, severity and geographic scope.
3. Geospatially compare the alert area with active route segments, trip stops and user-selected locations.
4. Calculate the likely impact: direct match, nearby relevance, or no known match.
5. Notify the user at the appropriate severity level.
6. Re-evaluate affected itinerary items.
7. Request fresh route options from a routing provider.
8. Exclude or flag any route segment intersecting a verified closure or active prohibited area.
9. Present alternatives with reason, source, timestamp, uncertainty and travel-time impact.
10. Ask the user to approve material changes before changing the itinerary.

### Critical safety rule

A normal routing API may return a route despite a newly announced hazard or closure. A traffic-aware route is not proof that a road is safe or open. The platform must combine routing output with trusted hazard and closure information. When that information is missing or conflicting, it must say that route safety cannot be verified and direct the user to official local guidance.

### User controls

- “Keep my original plan.”
- “Review alternatives.”
- “Apply suggested changes.”
- “Open official alert.”

### Fallback behaviour

If no verified alternative is available, the platform must not invent one. It should show the source alert, advise the user to follow official instructions and provide known official contact or information links only when verified.

## Smart Packing Assistant

**Objective:** Create a destination-, date-, duration- and activity-aware checklist.

### Inputs

- Destination and trip dates.
- Duration and number of travellers.
- Forecast and expected temperature range.
- Rain, snow and wind conditions.
- Planned activities.
- User-specified preferences and requirements.

### Outputs

- Clothing suggestions by weather range.
- Weather protection items.
- Activity-specific equipment.
- Travel essentials and documents checklist.
- Personal care and optional items.
- Reminders before departure.

### Functional scope

- Create a checklist per trip.
- Group items by category.
- Let users add, edit, remove and mark items packed.
- Explain why weather-sensitive items were suggested.
- Refresh recommendations when the forecast materially changes.
- Avoid adding medical or safety equipment recommendations beyond generally appropriate, clearly qualified checklists without expert input.

## Alert Centre

**Objective:** Provide a single place to review ordinary updates, advisories and urgent alerts.

### Alert categories

- Informational weather update.
- Weather advisory.
- Severe weather warning.
- Official disaster alert.
- Route or transport disruption.
- Itinerary impact notice.

Every alert record should retain source, original severity, issue time, effective period, geographic scope, last checked time and expiry/cancellation status when available.

# Functional Requirements

Priorities: **P0** = essential for MVP; **P1** = first major release; **P2** = later enhancement; **P3** = optional future capability.

| ID | Requirement | Priority | Acceptance criteria |
|---|---|---:|---|
| FR-001 | User can select a current or searched location | P0 | User can set, change and remove a location; permission denial does not block manual search |
| FR-002 | Home screen displays current weather and a near-term outlook | P0 | Source and updated time are visible; missing data shows a clear state |
| FR-003 | User can view hourly/daily forecast data where available | P0 | Forecast labels and time zone are correct for the selected location |
| FR-004 | System ingests approved official weather/disaster alerts | P0 | Alerts retain source, issue time, validity and geographic scope |
| FR-005 | System matches alerts to location and active trips | P0 | Test alerts inside/outside a polygon or defined region produce expected relevance results |
| FR-006 | User receives relevant alert notifications | P0 | Severity, location relevance and quiet-hour policy are applied; critical alerts use approved priority rules |
| FR-007 | Home screen provides daily activity suggestions | P0 | At least one rule-based suggestion is generated when supported data and preferences exist; otherwise a neutral state appears |
| FR-008 | User can create a basic trip with dates and destination | P0 | Trip is saved and visible after app restart |
| FR-009 | User can add, remove and reorder itinerary stops | P0 | Changes persist and schedule conflicts are surfaced |
| FR-010 | Planner uses forecast context for activity timing | P0 | Suggestions identify the forecast source/time and do not override fixed user events |
| FR-011 | Planner estimates travel time between places | P0 | Route provider and timestamp are available; failure is handled without inventing ETA |
| FR-012 | User can generate a packing checklist | P0 | Checklist uses destination, dates and selected activities; user can edit and mark items |
| FR-013 | Disruption alert can be associated with affected trip stops or route | P0 | Match result shows the affected segment/stop and source information |
| FR-014 | System proposes itinerary changes after a disruption | P1 | Proposed change includes reason, source, confidence/unknown status and user approval step |
| FR-015 | System identifies verified route closure constraints | P1 | A known closure is not treated as an ordinary route preference; conflicting data causes a caution state |
| FR-016 | User can view sourced crowd/busyness information | P1 | Data is labelled live, historical, estimated or unavailable |
| FR-017 | Planner suggests visit windows using crowd information | P1 | Suggestions distinguish historical patterns from live conditions |
| FR-018 | User can share a trip with selected collaborators | P2 | Access can be revoked and permissions are visible |
| FR-019 | User can submit anonymised broad crowd observations | P2 | No individual identity or precise movement trail is published; abuse controls are applied |
| FR-020 | App supports offline access to saved itinerary and checklist | P1 | Previously cached itinerary/checklist is readable offline with last-sync time |
| FR-021 | User can provide feedback on recommendations | P1 | Feedback is saved and can be used for aggregate product analysis |
| FR-022 | Admin can monitor provider health and failed ingestion jobs | P0 | Dashboard/logging exposes freshness, errors and retry status |

## User stories

- As an everyday user, I want to know whether the weather will affect my usual plans so that I can prepare before leaving.
- As a traveller, I want an itinerary that considers weather and travel time so that I do not plan unrealistic days.
- As a traveller, I want to know whether a disruption affects my route so that I can respond before reaching the affected area.
- As a user, I want a packing checklist based on my destination and activities so that I do not forget weather-dependent items.
- As a user, I want to know whether crowd information is live or estimated so that I can judge how much to trust it.

# Non-Functional Requirements

| Area | Requirement / initial target | Notes |
|---|---|---|
| Performance | Main cached dashboard p95 under 2.5 seconds on the agreed test network | Validate with real device and network testing |
| API response | Common cached read APIs p95 under 1 second; uncached provider calls may take longer | Display loading and stale states |
| Availability | Initial target of 99.5% monthly availability for core application APIs | External provider outages are measured separately |
| Alert ingestion | Target to process an alert within 2 minutes after it becomes available to the integration, where polling/push constraints permit | Does not guarantee source publication latency or push delivery |
| Data freshness | Show provider timestamp and configurable staleness thresholds | Different data classes require different thresholds |
| Reliability | Ingestion must be idempotent and retryable | Prevent duplicate alerts and notifications |
| Scalability | Support horizontal scaling of stateless API and ingestion workers | Load-test against launch estimates |
| Security | Encrypt data in transit and at rest; use secure secrets management | Security review before launch |
| Privacy | Collect only necessary location data and obtain clear consent | Background location should be off by default |
| Battery | Avoid unnecessary continuous GPS polling | Prefer foreground location and low-power geofencing where justified |
| Offline | Cache saved trips, itinerary and packing lists | Mark stale data clearly; never imply cached alert data is current |
| Accessibility | Support screen readers, scalable text, contrast and touch target guidelines | Test with accessibility tooling and users |
| Observability | Log provider latency, failures, data age and alert delivery outcomes | Avoid logging sensitive location details unnecessarily |
| Portability | Provider adapters should allow replacement of weather, map and alert vendors | Reduce vendor lock-in |

# End-to-End User Journeys

## Journey A — Everyday User

1. User opens the application.
2. App displays selected location and current weather with a timestamp.
3. App checks whether there are relevant advisories or emergency alerts.
4. App presents a brief daily summary.
5. Activity planner offers weather-aware options based on preferences.
6. User saves a suggestion or opens a local place.
7. If the forecast materially changes, app sends a relevant update subject to notification settings.

**Success outcome:** User makes a more informed decision about routine activities without needing to build a trip.

## Journey B — Trip Planning

1. User creates a trip and enters destination, dates and preferences.
2. App retrieves destination information, forecast availability and candidate places.
3. Planner proposes an itinerary and estimated travel times.
4. User edits, pins or removes stops.
5. App creates a packing checklist using dates, forecast and activity types.
6. User saves the itinerary for later access.

**Success outcome:** User has a practical first draft and can understand the assumptions behind it.

## Journey C — During the Trip

1. User opens the active trip.
2. App shows today's stops, local weather and relevant alerts.
3. User reviews suggested next activity.
4. Where crowd data exists, app labels whether it is live, historical or estimated.
5. User chooses the next stop and opens route details.

**Success outcome:** User can adapt the day with transparent context rather than relying on an opaque recommendation.

## Journey D — Landslide or Flood Disruption

1. The platform receives an official or otherwise approved alert.
2. The alert is validated and mapped against the user's active itinerary.
3. The user receives an alert showing source, time, affected area and known impact.
4. The platform checks closure/route information and requests fresh routing options.
5. If a verified safe/accessible alternative cannot be established, the app says so and points to official guidance.
6. If credible alternatives exist, the app proposes them with trade-offs.
7. User approves or rejects the itinerary update.

**Success outcome:** User is informed early and is not misled by an unverified detour.

## Journey E — Smart Packing

1. User creates or opens a trip.
2. App checks the forecast window, temperature variation and planned activities.
3. Packing assistant generates grouped recommendations.
4. User personalises the list and tracks packed items.
5. If forecast conditions change before departure, app explains which items were added, removed or changed.

**Success outcome:** User receives a useful, editable checklist rather than a generic packing list.

## Journey F — Weather Changes During a Day

1. Forecast or official advisory changes.
2. System checks whether the user's active plan is affected.
3. App explains the potential impact.
4. It suggests alternative times or activities based on available data.
5. User chooses whether to update the plan.

**Success outcome:** The app helps users adapt without taking control away from them.

# AI and Intelligence Framework

## Guiding principle

Use deterministic logic for safety-critical decisions and structured optimisation. Use AI for language, summarisation and preference interpretation where appropriate. AI must not invent forecasts, closures, opening hours, live crowd counts or route safety.

## Capability allocation

| Capability | Recommended approach | Reason |
|---|---|---|
| Weather summary | Rules/templates grounded in provider data; optional language model for wording | Must preserve source meaning and numeric facts |
| Official alert processing | Structured parsing, validation and rule engine | Auditable and safety-critical |
| Weather-aware activity suggestions | Configurable rules initially | Easier to test and explain |
| Itinerary generation | Constraint-based planner with optional LLM intent parsing | Optimisation should respect time, location and user constraints |
| Crowd forecasts | Statistical/ML model only after sufficient licensed data exists | Requires historical data and validation |
| Disruption-to-trip matching | Geospatial rules and event processing | Deterministic and testable |
| Alternative routing | Routing API plus hazard/closure constraints | A route engine alone does not establish safety |
| Packing assistant | Rules and item taxonomy; optional language layer | Mostly deterministic and explainable |
| Natural-language planning | LLM converts user request to structured trip inputs, followed by validation | Better input experience while retaining control |

## Recommendation record

Every significant recommendation should store:

- Recommendation ID and type.
- User/trip context used.
- Source records and timestamps.
- Rules or model version.
- Confidence or data-quality status.
- Explanation shown to the user.
- User action (accepted, dismissed, edited).

## AI safeguards

- Ground all numeric and geographic outputs in retrieved provider data.
- Use schema validation for generated itineraries.
- Reject nonexistent places and unsupported opening-hour claims.
- Require human approval for material plan changes.
- Do not let a language model classify an area as officially safe.
- Maintain audit logs for alert processing and routing decisions.

# Data Sources and Third-Party Integrations

## Integration strategy

Build provider adapters instead of coupling product logic directly to one vendor. Each adapter should normalise data into an internal schema and expose source, timestamp, coverage and confidence metadata.

## Candidate providers and data sources

| Data need | Candidate source | Potential use | Validation / limitation |
|---|---|---|---|
| India weather and official warnings | India Meteorological Department (IMD) API platform | Observations, forecasts, district/subdivision warnings, nowcast, rainfall, radar/lightning and highway warning products | Registration, IP/access setup, attribution, commercial-use terms and service expectations must be confirmed |
| Disaster alerts | NDMA Sachet RSS/CAP feeds | Official disaster alert ingestion and geographic alert matching | Validate feed format, update latency, severity interpretation, geographic precision and terms |
| Weather fallback / global coverage | OpenWeather One Call | Current conditions, forecasts and weather alerts where contractually suitable | Paid usage beyond free allowance; coverage and agency alert availability vary; compare quality against IMD |
| Maps, routing and traffic | Google Maps Routes API | Routes, traffic-aware ETA and travel-time estimation | Billing, regional coverage, terms and traffic quality must be validated; traffic-aware routing is not closure verification |
| India maps and POIs | Mappls APIs | Nearby places, search, place details and routing | Product access, regional coverage, premium fields, pricing and licensing need confirmation |
| Crowd/busyness signals | Provider-supported place busyness displays, licensed partner data, later anonymised community signals | Visit-time suggestions | Coverage varies; distinguish live from typical popularity; do not assume universal raw crowd API access |
| Road/route closure information | Official highway/state/local authority sources and approved partners | Verify road closures and restrictions | No single comprehensive live closure source is assumed; develop region-by-region source registry and escalation process |

## India-specific integration notes

The current IMD API catalogue lists city forecasts, forecasts by latitude/longitude, current weather, district and station nowcasts, district/subdivision warnings, rainfall, cyclone products, radar/lightning and NHAI highway warning products. These are promising candidates for an India-first weather and warning layer. The existence of an endpoint does not by itself confirm commercial rights, an SLA or suitability for every product use case. An IMD RTI response dated 11 September 2025 stated that no-charge API access was for non-commercial use only; because this predates the current API management portal, obtain written confirmation of current commercial terms before procurement or launch.

The NDMA Sachet portal publishes RSS feed integration material and a CAP XML interpretation guide. This is a strong candidate for structured disaster-alert ingestion, subject to testing, access terms and operational monitoring.

Google Routes supports traffic-aware route computation. Mappls documents route calculation and nearby-places search capabilities that may be particularly relevant to an India-first product. These services provide route and place data; a separate hazard/closure layer is still required.

Google Places documentation describes popular-times/busyness displays, including live busyness where available and typical historical busyness. The documentation also notes that not all places have this data. The implementation must verify the specific API/UI product, field availability and display/redistribution terms before committing to this feature.

## Provider due diligence checklist

Before procurement or integration, verify:

- Geographic coverage in launch regions.
- Data source and update frequency.
- Historical accuracy and known limitations.
- API uptime and rate limits.
- Commercial usage and display/attribution rights.
- Storage, caching and derived-data restrictions.
- Data retention and privacy terms.
- Pricing at forecast launch volume.
- Support and incident escalation process.
- Ability to identify issue time, expiry and data freshness.

## Internal data model (minimum)

**WeatherRecord:** provider, location, observed/forecast type, valid time, issue time, metrics, units, fetched time, quality status.  
**AlertRecord:** source, external ID, category, severity, headline, instructions, polygon/area, issued time, effective time, expiry, status, received time.  
**PlaceRecord:** provider ID, name, coordinates, category, address, opening hours if licensed, accessibility metadata, source and update time.  
**RouteRecord:** origin, destination, geometry, ETA, distance, mode, traffic timestamp, provider, restrictions and validation status.  
**CrowdSignal:** place, data class, value/label, observation time, source, confidence, validity and permitted-use metadata.  
**Trip/ItineraryItem:** owner, dates, preferences, fixed/flexible state, place, schedule, route reference and change history.

# UX/UI and Information Architecture

## Proposed primary navigation

1. **Home** — daily weather, summary, alerts and activity suggestions.
2. **Explore** — nearby places, discovery and local recommendations.
3. **Trips** — upcoming trips, trip planner and active itinerary.
4. **Alerts** — weather, disaster and travel disruption centre.
5. **Profile** — locations, preferences, privacy, notifications and settings.

The packing assistant lives within a trip, with a shortcut from the trip overview. Weather details can be opened from Home, Explore and Trips without duplicating separate weather products.

## Core screens

### Home dashboard

- Selected location and current conditions.
- Brief daily summary.
- Next relevant forecast change.
- Alert banner when applicable.
- One or two activity recommendations.
- Saved routine locations.
- Upcoming trip card, if relevant.

### Weather details

- Current conditions.
- Hourly and daily forecast.
- Precipitation, wind and other supported indicators.
- Alert overlay and source information.
- Forecast timestamp and freshness indicator.

### Explore

- Map and list view.
- Nearby categories and filters.
- Place details.
- Weather and availability context.
- Crowd/busyness label only where sourced and permitted.

### Trip overview

- Destination and dates.
- Weather outlook.
- Day-by-day itinerary.
- Active alerts.
- Packing checklist.
- Share/manage controls in a later release.

### Itinerary editor

- Timeline and map view.
- Fixed and flexible items.
- Travel-time estimates.
- Weather context for each stop.
- Conflict warnings.
- Clear approve/revert controls.

### Alert centre

- Severity and category filters.
- Affected location/trip.
- Source and original issue time.
- Effective/expiry period.
- Official instructions and source link.

### Packing assistant

- Category groups.
- Reason for weather/activity-specific items.
- Packed/unpacked states.
- Last forecast refresh time.

## Onboarding flow

1. Explain the product's everyday and travel value.
2. Ask user to select a preferred location or grant foreground location access.
3. Allow selection of daily interests and routine locations; make this optional.
4. Explain notification categories before asking for permission.
5. Show a useful first weather summary without forcing account creation where product architecture permits.
6. Offer trip creation as an optional next step.

## Permission principles

- Ask for location access when the feature needs it, not at an unexplained app launch.
- Provide manual location selection.
- Background location is off by default and requires a distinct explanation and consent.
- Notification categories should be configurable.
- Users can remove saved locations and trip data.

## UI states

Every data-driven screen must support loading, empty, error, offline, stale-data and permission-denied states. Emergency/alert screens must never show a blank state when data retrieval fails; they should explain that the alert feed could not be refreshed and provide the last successful refresh time.

# Notification and Alert Framework

## Severity classes

| Class | Example | Delivery behaviour |
|---|---|---|
| Informational | Daily forecast summary | In-app; optional scheduled push |
| Advisory | Rain expected during a saved activity | Contextual in-app/push according to preferences |
| Severe warning | Official severe weather warning affecting location | Prominent in-app and push according to approved severity policy |
| Emergency | Official disaster alert with urgent instructions | Highest approved priority, preserve source instructions and official links |
| Trip impact | Route or itinerary appears affected | Alert the affected trip owner; include evidence and uncertainty |

Exact severity mapping must follow the source's definitions. The product must not invent a more severe official category.

## Notification rules

- Deduplicate repeated provider updates using external IDs and revision/status data.
- Respect expiry and cancellation updates.
- Group non-urgent changes to avoid alert fatigue.
- Do not suppress emergency alerts solely because the user has muted marketing or ordinary updates; comply with platform and legal constraints and provide explicit controls where allowed.
- Show the affected location and why the user received the alert.
- Store delivery attempts and acknowledgements where technically available.

## Notification content

Each notification should answer: what happened, where, when, why it matters to the user, what source reported it and what action is appropriate. Do not write alarmist copy or invent instructions.

# MVP Scope and Product Roadmap

## MVP objective

Demonstrate a connected experience in which one user can get daily value from weather intelligence and also create a basic weather-aware trip. The MVP must not ship as a weather-only application.

## MVP features — P0

- Location selection and saved locations.
- Current weather and forecast views.
- Official weather/disaster alert ingestion from approved sources for the initial geography.
- Alert relevance matching to user location and active trip.
- Everyday weather-aware activity suggestions using configurable rules.
- Basic trip creation and day-wise itinerary editing.
- Weather-aware itinerary context.
- Route/time estimation using one selected provider.
- Smart packing checklist based on destination, dates and activities.
- Provider-health monitoring, freshness labels and graceful error states.
- Privacy, consent and location controls.

## Phase 2 — Enhanced experience

- Disruption-to-itinerary impact analysis.
- Proposed itinerary alternatives and user-approved schedule updates.
- Verified closure and hazard-source integrations in selected regions.
- Crowd/busyness data where licensing and availability are proven.
- More advanced route alternatives and travel modes.
- Offline itinerary and packing checklist.
- Group trip sharing and feedback-driven personalisation.

## Phase 3 — Intelligent ecosystem

- Crowd prediction based on validated historical and licensed datasets.
- More personalised daily routines and recommendations.
- Multi-destination trip optimisation.
- Additional transport and booking integrations where business value is proven.
- Expansion to more countries and languages.
- Partner dashboards or destination insights, subject to privacy and commercial review.

## Roadmap gates

| Gate | Exit criteria |
|---|---|
| Discovery complete | Taap Chetna audit, user research, provider due diligence and MVP scope approved |
| MVP alpha | Core flows work with test data; data source and failure states are visible |
| MVP beta | Security, reliability, alert and usability testing passed for pilot region |
| Public MVP | Support, monitoring, consent, source attribution and incident process ready |
| Phase 2 approval | Evidence of usage, disruption workflow quality and viable crowd/closure data access |

# Success Metrics and KPIs

Targets should be set after baseline measurement and pilot research. The following definitions establish what to measure.

| KPI | Definition | Product objective |
|---|---|---|
| DAU | Distinct active users per day | Everyday utility |
| MAU | Distinct active users per month | Overall reach |
| DAU/MAU | DAU divided by MAU | Habit formation |
| D7/D30 retention | Percentage of new users active on day 7/day 30 under agreed cohort definition | Continued value |
| Weather engagement | Users viewing actionable weather detail / active users | Weather usefulness |
| Daily suggestion action rate | Saves, opens or dismissals with feedback / suggestions shown | Recommendation relevance |
| Trip creation rate | Users creating a trip / users opening trip flow | Travel planning adoption |
| Itinerary completion | Completed itinerary items / planned items, with user-edit exclusions defined | Itinerary usefulness |
| Packing checklist usage | Trips with at least one checklist interaction / trips created | Preparation value |
| Alert relevance rate | Alerts users mark relevant / alerts with feedback | Relevance quality |
| Alert ingestion latency | Time between source availability and platform ingestion | Operational timeliness |
| Alert duplicate rate | Duplicate notifications / total notifications | Notification quality |
| Disruption workflow success | Disruption cases resolved with a user-accepted, source-supported action / eligible cases | Adaptive guide value |
| Recommendation acceptance | Accepted recommendations / recommendations shown | Recommendation usefulness |
| User satisfaction | In-product rating or periodic survey | Overall experience |

Safety-related metrics must include false-positive and false-negative review. A high engagement rate is not evidence that an alert is accurate.

# Edge Cases and Failure Scenarios

| Scenario | Expected system behaviour |
|---|---|
| No internet | Show cached forecast/itinerary with last-updated time; do not present cached alerts as current |
| Location permission denied | Use manual search or saved location |
| GPS inaccurate | Show location confidence where available and allow correction |
| Weather provider unavailable | Use approved fallback if available; otherwise show unavailable/stale state |
| Conflicting weather sources | Preserve source provenance and apply defined source hierarchy; do not silently average conflicting official warnings |
| Alert feed delayed | Show feed freshness and monitoring status; avoid saying no alerts exist if the feed is stale |
| Alert has no precise polygon | Use the source-defined administrative area; do not imply street-level precision |
| Road closure data missing | Explain that route safety/accessibility cannot be verified |
| Routing provider returns route through known closure | Reject or flag route; do not show it as safe |
| Crowd data unavailable | Show “no reliable crowd information available” rather than a fabricated estimate |
| Venue hours unavailable | Label hours as unknown and let user verify with the venue |
| Trip crosses time zones | Use destination local time for itinerary display and preserve time-zone identifiers |
| Multiple overlapping alerts | Deduplicate and group while preserving each source and instruction |
| Push notification fails | Keep alert in app; record delivery outcome where available |
| Forecast changes before departure | Refresh packing/weather recommendations and explain the change |
| User edits a system suggestion | Preserve user decision; show conflicts rather than silently reverting it |

# Security, Privacy and Responsible Design

## Data minimisation

Collect only information needed to provide the requested functionality. Precise location history should not be retained by default. Use foreground location wherever possible. If background location is later introduced, provide a separate justification, consent flow and clear disable control.

## Data protection controls

- Encrypt network traffic and sensitive stored data.
- Apply role-based access control to internal systems.
- Protect API keys and provider credentials in a secrets manager.
- Define retention periods and deletion workflows.
- Avoid including precise coordinates or trip details in general application logs.
- Obtain user consent for sharing trips or community observations.
- Review third-party SDKs and data sharing.
- Conduct a security and privacy assessment before public launch.

## Responsible crowd features

Do not reveal individual user movement or precise contributor location. Aggregated signals must use minimum group thresholds and anti-reidentification measures. Crowd contribution must be optional and clearly explained.

## Safety communication

The product is an information and planning aid, not an emergency authority. It must direct users to official instructions, preserve source details and clearly communicate uncertainty. No generated text may override or contradict official emergency instructions.

# Technical Architecture

## Recommended architecture approach

For the first release, use a **modular monolith with separately deployable ingestion workers** rather than starting with a large microservice estate. Keep domain boundaries clear so high-volume or independently scaled components can be separated later.

## Logical components

- **Mobile application:** Home, weather, explore, trip planner, alert centre and packing checklist.
- **API gateway/backend:** Authentication, user preferences, trips, itinerary, saved locations and application APIs.
- **Provider adapter layer:** IMD, NDMA, weather fallback, maps, routing and place data.
- **Ingestion workers:** Poll/receive provider updates, validate, normalise, deduplicate and persist records.
- **Geospatial engine:** Spatial matching of alerts to locations, trip stops and route geometries.
- **Recommendation engine:** Rules and optimisation for daily activities, itinerary and packing.
- **Notification service:** Push and in-app notification orchestration, deduplication and priority.
- **Data store:** Relational and geospatial records, cache and optional object storage.
- **Observability:** Logs, metrics, alerting, provider health and audit trails.

## System architecture diagram

![Logical system architecture diagram](system_architecture.png){width=100%}

**Editable Mermaid source**

```mermaid
flowchart TD
    A[Mobile App] --> B[API Gateway / Backend]
    B --> C[User & Preference Module]
    B --> D[Trip & Itinerary Module]
    B --> E[Weather & Alert Read API]
    B --> F[Explore & Places API]
    B --> G[Recommendation Engine]
    H[IMD APIs] --> I[Provider Ingestion Workers]
    J[NDMA Sachet Feeds] --> I
    K[Weather Provider] --> I
    L[Maps / Routing / Places Providers] <--> M[Provider Adapter Layer]
    M --> B
    I --> N[Normalisation & Validation]
    N --> O[PostgreSQL + PostGIS]
    N --> P[Redis Cache / Queue]
    O --> Q[Geospatial Alert Matching]
    Q --> R[Notification Service]
    G <--> O
    R --> S[Push / In-App Notifications]
    S --> A
    B --> T[Monitoring & Audit]
    I --> T
    R --> T
```

## Technology options and provisional recommendation

| Layer | Option A | Option B | Provisional direction |
|---|---|---|---|
| Mobile | React Native + TypeScript | Flutter | Choose based on team capability; React Native is a practical default if the team already uses TypeScript/React |
| Web | Next.js | Flutter Web | Build only if a distinct web use case is confirmed |
| Backend | NestJS/Node.js | Python FastAPI | Either is suitable; use the team's strongest language and keep provider adapters modular |
| Database | PostgreSQL + PostGIS | Managed relational DB with geospatial extension | PostgreSQL + PostGIS for trip, place and alert geometry |
| Cache/queue | Redis | Managed queue + cache service | Redis for MVP if operational capacity is available; use durable queue semantics for ingestion |
| Notifications | Firebase Cloud Messaging + APNs | Managed notification platform | FCM/APNs integration with server-side preference and audit handling |
| Analytics | Product analytics platform | Event pipeline + warehouse | Start with privacy-conscious event analytics and defined KPIs |
| AI layer | Hosted LLM API | Self-hosted model | Use hosted service for early structured language tasks; keep safety decisions deterministic |

These are options, not approved stack decisions. A technical discovery session should select a stack based on existing Taap Chetna assets, team skills, cost, expected traffic and operational constraints.

## Core backend domains

- Identity and consent.
- Location and saved places.
- Weather data and forecast cache.
- Alert ingestion and alert lifecycle.
- Trip and itinerary management.
- Place discovery.
- Route estimation and constraints.
- Recommendations and explanations.
- Packing lists.
- Notification preferences and delivery.
- Provider configuration and health.

## Data flow — alert to itinerary change

1. Provider adapter receives a record.
2. Ingestion worker validates schema, source identity and timestamps.
3. Normalisation layer converts provider-specific categories and coordinates to internal models.
4. Record is deduplicated and stored.
5. Geospatial engine identifies relevant users and trips.
6. Alert policy engine determines severity and notification treatment.
7. Notification service delivers an update and records delivery outcome.
8. Adaptive planner evaluates affected itinerary segments.
9. Routing and closure adapters retrieve available alternatives.
10. The app presents a proposed plan and asks for approval.

# Dependencies and Constraints

## Dependencies

- Access to Taap Chetna product documentation, repository and current stakeholders.
- Approved weather and official alert data integrations.
- Map, routing and POI provider accounts.
- Verified closure/hazard data sources for each launch region.
- Legal and commercial review of provider terms.
- Push notification credentials and app-store setup.
- Product analytics and operational monitoring.
- QA devices and test datasets for geographic edge cases.

## Constraints

- Real-time data coverage differs by region and provider.
- Government feeds may have access, attribution or commercial-use conditions.
- Crowd information may be missing or limited to selected places.
- Routing providers may not reflect newly announced closures immediately.
- Official alert latency is outside the platform's control before publication.
- Weather forecasts are probabilistic and may change.
- Low-connectivity travel regions require deliberate caching and fallback design.

# Risk Assessment

| Risk | Likelihood / impact | Mitigation |
|---|---|---|
| Incorrect or stale hazard information | Medium / Critical | Source hierarchy, freshness checks, official links, fail-safe language and incident process |
| False-safe route recommendation | Medium / Critical | Separate closure validation layer; never equate traffic routing with safety verification |
| Crowd data unavailable | High / Medium | Launch with limited labelled insights; do not promise universal live crowd coverage |
| Provider licensing or pricing changes | Medium / High | Legal review, usage monitoring and replaceable adapters |
| Low everyday engagement | Medium / High | Validate everyday use cases before feature expansion; measure retention by use case |
| Too many notifications | High / Medium | Relevance filters, deduplication, preference controls and notification experiments |
| AI invents a place or instruction | Medium / High | Structured grounding, schema validation, approved-source requirements and deterministic safety rules |
| Integration complexity delays MVP | High / High | Limit launch geography and providers; use phased integrations |
| User misunderstands estimated data as live | Medium / High | Prominent labels, timestamps and confidence indicators |
| Sensitive location data exposure | Low/Medium / Critical | Minimise collection, access controls, encryption, retention controls and security reviews |

# Product Analytics and Instrumentation

Track events only where they support a defined product decision. Suggested event names:

- `home_viewed`
- `weather_detail_opened`
- `daily_suggestion_shown`
- `daily_suggestion_accepted`
- `daily_suggestion_dismissed`
- `alert_received`
- `alert_opened`
- `alert_source_opened`
- `trip_created`
- `itinerary_generated`
- `itinerary_item_added`
- `itinerary_item_completed`
- `packing_item_checked`
- `disruption_matched_to_trip`
- `alternative_plan_shown`
- `alternative_plan_accepted`
- `provider_data_stale`

Avoid recording raw precise location as a general analytics property. Use coarse geography or consented, purpose-limited identifiers.

# MVP Release Acceptance Criteria

The MVP is ready for a controlled pilot when:

1. A user can use Home without creating a trip and receive meaningful weather context.
2. A user can create and edit a basic destination-based trip.
3. The itinerary can display weather context and travel-time estimates with source/freshness indicators.
4. The packing assistant creates an editable checklist using trip dates and activities.
5. Approved official weather/disaster alerts can be ingested, stored, matched and displayed for the pilot geography.
6. An alert that overlaps an active trip is surfaced with its source and geographic scope.
7. Missing, stale or conflicting data is clearly communicated.
8. No route is described as safe solely because a routing provider returned it.
9. Users can manage location and notification permissions.
10. Core provider failures, ingestion lag and duplicate-alert behaviour are observable and tested.
11. Security, privacy, accessibility and usability reviews have been completed for pilot scope.

# Open Questions and Decisions

## Product decisions

- What is the final combined product name and brand identity?
- Which exact capabilities already exist in Taap Chetna?
- Is Weatherise an existing implementation, a concept, or both?
- Is the initial release Android-first, iOS-first or simultaneous?
- Which cities, states or travel corridors are included in the pilot?
- Which languages must be supported at launch?
- Will the product require account creation for basic weather use?

## Data and safety decisions

- Which official weather and disaster feeds can be used commercially?
- Which source will be treated as authoritative for road closures in the pilot region?
- What is the escalation process when official data sources conflict?
- Which crowd data provider has the coverage and rights required for launch?
- What data freshness thresholds are acceptable for each alert class?
- What exact conditions trigger a push notification versus an in-app notice?

## Business decisions

- What is the monetisation strategy, if any, for the first release?
- Will partnerships with tourism boards, transport operators or local authorities be pursued?
- What support model will handle user reports of incorrect alerts or place information?

# Future Scope

Potential future capabilities, subject to evidence and business validation:

- Personalised travel assistant with conversational trip planning.
- Group itineraries with collaborative editing.
- Advanced crowd forecasting and destination heat maps.
- More transport modes and multimodal routing.
- Flight, rail, bus, accommodation and activity booking integrations.
- Offline regional maps and expanded low-connectivity support.
- Multi-country weather and alert integrations.
- Local language alert explanations.
- Wearable and calendar integrations.
- Verified partner channels for local road and destination updates.
- Business dashboards for approved tourism and mobility partners using aggregated, privacy-protected data.

# Recommended Immediate Next Steps

1. **Audit Taap Chetna:** Gather product walkthroughs, feature list, screenshots, repository, deployment details, database model and existing provider/API contracts.
2. **Validate the Weatherise concept:** Separate proposed features from anything already implemented.
3. **Select a pilot geography:** Choose a bounded area where weather, alerts, places and route data can be tested end to end.
4. **Complete provider due diligence:** Confirm commercial rights, data quality, pricing, coverage, rate limits and support contacts.
5. **Run user discovery:** Interview everyday users and travellers; test which use cases cause repeat engagement.
6. **Prototype critical journeys:** Home daily planning, trip creation, packing, and alert-to-itinerary impact.
7. **Define the MVP backlog:** Convert P0 requirements into epics, tickets, owners and test cases.
8. **Set up test data and safety reviews:** Include stale feeds, polygon matching, overlapping alerts, false closure reports and route-provider failure.

# Reference Sources and Integration Documentation

The links below are starting points for technical validation, not evidence that a provider contract or production integration has been approved.

1. **India Meteorological Department — API Management Platform:** https://api.imd.gov.in/public/  
   Official gateway for IMD observations, forecasts, warnings and specialised bulletins.
2. **India Meteorological Department — API Reference:** https://api.imd.gov.in/public/api_reference.html  
   Lists forecast, current weather, nowcast, warning, rainfall, cyclone, highway warning, radar and lightning APIs.
3. **NDMA — Sachet National Disaster Alert Portal and CAP/RSS guidance:** https://sachet.ndma.gov.in/CapFeed  
   Portal provides RSS feeds and documents for RSS and CAP XML integration.
4. **Google Maps Platform — Routes API traffic preferences:** https://developers.google.com/maps/documentation/routes/config_trade_offs  
   Explains traffic-unaware, traffic-aware and traffic-aware-optimal routing behaviour.
5. **Google Maps Platform — Place Details Elements:** https://developers.google.com/maps/documentation/javascript/places-ui-kit/place-details  
   Documents place-detail display elements, including popular-times/busyness information where available.
6. **Mappls — Routing API documentation:** https://developer.mappls.com/documentation/sdk/rest-apis/mappls-routing-api/readme/  
   Routing and driving directions documentation.
7. **Mappls — Nearby API documentation:** https://developer.mappls.com/mapping/nearby-api/  
   Nearby places discovery and POI search documentation.
8. **OpenWeather — API Guide:** https://openweathermap.org/guide  
   Current weather, forecasts, historical weather and weather alert product information.
9. **OpenWeather — Pricing:** https://openweathermap.org/price  
   Current published pricing and usage allowance; re-check before procurement.
10. **India Meteorological Department — RTI response on API use (11 September 2025):** https://internal.imd.gov.in/section/rti/rticases/20260112_rti_211.pdf  
    Historical official statement that no-charge access at that time was for non-commercial use only; current terms must be reconfirmed.

---

## Document Governance

| Field | Value |
|---|---|
| Version | 1.0 |
| Status | Draft for stakeholder review |
| Owner | To be assigned |
| Approvers | Product, engineering, design, data/safety and business stakeholders |
| Next review | After Taap Chetna audit and pilot-region/provider validation |

**Approval note:** This PRD is a product baseline, not a final technical contract. Items marked as assumptions, provider candidates or open questions must be resolved before implementation commitments are made.
