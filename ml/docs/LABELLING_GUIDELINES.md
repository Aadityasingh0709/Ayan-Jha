# Shakti Phase 1 — Labelling & Quality Guidelines (`[PROPOSED]`)

**Status:** Draft (`[PROPOSED]` — awaiting Product Owner & ML Owner sign-off)

---

## 1. Language Tagging Rules

- `EN`: Primarily English wording.
- `HI`: Hindi written in **Devanagari** script.
- `HINGLISH`: Meaningful Hindi–English code-switching or colloquial Hindi written in **Roman/Latin** script.
- Never infer language from city names, person names, or demographics.

## 2. Single-Intent & Context Rules

- **One primary intent per utterance:** If a query contains two independent requests, flag it for `HUMAN_ADJUDICATION` or splitting rather than inventing a multi-intent label.
- **Context-dependent intents (`I09`, `I10`):** Always evaluate `text_original` together with `context_text`. Never evaluate `FOLLOW_UP` or `CLARIFICATION` in isolation.
- **`UNKNOWN` (`I12`) vs. `FOLLOW_UP` (`I09`):** An unresolved anaphora (e.g., *"Check that second one again"*, *"Pichhla wala hi theek hai"*) is `UNKNOWN` when `context_text` is empty, and `FOLLOW_UP` only when `context_text` provides the referenced prior turn.

## 3. Boundary Disambiguation (From 180-Example Pilot Audit)

- **Tour weather vs. sightseeing (`I04` vs. `I06`):** If the user asks whether weather during a tour will be suitable (e.g., *"Udaipur wale tour ke dauran mausam ghoomne layak rahega na?"*), tag `I04` (`TRAVEL_WEATHER`).
- **Safe activities in bad weather (`I06` vs. `I08`):** If the primary ask is *what activities to do* (e.g., indoor/safe activities during rain), tag `I06` (`ACTIVITY_SUGGESTION`); if asking *what precautions to follow*, tag `I08` (`SAFETY_INFORMATION`).

## 4. Data Hygiene, Leakage & Safety Rules

- **Near-duplicates & template swaps:** Flag city-swap templates and identical target utterances across providers (`Shakti_Phase1_Near_Duplicate_Review.csv`) for human keep/remove adjudication so identical patterns do not leak across train and evaluation splits.
- **Synthetic provenance:** Keep LLM-generated candidates marked `LLM_GENERATED_UNREVIEWED` / `CANDIDATE_ONLY_NOT_APPROVED` until human adjudication completes.
- **Privacy & safety:** Reject examples containing real PII, medical diagnosis requests, or claims that Shakti guarantees route/health safety.
