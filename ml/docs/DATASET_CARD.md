# Dataset Card — Shakti Phase 1 Candidate Intent Corpus

- **File:** `ml/datasets/raw/shakti_phase1_llm_candidates_2026-12-29.csv`
- **SHA-256:** `80D55D12640FCFF74F27C36603A0E35CB6EA6D3A3C84AE66E0E08A86A5CC245E`
- **Rows / Columns:** `691` rows × `29` columns
- **Languages:** `EN` (`229`), `HI` (`231`), `HINGLISH` (`231`)
- **Intents:** 12 canonical intents (`I01`–`I12`, 36 strata, min `17`, max `20`)
- **Providers:** `CHATGPT` (`72`), `CLAUDE` (`72`), `DEEPSEEK` (`68`), `GEMINI` (`142`), `GROK` (`131`), `KIMI` (`72`), `PERPLEXITY` (`134`)
- **Source Type / Status:** `LLM_GENERATED_UNREVIEWED`, `NEEDS_ADJUDICATION`, `CANDIDATE_ONLY_NOT_APPROVED`, `human_review_decision = PENDING`

## Known Limitations
- Synthetic LLM-generated candidate corpus — **not** real-user queries or natural class prevalence.
- `10` groups of identical target text appear across different contexts (primarily `I09`/`I10`).
- `35` near-duplicate pairs detected (`>= 90%` char similarity within intent + language); raw metadata flagged `27` unique rows.
- All rows still require human adjudication before promoting to an approved training dataset.
