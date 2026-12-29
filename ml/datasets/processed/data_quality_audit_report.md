# Shakti Phase 1 — Candidate Dataset Validation & Quality Audit

- **Generated (UTC):** `2026-12-29T09:35:07.187220+00:00`
- **Raw file:** `C:\Users\HP\OneDrive\Desktop\ayan jha\ml\datasets\raw\shakti_phase1_llm_candidates_2026-12-29.csv`
- **Rows / Columns:** `691` rows × `29` columns
- **Unique `sample_id`s:** `691`
- **Structural Validation Passed:** `True`
- **Human Approval Status:** `PENDING` (`LLM_GENERATED_UNREVIEWED` / `CANDIDATE_ONLY_NOT_APPROVED`)

## Structural Checks
- Missing columns: `0`
- Extra columns: `0`
- Malformed rows: `0`
- Duplicate `sample_id`s: `0`
- Invalid intent mappings: `0`
- Invalid languages: `0`
- Empty required fields: `0`
- Missing context/conversation/turn for `I09`/`I10`: `0`

## Duplicate & Leakage Findings
- Exact duplicates (`text` + `context` + `language`): `0` groups
- Repeated target text across different contexts (`text_original` + `language`): `10` groups
- Near-duplicate pairs detected (≥`90%` char similarity within intent+lang): `35` pairs
- Rows with `near_duplicate_pair_count > 0` in raw metadata: `27`

## Distributions
- **Languages:** `{'EN': 229, 'HI': 231, 'HINGLISH': 231}`
- **Strata (`I01`–`I12` × 3 langs):** `36` strata (min `17`, max `20`)
- **Providers:** `{'CHATGPT': 72, 'CLAUDE': 72, 'DEEPSEEK': 68, 'GEMINI': 142, 'GROK': 131, 'KIMI': 72, 'PERPLEXITY': 134}`

## Caveat
Structural validation does NOT constitute human label approval. Data remains LLM_GENERATED_UNREVIEWED.
