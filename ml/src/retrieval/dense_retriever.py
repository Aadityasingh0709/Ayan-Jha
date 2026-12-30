"""Local exact dense retrieval adapter."""

from __future__ import annotations

from typing import Protocol

import numpy as np


class DenseEmbedder(Protocol):
    def encode(self, texts: list[str]) -> np.ndarray: ...


class DenseRetriever:
    def __init__(self, chunk_ids: list[str], embeddings: np.ndarray) -> None:
        if len(chunk_ids) != len(embeddings):
            raise ValueError("chunk_ids and embeddings must have equal lengths")
        matrix = np.asarray(embeddings, dtype=np.float64)
        norms = np.linalg.norm(matrix, axis=1, keepdims=True)
        self.chunk_ids = chunk_ids
        self.embeddings = np.divide(matrix, norms, out=np.zeros_like(matrix), where=norms != 0)

    def search(self, query_embedding: np.ndarray, top_k: int = 10) -> list[tuple[str, float]]:
        query = np.asarray(query_embedding, dtype=np.float64)
        norm = float(np.linalg.norm(query))
        if norm == 0:
            return []
        scores = self.embeddings @ (query / norm)
        indices = np.argsort(-scores, kind="stable")[:top_k]
        return [(self.chunk_ids[int(index)], float(scores[int(index)])) for index in indices]
