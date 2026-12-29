# Shakti Phase 2 — Entity Labelling Guidelines

1. Annotate spans in the original text; do not transliterate or translate the surface text.
2. Preserve Devanagari and Roman-script wording.
3. Entity type and semantic role are separate.
4. Mark unresolved, ambiguous, or context-dependent spans without guessing.
5. Do not infer missing locations, dates, units, currencies, budgets, group sizes,
   travel modes, or activities.
6. Relative dates require supplied reference datetime and timezone for resolution.
7. `LLM_GENERATED_UNREVIEWED` is retained until explicit human review.
8. Human reviewers must not alter Phase 1 intent labels or raw candidate records.
9. Candidate, reviewed, and evaluation datasets remain separate.
10. Heuristic confidence scores are rule-match scores, not calibrated probabilities.
