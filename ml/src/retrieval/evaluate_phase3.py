"""Evaluate BM25, Dense (multilingual-e5-small), and Hybrid RRF baselines
using ONLY eligible, validated judgments (`evaluation_eligible == 'TRUE'`)
from `ml/datasets/phase3/qrels_reviewed/qrels_reviewed.csv`.

Excludes quarantined queries (`P3Q-CORR-027-*`, `P3Q-CORR-028-*`).
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from sentence_transformers import SentenceTransformer

from ml.src.retrieval.bm25_retriever import BM25Document, BM25Retriever
from ml.src.retrieval.dense_retriever import DenseRetriever
from ml.src.retrieval.hybrid_fusion import reciprocal_rank_fusion

PHASE3_DIR = Path(__file__).resolve().parents[2] / "datasets" / "phase3"
QRELS_CSV = PHASE3_DIR / "qrels_reviewed" / "qrels_reviewed.csv"
CHUNKS_JSONL = PHASE3_DIR / "development_corpus" / "chunks.jsonl"
EMBEDDING_MODEL_DIR = Path(__file__).resolve().parents[2] / "models" / "embedding" / "multilingual-e5-small"
EMBEDDING_MODEL_METADATA = Path(__file__).resolve().parents[2] / "models" / "embedding" / "model_metadata.json"
OUT_DIR = Path(__file__).resolve().parents[2] / "experiments" / "phase3_eval_2026-12-31"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dcg_at_k(relevances: list[int], k: int) -> float:
    return sum((2**rel - 1) / math.log2(idx + 2) for idx, rel in enumerate(relevances[:k]))


def ndcg_at_k(ranked_chunk_ids: list[str], qrels: dict[str, int], k: int) -> float:
    actual = [qrels.get(cid, 0) for cid in ranked_chunk_ids[:k]]
    ideal = sorted(qrels.values(), reverse=True)[:k]
    idcg = dcg_at_k(ideal, k)
    return dcg_at_k(actual, k) / idcg if idcg > 0 else 0.0


def recall_at_k(ranked_chunk_ids: list[str], qrels: dict[str, int], k: int) -> float:
    relevant = {cid for cid, rel in qrels.items() if rel > 0}
    if not relevant:
        return 0.0
    retrieved_rel = sum(1 for cid in ranked_chunk_ids[:k] if cid in relevant)
    return retrieved_rel / len(relevant)


def mrr_at_k(ranked_chunk_ids: list[str], qrels: dict[str, int], k: int) -> float:
    for idx, cid in enumerate(ranked_chunk_ids[:k], start=1):
        if qrels.get(cid, 0) > 0:
            return 1.0 / idx
    return 0.0


def compute_metrics(
    rankings: dict[str, list[str]],
    qrels_by_query: dict[str, dict[str, int]],
    query_meta: dict[str, dict[str, str]],
) -> dict[str, Any]:
    eligible_qids = [
        qid for qid, qrels in sorted(qrels_by_query.items()) if any(rel > 0 for rel in qrels.values())
    ]

    def _agg(qids: list[str]) -> dict[str, Any]:
        if not qids:
            return {"query_count": 0}
        r5 = sum(recall_at_k(rankings[q], qrels_by_query[q], 5) for q in qids) / len(qids)
        r10 = sum(recall_at_k(rankings[q], qrels_by_query[q], 10) for q in qids) / len(qids)
        mrr10 = sum(mrr_at_k(rankings[q], qrels_by_query[q], 10) for q in qids) / len(qids)
        ndcg10 = sum(ndcg_at_k(rankings[q], qrels_by_query[q], 10) for q in qids) / len(qids)
        return {
            "query_count": len(qids),
            "recall_at_5": round(r5, 4),
            "recall_at_10": round(r10, 4),
            "mrr_at_10": round(mrr10, 4),
            "ndcg_at_10": round(ndcg10, 4),
        }

    by_lang: dict[str, list[str]] = defaultdict(list)
    for qid in eligible_qids:
        by_lang[query_meta[qid]["language"]].append(qid)

    return {
        "overall": _agg(eligible_qids),
        "by_language": {lang: _agg(qids) for lang, qids in sorted(by_lang.items())},
        "queries_with_zero_relevant_excluded": len(qrels_by_query) - len(eligible_qids),
    }


def run_evaluation() -> dict[str, Any]:
    # Read the pinned local model metadata so benchmark outputs identify the
    # exact embedding revision used by the checked-in model artifact.
    model_metadata = json.loads(EMBEDDING_MODEL_METADATA.read_text(encoding="utf-8"))
    dense_model_id = model_metadata.get("model_id")
    dense_model_revision = model_metadata.get("revision")
    if dense_model_id != "intfloat/multilingual-e5-small" or not dense_model_revision:
        raise RuntimeError("Embedding model metadata is missing the expected model ID or revision.")

    # Load chunks
    chunks: list[dict[str, Any]] = []
    with CHUNKS_JSONL.open(encoding="utf-8") as f:
        for line in f:
            if line.strip():
                chunks.append(json.loads(line))

    # Load ONLY eligible, validated qrels
    qrels_by_query: dict[str, dict[str, int]] = defaultdict(dict)
    query_meta: dict[str, dict[str, str]] = {}
    excluded_rows = 0
    excluded_queries: Counter[str] = Counter()
    eligible_doc_ids: set[str] = set()

    with QRELS_CSV.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            if row.get("evaluation_eligible") != "TRUE":
                excluded_rows += 1
                excluded_queries[row.get("quarantine_reason") or "NOT_ELIGIBLE"] += 1
                continue
            qid = row["query_id"]
            cid = row["chunk_id"]
            qrels_by_query[qid][cid] = int(row["relevance_grade"])
            query_meta[qid] = {
                "query_text": row["query_text"],
                "language": row["language"],
            }
            eligible_doc_ids.add(row["document_id"])

    # Build retrievers
    bm25 = BM25Retriever(
        [BM25Document(chunk_id=c["chunk_id"], text=c["text_original"]) for c in chunks]
    )
    st_model = SentenceTransformer(str(EMBEDDING_MODEL_DIR), local_files_only=True)
    chunk_ids = [c["chunk_id"] for c in chunks]
    chunk_embeddings = st_model.encode(
        [f"passage: {c['text_original']}" for c in chunks],
        normalize_embeddings=True,
        show_progress_bar=False,
    )
    dense = DenseRetriever(chunk_ids, chunk_embeddings)

    bm25_rankings: dict[str, list[str]] = {}
    dense_rankings: dict[str, list[str]] = {}
    hybrid_rankings: dict[str, list[str]] = {}

    for qid, meta in sorted(query_meta.items()):
        qtext = meta["query_text"]
        b_res = bm25.search(qtext, top_k=50)
        q_emb = st_model.encode([f"query: {qtext}"], normalize_embeddings=True, show_progress_bar=False)[0]
        d_res = dense.search(q_emb, top_k=50)
        h_res = reciprocal_rank_fusion(b_res, d_res, k=60, top_k=20)

        bm25_rankings[qid] = [cid for cid, _ in b_res[:20]]
        dense_rankings[qid] = [cid for cid, _ in d_res[:20]]
        hybrid_rankings[qid] = [cid for cid, _ in h_res[:20]]

    results = {
        "evaluated_at_utc": datetime.now(timezone.utc).isoformat(),
        "qrels_csv": "ml/datasets/phase3/qrels_reviewed/qrels_reviewed.csv",
        "qrels_csv_sha256": sha256(QRELS_CSV),
        "corpus_chunks_jsonl": "ml/datasets/phase3/development_corpus/chunks.jsonl",
        "corpus_chunks_sha256": sha256(CHUNKS_JSONL),
        "corpus_chunk_count": len(chunks),
        "corpus_document_count": len({c.get("document_id") for c in chunks}),
        "dense_model_id": dense_model_id,
        "dense_model_revision": dense_model_revision,
        "dense_model_path": "ml/models/embedding/multilingual-e5-small",
        "dense_model_metadata": "ml/models/embedding/model_metadata.json",
        "retrieval_parameters": {
            "bm25_top_k": 50,
            "dense_top_k": 50,
            "rrf_k": 60,
            "final_top_k": 20,
            "dense_query_prefix": "query: ",
            "dense_passage_prefix": "passage: ",
            "normalize_embeddings": True,
        },
        "eligible_query_count": len(query_meta),
        "excluded_pair_count": excluded_rows,
        "excluded_reasons": dict(excluded_queries),
        "systems": {
            "bm25": compute_metrics(bm25_rankings, qrels_by_query, query_meta),
            "dense_e5_small": compute_metrics(dense_rankings, qrels_by_query, query_meta),
            "hybrid_rrf_k60": compute_metrics(hybrid_rankings, qrels_by_query, query_meta),
        },
    }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "metrics.json").write_text(json.dumps(results, indent=2), encoding="utf-8")

    lines = [
        "# Shakti ML Phase 3 — Retrieval Benchmark Evaluation",
        "",
        f"- **Evaluated (UTC):** `{results['evaluated_at_utc']}`",
        f"- **Qrels:** `{results['qrels_csv']}` (SHA-256: `{results['qrels_csv_sha256'][:16]}...`)",
        f"- **Corpus:** `{results['corpus_chunks_jsonl']}` (`{results['corpus_chunk_count']}` chunks, `{results['corpus_document_count']}` documents)",
        f"- **Dense Model:** `{results['dense_model_id']}` (`{results['dense_model_path']}`)",
        f"- **Dense Model Revision:** `{results['dense_model_revision']}`",
        f"- **Dense Model Metadata:** `{results['dense_model_metadata']}`",
        f"- **Retrieval Parameters:** `bm25_top_k={results['retrieval_parameters']['bm25_top_k']}`, `dense_top_k={results['retrieval_parameters']['dense_top_k']}`, `rrf_k={results['retrieval_parameters']['rrf_k']}`, `final_top_k={results['retrieval_parameters']['final_top_k']}`, `normalize_embeddings={results['retrieval_parameters']['normalize_embeddings']}`",
        f"- **Eligible Queries:** `{results['eligible_query_count']}` | **Excluded Pairs:** `{results['excluded_pair_count']}` (`{results['excluded_reasons']}`)",
        "",
        "## Overall Metrics (Eligible Queries with >=1 Relevant Chunk)",
        "",
        "| System | Queries | Recall@5 | Recall@10 | MRR@10 | nDCG@10 |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for name, m in results["systems"].items():
        ov = m["overall"]
        lines.append(
            f"| `{name}` | {ov['query_count']} | {ov['recall_at_5']:.4f} | {ov['recall_at_10']:.4f} | {ov['mrr_at_10']:.4f} | {ov['ndcg_at_10']:.4f} |"
        )
    lines += ["", "## By Language", ""]
    for name, m in results["systems"].items():
        lines.append(f"### `{name}`")
        lines.append("| Language | Queries | Recall@5 | Recall@10 | MRR@10 | nDCG@10 |")
        lines.append("|---|---:|---:|---:|---:|---:|")
        for lg, lm in m["by_language"].items():
            lines.append(
                f"| `{lg}` | {lm['query_count']} | {lm['recall_at_5']:.4f} | {lm['recall_at_10']:.4f} | {lm['mrr_at_10']:.4f} | {lm['ndcg_at_10']:.4f} |"
            )
        lines.append("")
    (OUT_DIR / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    return results


if __name__ == "__main__":
    res = run_evaluation()
    for name, m in res["systems"].items():
        ov = m["overall"]
        print(f"{name:15s} | q={ov['query_count']} R@5={ov['recall_at_5']:.4f} R@10={ov['recall_at_10']:.4f} MRR@10={ov['mrr_at_10']:.4f} nDCG@10={ov['ndcg_at_10']:.4f}")
