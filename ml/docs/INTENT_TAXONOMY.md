# Shakti Phase 1 — Intent Taxonomy

**Version:** 1.0  
**Status:** Approved label inventory; ready for a controlled annotation pilot  
**Scope:** English, Hindi, and Hinglish  
**Model scope:** Single-label intent classification; implementation and training remain subject to the Phase 0 gate  
**Owner decision:** The Product Owner selected all 12 proposed labels and all three language groups on 29 December 2026.

---

## 1. Purpose

This document defines the user-intent labels Shakti will recognise in Phase 1. It is the canonical reference for dataset annotation, classifier labels, evaluation, and later change review.

Shakti is a domain-specific assistant for:

- Weather intelligence
- Heat-health information
- Travel and destination assistance
- Packing and activity recommendations

It is not a general-purpose chatbot. A request that is clearly understandable but unrelated to these domains belongs to `OUT_OF_SCOPE`; a request that cannot be interpreted reliably belongs to `UNKNOWN`.

## 2. Language scope

The same 12 intents apply to all three supported language groups. Language is a separate annotation field; it is never encoded into the intent name.

| Language code | Label | Annotation meaning |
|---|---|---|
| `EN` | English | Primarily English wording |
| `HI` | Hindi | Primarily Hindi, normally written in Devanagari |
| `HINGLISH` | Hinglish | Hindi-English code-switching, or colloquial Hindi written in Latin/Roman script |

Preserve the user's original wording and script. Do not translate, transliterate, or rewrite an utterance to make it easier to label. See [Labelling Guidelines](LABELLING_GUIDELINES.md) for language edge cases.

## 3. Label inventory

The classifier uses exactly one primary label from this fixed inventory for each approved atomic utterance.

| ID | Canonical label | Category | Short definition |
|---|---|---|---|
| I01 | `CURRENT_WEATHER` | Weather | Current or present-day weather conditions at a location |
| I02 | `WEATHER_FORECAST` | Weather | Weather expected at a location at a specified future time |
| I03 | `HEAT_RISK` | Heat-health | Whether heat exposure or a planned activity presents a heat-related risk |
| I04 | `TRAVEL_WEATHER` | Travel | Weather information specifically for a trip, destination, or travel period |
| I05 | `PACKING_ADVICE` | Travel | Items or checklist to pack for a trip, destination, season, or activity |
| I06 | `ACTIVITY_SUGGESTION` | Activities | Activities to do, especially with weather or timing considered |
| I07 | `DESTINATION_DISCOVERY` | Travel | Places or destinations to visit or explore |
| I08 | `SAFETY_INFORMATION` | Safety | General weather, heat, or travel safety precautions and response guidance |
| I09 | `FOLLOW_UP` | Conversation control | A context-dependent continuation of the preceding conversation |
| I10 | `CLARIFICATION` | Conversation control | A correction or refinement of information the user previously supplied |
| I11 | `OUT_OF_SCOPE` | Routing | A clear request outside Shakti's supported domains |
| I12 | `UNKNOWN` | Routing | An unintelligible, underspecified, or context-unresolvable request |

The IDs and canonical label strings are stable identifiers. Do not create language-specific variants or add new labels inside a dataset.

## 4. Label definitions and boundaries

### I01 — `CURRENT_WEATHER`

**Definition:** The user wants current, latest, or present-day weather conditions for a location.

**Include:**
- Current temperature, humidity, rain, wind, cloud cover, or general conditions.
- An unqualified question such as “What's the weather in Kolkata?” when no future period is requested.
- A request for today's general weather when it is not specifically asking about a later forecast period.

**Do not use when:**
- The user explicitly asks about a future date/time: use `WEATHER_FORECAST`.
- The weather question is explicitly tied to a trip or travel window: use `TRAVEL_WEATHER`.
- The main question is whether heat exposure is safe: use `HEAT_RISK`.

**Illustrative examples:**

| Language | Example |
|---|---|
| EN | “What's the weather like in Kolkata right now?” |
| HI | “कोलकाता में अभी मौसम कैसा है?” |
| HINGLISH | “Kolkata mein abhi weather kaisa hai?” |

### I02 — `WEATHER_FORECAST`

