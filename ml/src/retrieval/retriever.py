"""Phase 3 hybrid retrieval facade."""

from __future__ import annotations

from typing import Any

from ml.src.retrieval.bm25_retriever import BM25Document, BM25Retriever
from ml.src.retrieval.dense_retriever import DenseRetriever
from ml.src.retrieval.hybrid_fusion import reciprocal_rank_fusion


class HybridRetriever:
    def __init__(
        self,
        documents: list[dict[str, Any]],
        dense_retriever: DenseRetriever,
        dense_query_embedding: Any,
    ) -> None:
        self.documents = {document["chunk_id"]: document for document in documents}
        self.bm25 = BM25Retriever(
            [BM25Document(chunk_id=document["chunk_id"], text=document["text_original"]) for document in documents]
        )
        self.dense = dense_retriever
        self.dense_query_embedding = dense_query_embedding

    def search(self, query: str, top_k: int = 10) -> list[dict[str, Any]]:
        bm25 = self.bm25.search(query, top_k=max(top_k, 50))
        dense = self.dense.search(self.dense_query_embedding(query), top_k=max(top_k, 50))
        fused = reciprocal_rank_fusion(bm25, dense, top_k=top_k)
        bm25_positions = {chunk_id: rank for rank, (chunk_id, _) in enumerate(bm25, start=1)}
        dense_positions = {chunk_id: rank for rank, (chunk_id, _) in enumerate(dense, start=1)}
        results = []
        for rank, (chunk_id, score) in enumerate(fused, start=1):
            document = dict(self.documents[chunk_id])
            document.update(
                {
                    "rank": rank,
                    "bm25_rank": bm25_positions.get(chunk_id),
                    "dense_rank": dense_positions.get(chunk_id),
                    "fusion_score_or_rank": score,
                    "retrieval_method": "HYBRID_RRF",
                }
            )
            results.append(document)
        return results
