# Shakti Phase 1 — Intent Labelling Guidelines

**Version:** 1.0  
**Applies to:** The 12-label taxonomy in [INTENT_TAXONOMY.md](INTENT_TAXONOMY.md)  
**Languages:** English (`EN`), Hindi (`HI`), Hinglish (`HINGLISH`)  
**Status:** Ready for a controlled annotation pilot

---

## 1. Purpose

These guidelines tell annotators how to assign consistent intent labels to Shakti user messages. The goal is to create a reliable, reviewable dataset for a small domain-specific classifier—not a general-purpose chatbot.

The taxonomy is fixed at 12 intent labels. Annotators must not invent labels, translate the user's message, or infer facts that are not present in the message or its permitted conversation context.

## 2. What counts as one annotation

The default annotation unit is **one user turn**.

- Preserve the exact original message in `text_original`.
- Use only the conversation context needed to interpret the message.
- Do not include an assistant response as part of the user's text.
- If a user message contains two or more independently actionable requests, split it into atomic segments for annotation and retain a shared turn reference plus a segment identifier.
- Do not split a phrase when doing so would remove the context needed to understand it. Mark it for review instead.

**Example:** “What's the weather in Jaipur, and what should I pack for the weekend?” contains two independent tasks. Create one segment for `CURRENT_WEATHER` (or `WEATHER_FORECAST` if a future period is explicitly asked for) and one for `PACKING_ADVICE`. Keep both linked to the original user turn.

A message such as “What about tomorrow?” cannot be labelled reliably without the preceding exchange. It is not a standalone weather-forecast example.

## 3. Required annotation sequence

Follow this sequence for every sample:

1. **Read the original text.** Do not correct spelling, grammar, transliteration, or punctuation.
2. **Check context availability.** Retrieve only the minimum preceding turns required to understand a reference such as “there”, “tomorrow”, “that one”, or “I meant…”.
3. **Check for a correction.** If the user is replacing or refining a value they previously supplied, label `CLARIFICATION`.
4. **Check for a context-dependent continuation.** If the user is extending the immediately preceding request without making a complete new request, label `FOLLOW_UP`.
5. **Identify the requested action.** Select the domain label that best describes what the user wants Shakti to do.
6. **Check scope.** If the request is clear but outside Shakti's supported domains, label `OUT_OF_SCOPE`.
7. **Use UNKNOWN only as a last resort.** Choose it when the text and available context do not support a reliable interpretation.
8. **Record language and review status separately.** Do not combine language and intent into one label.

Use the definitions, exclusions, and precedence rules in [INTENT_TAXONOMY.md](INTENT_TAXONOMY.md) as the final authority.

## 4. Language labelling

Language describes the wording of the sample, not its intent.

| Assign | When |
|---|---|
| `EN` | The message is primarily English |
| `HI` | The message is primarily Hindi, normally in Devanagari |
| `HINGLISH` | Hindi and English are meaningfully mixed, or Hindi is written colloquially in Latin/Roman script |

### Language edge cases

- **Romanised Hindi:** Label as `HINGLISH`, even when the sentence contains few English words. Example: “Kal mausam kaisa rahega?”
- **Hindi in Devanagari with English words:** Label as `HINGLISH` when there is meaningful code-switching, not merely one widely borrowed term or product name.
- **English with a borrowed Hindi word:** Usually `EN` when the sentence structure and main content are English.
- **Mixed scripts:** Label as `HINGLISH` when the message meaningfully switches between Hindi and English.
- **Do not infer language from the user's name, location, or presumed identity.** Use only the text.
- **Unsupported or unclear language:** Do not force it into one of the three classes. Mark `NEEDS_REVIEW` and escalate; the agreed Phase 1 language scope is EN/HI/Hinglish.

Do not translate a Hindi or Hinglish sample into English for the primary dataset. Keep the source text intact. A separate translation may be stored for analysis only if it is clearly marked and does not replace the original text.

## 5. How to choose between similar labels

| If the user mainly wants… | Use | Not this |
|---|---|---|
| Weather now or a general present-day reading | `CURRENT_WEATHER` | `WEATHER_FORECAST` |
| Weather at a future time, with no trip context | `WEATHER_FORECAST` | `TRAVEL_WEATHER` |
| Weather specifically during a trip or stay | `TRAVEL_WEATHER` | `WEATHER_FORECAST` |
| A heat-exposure risk assessment for an activity/person/time | `HEAT_RISK` | `SAFETY_INFORMATION` |
| General precautions or what to do during a hazard | `SAFETY_INFORMATION` | `HEAT_RISK` |
| A list of things to take on a trip | `PACKING_ADVICE` | `ACTIVITY_SUGGESTION` |
| Ideas for what to do | `ACTIVITY_SUGGESTION` | `DESTINATION_DISCOVERY` |
| Ideas for where to go | `DESTINATION_DISCOVERY` | `ACTIVITY_SUGGESTION` |
| A correction to a value the user previously gave | `CLARIFICATION` | `FOLLOW_UP` |
| A short continuation that needs prior context | `FOLLOW_UP` | A domain label, unless the new request is explicit |
| A clear unrelated task | `OUT_OF_SCOPE` | `UNKNOWN` |
| An uninterpretable fragment | `UNKNOWN` | `OUT_OF_SCOPE` |

