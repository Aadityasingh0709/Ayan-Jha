# Shakti ML Phase 3 — Retrieval Benchmark Evaluation

- **Evaluated (UTC):** `2026-12-31T13:19:14.124560+00:00`
- **Qrels:** `ml/datasets/phase3/qrels_reviewed/qrels_reviewed.csv` (SHA-256: `cfb37be380bc3a9b...`)
- **Corpus:** `ml/datasets/phase3/development_corpus/chunks.jsonl` (SHA-256: `48890e7bff734572...`, `88` chunks, `7` documents)
- **Dense Model:** `intfloat/multilingual-e5-small` (`ml/models/embedding/multilingual-e5-small`)
- **Dense Model Revision:** `614241f622f53c4eeff9890bdc4f31cfecc418b3`
- **Dense Model Metadata:** `ml/models/embedding/model_metadata.json`
- **Retrieval Parameters:** `bm25_top_k=50`, `dense_top_k=50`, `rrf_k=60`, `final_top_k=20`, `normalize_embeddings=True`
- **Eligible Queries:** `81` | **Excluded Pairs:** `80` (`{'INVALID_FRAGMENTARY_QUERY': 37, 'QUERY_INTERPRETATION_REVIEW': 43}`)

## Overall Metrics (Eligible Queries with >=1 Relevant Chunk)

| System | Queries | Recall@5 | Recall@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|---:|
| `bm25` | 81 | 0.2400 | 0.4515 | 0.6481 | 0.4651 |
| `dense_e5_small` | 81 | 0.4380 | 0.8035 | 0.9753 | 0.7753 |
| `hybrid_rrf_k60` | 81 | 0.4336 | 0.8019 | 0.9877 | 0.7950 |

## By Language

### `bm25`
| Language | Queries | Recall@5 | Recall@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|---:|
| `EN` | 27 | 0.3468 | 0.6624 | 0.9815 | 0.6803 |
| `HI` | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| `HINGLISH` | 27 | 0.3732 | 0.6920 | 0.9630 | 0.7148 |

### `dense_e5_small`
| Language | Queries | Recall@5 | Recall@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|---:|
| `EN` | 27 | 0.3806 | 0.7016 | 0.9815 | 0.7702 |
| `HI` | 27 | 0.5416 | 1.0000 | 0.9815 | 0.8173 |
| `HINGLISH` | 27 | 0.3918 | 0.7087 | 0.9630 | 0.7384 |

### `hybrid_rrf_k60`
| Language | Queries | Recall@5 | Recall@10 | MRR@10 | nDCG@10 |
|---|---:|---:|---:|---:|---:|
| `EN` | 27 | 0.3666 | 0.6964 | 1.0000 | 0.7861 |
| `HI` | 27 | 0.5416 | 1.0000 | 0.9815 | 0.8173 |
| `HINGLISH` | 27 | 0.3926 | 0.7092 | 0.9815 | 0.7816 |
