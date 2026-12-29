# Shakti Phase 1 — Intent Taxonomy (`[PROPOSED]`)

**Status:** Draft (`[PROPOSED]` — awaiting Product Owner & ML Owner sign-off)  
**Scope:** Domain-specific conversational intelligence for **Shakti** (Weather, Heat-Health, Travel & Destination Assistance, Packing & Activity Recommendations).

---

## Supported Intents (`I01`–`I12`)

| Intent ID | Intent Label | Definition | Key Boundary Notes |
|---|---|---|---|
| `I01` | `CURRENT_WEATHER` | Questions about current / present-day weather conditions at a location (temperature, rain, humidity, fog, wind, sky). | Present-day / right-now framing only. |
| `I02` | `WEATHER_FORECAST` | Questions about future weather conditions (tomorrow, weekend, next week) **without** explicit trip/travel context. | Use `I04` (`TRAVEL_WEATHER`) if tied to a trip, tour, or stay. |
| `I03` | `HEAT_RISK` | Questions asking whether heat exposure or an outdoor activity in heat is safe/risky for a person or group. | Not a medical diagnosis; distinct from general precautions (`I08`). |
| `I04` | `TRAVEL_WEATHER` | Questions about weather specifically during a planned trip, holiday, tour, or destination stay. | Must include trip/travel/stay framing; otherwise use `I02`. |
| `I05` | `PACKING_ADVICE` | Requests for packing checklists, clothing, or items to carry for a trip, season, or activity. | Focuses on what to pack/carry, not what to do (`I06`). |
| `I06` | `ACTIVITY_SUGGESTION` | Requests for what activities to do (indoor/outdoor) or suitable timing for an activity at a place. | Focuses on *what to do* / *when*, not *where to travel* (`I07`). |
| `I07` | `DESTINATION_DISCOVERY` | Requests for *where to go* / destination recommendations based on interests, season, or trip type. | Distinct from `I06` (activities at an already-chosen destination). |
| `I08` | `SAFETY_INFORMATION` | General weather/travel hazard precautions and dos/don'ts (heatwave, lightning, fog, cyclone, flood, landslide). | General precautions, not a personal heat-risk check (`I03`). |
| `I09` | `FOLLOW_UP` | Context-dependent continuation of the previous user turn (e.g., *"What about tomorrow?"*, *"Aur footwear ka kya?"*). | Requires `context_text`; do not tag every query with "tomorrow" as `I09`. |
| `I10` | `CLARIFICATION` | Correction or refinement of a previously supplied entity/value (e.g., changing city, date, duration, or time of day). | Requires `context_text` showing the prior value being corrected. |
| `I11` | `OUT_OF_SCOPE` | Clear, understandable requests outside Shakti's domains (coding, recipes, finance, resume help, general trivia). | Must be interpretable; if uninterpretable, use `I12`. |
| `I12` | `UNKNOWN` | Genuinely uninterpretable fragments or unresolved references **without** prior context (`context_text` empty). | Not merely short or missing a location/date (e.g., *"Weather?"* is `I01`, not `I12`). |