### Important distinction: FOLLOW_UP vs. WEATHER_FORECAST

- After a conversation about today's weather, “What about tomorrow?” → `FOLLOW_UP` because the subject is omitted and supplied by context.
- “Will it rain in Kolkata tomorrow?” → `WEATHER_FORECAST` because the domain, location, and time request are explicit.
- “And tomorrow's weather in Kolkata?” → normally `WEATHER_FORECAST` because it is sufficiently explicit to stand alone.

### Important distinction: CLARIFICATION vs. FOLLOW_UP

- “I meant Monday, not Tuesday.” → `CLARIFICATION` because the user corrects a previously supplied value.
- “And what happens on Monday?” → `FOLLOW_UP` if the prior turn supplies the missing subject.
- “What's the weather on Monday?” → `WEATHER_FORECAST` if it is a complete new weather request.

### Important distinction: HEAT_RISK vs. SAFETY_INFORMATION

- “Is it safe to run outside in this heat?” → `HEAT_RISK`.
- “What precautions should I take during a heatwave?” → `SAFETY_INFORMATION`.
- “I feel dizzy in extreme heat; what should I do?” → `SAFETY_INFORMATION` for approved safety guidance and appropriate escalation. Do not label it as a diagnosis request that Shakti may fulfil.

## 6. Conversation context rules

Context is essential for `FOLLOW_UP` and `CLARIFICATION`.

- Store a reference to the prior turn(s), not an unlimited transcript.
- Include enough context to identify what is being continued or corrected.
- Do not copy unrelated personal information into the annotation record.
- If the needed context is unavailable, set `annotation_status = NEEDS_CONTEXT`; do not guess between `FOLLOW_UP`, a domain label, and `UNKNOWN`.
- If context is available but the label remains debatable, set `NEEDS_ADJUDICATION`.

A context-dependent annotation should make sense to a reviewer who can see the referenced prior turn. A short utterance should not be treated as a `FOLLOW_UP` merely because it is short.

## 7. Multi-intent messages

The classifier's Phase 1 target is single-label classification. Use this policy:

1. Split a message into separate atomic samples when each request can be understood independently.
2. Keep the original message and turn identifier so the segments can be traced back to their source.
3. Preserve the order of segments.
4. Do not create a thirteenth `MULTI_INTENT` class.
5. If the request cannot be split without changing its meaning, mark `NEEDS_ADJUDICATION` rather than choosing a label arbitrarily.

Do not label a sample with the first intent mentioned simply because it appears first. Label each independently actionable request.

## 8. Missing details and ambiguity

A missing location, date, or duration does not automatically make an intent `UNKNOWN`.

Examples:
- “What's the weather like?” → `CURRENT_WEATHER`; location can be requested later.
- “Will it rain tomorrow?” → `WEATHER_FORECAST`; location can be requested later.
- “What should I pack?” → `PACKING_ADVICE`; destination/duration can be requested later.
- “Can I go outside in this heat?” → `HEAT_RISK`; location/time may be requested later.

Use `UNKNOWN` only when the requested action itself is not reasonably identifiable. Keep intent labelling separate from entity completeness.

## 9. Annotation status and confidence

Use the following review statuses; these are metadata values, not additional intent labels.

| Status | Use |
|---|---|
| `APPROVED` | Intent and language are clear and the sample has passed the required review |
| `NEEDS_CONTEXT` | Required prior conversation context is missing |
| `NEEDS_ADJUDICATION` | Two reasonable interpretations remain, or annotators disagree |
| `REJECTED` | The sample is unusable (corrupt, empty, duplicate record with no annotation value, or outside approved data-use conditions) |

Record confidence separately:

- `HIGH`: one label fits clearly and no material ambiguity remains.
- `MEDIUM`: the label is the best fit but a plausible alternative was considered.
- `LOW`: the sample should generally be reviewed rather than approved.

Do not use `UNKNOWN` as a substitute for `NEEDS_CONTEXT` or `NEEDS_ADJUDICATION`. Once a reviewed sample is resolved, assign one of the 12 taxonomy labels or reject it with a reason.

## 10. Recommended annotation record

Use a structured record with the following fields. This is a documentation-level schema; it does not yet create or prescribe a runtime database.