**Definition:** The user wants expected weather at a location for a future time or period, without the request being primarily about a trip.

**Include:**
- Rain or temperature expected tomorrow, next week, or at a future hour.
- Hourly or daily future forecasts for a selected location.
- Future weather comparisons when no trip context is expressed.

**Do not use when:**
- The forecast is specifically for a trip or destination travel window: use `TRAVEL_WEATHER`.
- The user asks whether an activity is safe in heat: use `HEAT_RISK`.
- The user asks what activity to do: use `ACTIVITY_SUGGESTION`.

**Illustrative examples:**

| Language | Example |
|---|---|
| EN | “Will it rain in Kolkata tomorrow?” |
| HI | “क्या कल कोलकाता में बारिश होगी?” |
| HINGLISH | “Kal Kolkata mein rain hoga kya?” |

### I03 — `HEAT_RISK`

**Definition:** The user wants an assessment or explanation of heat-related exposure risk for a person, activity, place, or time.

**Include:**
- Whether it is advisable to go outdoors or work outside in current heat.
- Whether a planned outdoor activity may expose someone to high heat.
- Questions about heat stress, heat index, or the risk associated with a stated heat condition.

**Do not use when:**
- The user asks for general precautions during a heatwave, without asking for a risk assessment: use `SAFETY_INFORMATION`.
- The user asks for a weather reading only: use `CURRENT_WEATHER` or `WEATHER_FORECAST`.
- The user asks for diagnosis: Shakti must not diagnose. A request about possible heat-illness symptoms is routed to `SAFETY_INFORMATION` for approved safety guidance, not a diagnostic response.

**Illustrative examples:**

| Language | Example |
|---|---|
| EN | “Is it safe to walk outside in this heat?” |
| HI | “क्या इतनी गर्मी में बाहर टहलना सुरक्षित है?” |
| HINGLISH | “Itni garmi mein bahar walk karna safe hai?” |

### I04 — `TRAVEL_WEATHER`

**Definition:** The user wants weather information in the context of a trip, journey, destination stay, or travel dates.

**Include:**
- Weather at a destination during a planned trip.
- Weather for a travel date range or a journey involving multiple destinations.
- Weather comparisons used to understand conditions during a planned holiday or trip.

**Do not use when:**
- The user asks a general future forecast without travel context: use `WEATHER_FORECAST`.
- The user asks what to pack: use `PACKING_ADVICE`.
- The user asks where to go: use `DESTINATION_DISCOVERY`.

**Illustrative examples:**

| Language | Example |
|---|---|
| EN | “What will the weather be like in Darjeeling during my trip next weekend?” |
| HI | “अगले सप्ताहांत मेरी यात्रा के दौरान दार्जिलिंग का मौसम कैसा रहेगा?” |
| HINGLISH | “Next weekend trip ke time Darjeeling ka weather kaisa rahega?” |

### I05 — `PACKING_ADVICE`

**Definition:** The user wants help deciding what items, clothing, or essentials to pack for a trip or activity.

**Include:**
- Packing lists for a destination, duration, season, or planned activity.
- Weather-aware clothing and travel essentials.
- Adding, removing, or prioritising items on a trip checklist.

**Do not use when:**
- The user asks for activities to do: use `ACTIVITY_SUGGESTION`.
- The user asks for destination ideas: use `DESTINATION_DISCOVERY`.
- The user asks only about destination weather: use `TRAVEL_WEATHER`.

**Illustrative examples:**

| Language | Example |
|---|---|
| EN | “What should I pack for a four-day trip to Jaipur?” |
| HI | “जयपुर की चार दिन की यात्रा के लिए मुझे क्या सामान रखना चाहिए?” |
| HINGLISH | “Jaipur ke 4-day trip ke liye kya pack karun?” |

### I06 — `ACTIVITY_SUGGESTION`

**Definition:** The user wants recommendations for activities to do, or suitable times to do them.

**Include:**
- Indoor or outdoor activities for a location or day.
- Weather-aware suggestions for walks, sightseeing, exercise, or recreation.
- Suitable activity windows when the question is about choosing an activity.

