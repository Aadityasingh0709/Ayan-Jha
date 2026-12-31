"""Phase 3 end-to-end integration tests (ingestion -> chunking -> indexing -> retrieval -> RRF)."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from ml.src.retrieval.bm25_retriever import BM25Document, BM25Retriever
from ml.src.retrieval.chunking import chunk_text
from ml.src.retrieval.dense_retriever import DenseRetriever
from ml.src.retrieval.freshness import freshness_status
from ml.src.retrieval.ingestion import build_document_record
from ml.src.retrieval.query_builder import build_query
from ml.src.retrieval.retriever import HybridRetriever


def test_end_to_end_ingestion_chunking_to_hybrid_retrieval() -> None:
    # 1. Ingestion (official authority + approved rights, strips scripts/images)
    source = {
        "source_id": "SRC_CDC_TEST_01",
        "canonical_url": "https://wwwnc.cdc.gov/travel/yellowbook/heat",
        "publisher_name": "US CDC",
        "authority_tier": "NATIONAL_PUBLIC_HEALTH",
        "publication_date": "2026-04-23",
        "licence": "PUBLIC_DOMAIN_US_GOV",
        "attribution": "US CDC Yellow Book",
    }
    doc = build_document_record(
        source=source,
        html="<html><body><script>bad()</script><p>Drink plenty of water and rest in shade during extreme heat.</p></body></html>",
        retrieved_at="2026-12-31T00:00:00+00:00",
    )
    assert "drink plenty of water" in doc["text_original"]
    assert "bad()" not in doc["text_original"]
    assert doc["rights_status"] == "APPROVED_TEXT_ONLY_WITH_ATTRIBUTION"

    # 2. Chunking preserves provenance
    chunks = chunk_text(doc, target_tokens=20, overlap_tokens=5)
    assert len(chunks) >= 1
    assert chunks[0]["document_id"] == doc["document_id"]
    assert chunks[0]["jurisdiction"] == "US"

    # 3. Query construction -> BM25 + Dense + RRF
    q, filters = build_query(
        "heat precautions",
        intent_prediction={"predicted_intent_id": "I08", "predicted_intent_label": "SAFETY_INFORMATION"},
        entities=[{"semantic_role": "WEATHER_QUERY_LOCATION", "normalized_value": "Kolkata"}],
    )
    assert "kolkata" in q.lower()
    assert filters["intent_id"] == "I08"

    dense = DenseRetriever([c["chunk_id"] for c in chunks], np.ones((len(chunks), 4), dtype=np.float64))
    hybrid = HybridRetriever(chunks, dense, lambda _q: np.ones(4, dtype=np.float64))
    res = hybrid.search(q, top_k=5)
    assert len(res) >= 1
    assert res[0]["retrieval_method"] == "HYBRID_RRF"


def test_freshness_and_no_answer_behavior() -> None:
    bm25 = BM25Retriever([BM25Document(chunk_id="c1", text="heatwave safety guidelines")])
    empty_res = bm25.search("xyzzy_nonexistent_token_12345", top_k=5)
    assert empty_res == [] or all(score == 0.0 for _, score in empty_res)

    fresh = freshness_status({"next_review_at": "2027-01-31T00:00:00+00:00"})
    assert fresh in {"FRESH", "STALE", "EXPIRED", "UNKNOWN"} or isinstance(fresh, dict)


def test_benchmark_metadata_and_embedding_revision_recorded() -> None:
    meta_path = Path("ml/models/embedding/model_metadata.json")
    bench_path = Path("ml/experiments/phase3_eval_2026-12-31/metrics.json")
    assert meta_path.exists() and bench_path.exists()

    emb_meta = json.loads(meta_path.read_text(encoding="utf-8"))
    bench = json.loads(bench_path.read_text(encoding="utf-8"))
    assert emb_meta["model_id"] == "intfloat/multilingual-e5-small"
    assert emb_meta["revision"] == "614241f622f53c4eeff9890bdc4f31cfecc418b3"
    assert bench["dense_model_revision"] == emb_meta["revision"]
    assert bench["corpus_chunks_jsonl"] == "ml/datasets/phase3/development_corpus/chunks.jsonl"
    assert bench["retrieval_parameters"]["rrf_k"] == 60
