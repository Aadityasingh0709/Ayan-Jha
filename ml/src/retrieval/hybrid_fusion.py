"""Reciprocal Rank Fusion for BM25 and dense rankings."""

from __future__ import annotations


def reciprocal_rank_fusion(
    bm25_ranking: list[tuple[str, float]],
    dense_ranking: list[tuple[str, float]],
    k: int = 60,
    top_k: int = 10,
) -> list[tuple[str, float]]:
    fused: dict[str, float] = {}
    for rank, (chunk_id, _) in enumerate(bm25_ranking, start=1):
        fused[chunk_id] = fused.get(chunk_id, 0.0) + 1.0 / (k + rank)
    for rank, (chunk_id, _) in enumerate(dense_ranking, start=1):
        fused[chunk_id] = fused.get(chunk_id, 0.0) + 1.0 / (k + rank)
    return sorted(fused.items(), key=lambda item: (-item[1], item[0]))[:top_k]