**Do not use when:**
- The user asks whether a particular activity is safe in heat: use `HEAT_RISK`.
- The user asks for weather data only: use `CURRENT_WEATHER`, `WEATHER_FORECAST`, or `TRAVEL_WEATHER`.
- The user asks which destinations to visit: use `DESTINATION_DISCOVERY`.

**Illustrative examples:**

| Language | Example |
|---|---|
| EN | “What outdoor activities can I do this afternoon?” |
| HI | “आज दोपहर मैं कौन-सी बाहरी गतिविधियाँ कर सकता हूँ?” |
| HINGLISH | “Aaj afternoon mein bahar kya activities kar sakta hoon?” |

### I07 — `DESTINATION_DISCOVERY`

**Definition:** The user wants suggestions for places, attractions, regions, or destinations to visit or explore.

**Include:**
- Destination discovery by region, budget, season, interest, or place type.
- Recommendations for hill stations, beaches, cities, attractions, or weekend destinations.
- Questions about where to go.

**Do not use when:**
- The user has already selected a destination and asks about weather during the trip: use `TRAVEL_WEATHER`.
- The user asks for a day-wise plan or activities at a known destination: use `ACTIVITY_SUGGESTION` unless the main request is still choosing a destination.
- The user asks what to pack: use `PACKING_ADVICE`.

**Illustrative examples:**

| Language | Example |
|---|---|
| EN | “Suggest hill stations to visit in Himachal.” |
| HI | “हिमाचल में घूमने के लिए कुछ पहाड़ी जगहें सुझाइए।” |
| HINGLISH | “Himachal mein ghoomne ke liye kuch hill stations suggest karo.” |

### I08 — `SAFETY_INFORMATION`

**Definition:** The user wants general precautions, safety instructions, or response guidance related to weather, heat, or travel disruptions.

**Include:**
- General precautions during heatwaves, storms, floods, lightning, or severe weather.
- What to do when an official weather or disaster warning is issued.
- General first-response guidance for possible heat-illness symptoms, using approved content and appropriate emergency escalation.
- Travel safety guidance related to weather hazards or disruptions.

**Do not use when:**
- The user asks for a specific heat-exposure risk assessment: use `HEAT_RISK`.
- The user asks for a weather measurement or forecast only: use the relevant weather label.
- The user asks for a diagnosis or treatment plan: do not diagnose; route only to safe, approved guidance.

**Illustrative examples:**

| Language | Example |
|---|---|
| EN | “What precautions should I take during a heatwave?” |
| HI | “लू चलने के दौरान मुझे कौन-सी सावधानियाँ बरतनी चाहिए?” |
| HINGLISH | “Heatwave ke time kya precautions lene chahiye?” |

### I09 — `FOLLOW_UP`

**Definition:** The user continues the immediately preceding conversation with a short or context-dependent request that cannot be interpreted completely on its own.

**Include:**
- Elliptical follow-ups such as “And tomorrow?”, “What about there?”, or “And for children?” when the preceding turns supply the missing subject.
- Requests to extend the same answer or comparison without restating the domain task.

**Do not use when:**
- The new message clearly states its own domain request, even if it refers to previous information; use the relevant domain label.
- The user corrects a previously supplied value: use `CLARIFICATION`.
- No usable prior context exists: mark the record `NEEDS_CONTEXT` during annotation; do not guess.

**Illustrative examples** (assume the preceding exchange was about current weather in Kolkata):

| Language | Example |
|---|---|
| EN | “What about tomorrow?” |
| HI | “और कल का क्या?” |
| HINGLISH | “Aur kal ka kya scene hai?” |

### I10 — `CLARIFICATION`

**Definition:** The user corrects, replaces, or refines a detail they previously supplied, such as a location, date, duration, destination, activity, or preference.

**Include:**
- “I meant next Monday, not tomorrow.”
- “Not Jaipur — I said Jodhpur.”
- A changed trip duration or corrected location/date.

**Do not use when:**
- The user asks a new, self-contained question: use the relevant domain label.
- The user asks Shakti to explain or elaborate on its previous answer without correcting their own earlier information: use `FOLLOW_UP` when context-dependent.
- The user gives a complete new request that happens to mention a different place/date: use the relevant domain label.

**Illustrative examples:**