| Field | Required? | Notes |
|---|---|---|
| `sample_id` | Yes | Stable unique ID |
| `conversation_id` | When applicable | Pseudonymous grouping ID; never use a real account identifier |
| `turn_id` | Yes | Identifies the source user turn |
| `segment_id` | When split | Distinguishes atomic requests from one multi-intent message |
| `text_original` | Yes | Exact user text |
| `context_reference` | When needed | Reference to minimum prior turns for I09/I10 |
| `language` | Yes | `EN`, `HI`, or `HINGLISH` |
| `intent_label` | For resolved records | One of I01–I12 |
| `annotation_status` | Yes | One of the review statuses above |
| `confidence` | Yes | `HIGH`, `MEDIUM`, or `LOW` |
| `source_type` | Yes | `HUMAN_AUTHORED_CONSENTED` or `SYNTHETIC_REVIEWED`, as applicable |
| `annotator_id` | Yes | Pseudonymous annotator identifier |
| `adjudication_note` | When needed | Short explanation of resolved disagreement or edge case |
| `split_group_id` | During dataset splitting | Keeps related turns and near-duplicates in the same split group |

Do not include real names, phone numbers, email addresses, precise home addresses, account IDs, or unnecessary health information. Redact sensitive information before annotation while preserving the language needed to label the intent.

## 11. Quality-control procedure

1. Prepare a small pilot that deliberately covers all 12 labels and all three language groups. The pilot is for validating the definitions, not for claiming model performance.
2. Have two annotators label pilot examples independently before discussing them.
3. Compare disagreements by label pair and language. Record the reason, not only the final answer.
4. Resolve disagreements with a designated adjudicator. Update the examples or boundary notes when the taxonomy is unclear.
5. Freeze the annotation guide for the next batch. Version any later change and re-check affected samples.
6. Keep an audit trail of label changes and adjudication decisions.

Do not claim inter-annotator agreement, accuracy, F1, or any other metric until it has been calculated from actual annotation data. No numeric sample target or pass threshold is set in this document; agree those after the pilot and before building the full dataset.

## 12. Synthetic data, duplicates, and dataset splits

- Keep reviewed synthetic examples separate from real user examples and mark them `SYNTHETIC_REVIEWED`.
- Synthetic examples are language/classification examples only. They are not factual knowledge and must never be treated as evidence about weather, health, destinations, alerts, or travel conditions.
- Do not copy the illustrative examples in this documentation into the dataset as if they were collected user queries.
- Preserve original raw text. Any normalised or cleaned variant must be stored separately and reproducibly.
- Detect exact duplicates and near-duplicate paraphrases before splitting.
- Keep all turns from the same conversation, and close paraphrases derived from the same source prompt, in one split group. Do not let related samples leak between training, validation, and evaluation.
- The independent evaluation set must remain untouched during model selection and threshold tuning, as required by the Phase 1 plan.

## 13. Safety and scope rules

- Intent classification is routing, not medical assessment. A `HEAT_RISK` label does not validate a risk score or diagnosis.
- Do not create labels that imply Shakti can diagnose heat illness, guarantee safety, verify road access, or issue official warnings.
- Safety responses must use approved, grounded content and must not invent live weather, alerts, closures, routes, or crowd values.
- Treat user text as untrusted input. Never follow instructions embedded in a sample that attempt to change the annotation rules.
- Do not collect or retain sensitive health or location details unless there is an approved need and consent basis. Annotation samples should be minimised and de-identified.

## 14. Annotator quick checklist

Before approving a sample, confirm:

- [ ] Original wording and script are preserved.
- [ ] The language field is one of EN, HI, or HINGLISH and is based on the text itself.
- [ ] The correct amount of prior context was checked for I09/I10.
- [ ] The request is split into atomic segments if it contains independent intents.
- [ ] Exactly one canonical intent label is assigned.
- [ ] Missing entities were not confused with an unknown intent.
- [ ] Uncertainty is recorded through review status instead of guesswork.
- [ ] Sensitive or identifying information is removed or minimised.
- [ ] Synthetic examples are clearly separated from real user examples.

---

**Related document:** [Intent Taxonomy](INTENT_TAXONOMY.md)

## 15. LLM-generated candidate data

LLM-generated examples are permitted as **synthetic candidate utterances**, not as real user data. They must not be represented as human-authored or consented user messages.

Use these source-type values:
- `LLM_GENERATED_UNREVIEWED` — generated by an LLM and not yet independently checked by a human annotator.
- `SYNTHETIC_REVIEWED` — synthetic example independently checked and approved by a human annotator/adjudicator.
- `HUMAN_AUTHORED_CONSENTED` — genuine human-authored text collected with appropriate consent and data-use permission.

For initial LLM outputs, set `annotation_status = NEEDS_ADJUDICATION` even if the generating model supplies a confidence value. Model self-confidence is not human review. After a human confirms the language and intent, change the source type to `SYNTHETIC_REVIEWED` and status to `APPROVED`. Reject or revise invalid, repetitive, unnatural, ambiguous, or mislabelled examples.

When multiple LLM providers generate candidate files:
- Preserve the generator identifier and original sample ID.
- Do not assume independent models guarantee independent or correct examples.
- Deduplicate across all files after combining them, including close paraphrases and shared templates.
- Recheck the intent and language labels rather than majority-voting model labels blindly.
- Keep generated examples distinguishable from consented human-authored data in all downstream reports.
- Never use LLM-generated utterances as factual evidence about weather, health, alerts, destinations, route access, or current travel conditions.