| Language | Example |
|---|---|
| EN | “I meant next Monday, not tomorrow.” |
| HI | “मेरा मतलब कल नहीं, अगले सोमवार से था।” |
| HINGLISH | “Mera matlab tomorrow nahi, next Monday tha.” |

### I11 — `OUT_OF_SCOPE`

**Definition:** The user's request is understandable, but its requested task is outside Shakti's supported weather, heat-health, travel, packing, or activity domains.

**Include:**
- General coding, homework, entertainment, politics, unrelated factual research, creative writing, or other unrelated tasks.
- Clear requests for general-purpose conversation that Shakti is not designed to handle.

**Do not use when:**
- The request is in a supported domain but vague or missing context: use the appropriate domain label or `UNKNOWN`, as applicable.
- The message is too unclear to identify what the user wants: use `UNKNOWN`.

**Illustrative examples:**

| Language | Example |
|---|---|
| EN | “Explain quantum entanglement.” |
| HI | “मुझे फ्रांसीसी क्रांति के बारे में बताइए।” |
| HINGLISH | “Mujhe Java programming sikhao.” |

### I12 — `UNKNOWN`

**Definition:** The message does not provide enough interpretable information to identify a supported intent or a clearly out-of-scope task.

**Include:**
- Unintelligible or severely incomplete text.
- Context-dependent references when the required context is unavailable.
- Ambiguous fragments for which annotators cannot determine the requested action.

**Do not use when:**
- The request is clearly unrelated to Shakti: use `OUT_OF_SCOPE`.
- A short message can be confidently interpreted using available context: use `FOLLOW_UP` or `CLARIFICATION`.
- A supported domain is clear but an entity such as location is missing: use the relevant domain label; entity extraction or a later clarification step handles the missing detail.

**Illustrative examples:**

| Language | Example |
|---|---|
| EN | “Do that thing for the other one.” (no usable context) |
| HI | “वही वाला कर दो।” (no usable context) |
| HINGLISH | “Woh wala kar de na.” (no usable context) |

## 5. High-level precedence for overlapping labels

Apply these rules in order, using the available conversation context:

1. **Correction of a previously supplied detail** → `CLARIFICATION`.
2. **Context-dependent continuation without a complete new request** → `FOLLOW_UP`.
3. **A clear, self-contained supported-domain request** → the matching domain label I01–I08.
4. **A clear request outside the supported domains** → `OUT_OF_SCOPE`.
5. **No reliable interpretation** → `UNKNOWN` or a review status if more context may resolve it.

These rules do not mean every message containing “tomorrow” is a follow-up. “Will it rain tomorrow?” is `WEATHER_FORECAST`; “What about tomorrow?” after a weather exchange is `FOLLOW_UP`.

## 6. Dataset and annotation contract

Each approved annotation must contain, at minimum:

| Field | Requirement |
|---|---|
| `sample_id` | Stable unique sample identifier |
| `text_original` | Exact user wording, preserving spelling, punctuation, and script |
| `language` | One of `EN`, `HI`, `HINGLISH` |
| `intent_label` | Exactly one canonical label from I01–I12 |
| `annotation_status` | `APPROVED` only after required review; otherwise use a review status from the guidelines |
| `source_type` | Distinguish real consented/approved examples from reviewed synthetic examples |
| `context_reference` | Reference to the minimum prior context needed for I09/I10, when applicable |

Recommended additional fields include `conversation_id`, `turn_id`, `segment_id`, `annotator_id` (pseudonymous), `confidence`, `notes`, and a later `split_group_id` for leakage-safe dataset partitioning.

This document defines labels, not a commitment to a dataset size, classifier score, or model architecture. Those decisions require measured pilot and evaluation evidence.

## 7. Governance

- Do not silently change a label's meaning or reuse an ID for a new intent.
- Record proposed label changes with examples, reason, affected data, and migration impact.
- Re-annotate affected samples after an approved definition change.
- Treat the examples in this document as illustrative synthetic examples, not collected user data.
- This taxonomy does not authorise model training, dependency installation, application changes, or bypassing the Phase 0 sign-off recorded in `ml/execution.md`.

---

**Related document:** [Labelling Guidelines](LABELLING_GUIDELINES.md)
