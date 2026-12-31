"""Small deterministic BM25 implementation without external dependencies."""

from __future__ import annotations

import math
from collections import Counter
from dataclasses import dataclass

from ml.src.retrieval.normalization import tokenize


@dataclass
class BM25Document:
    chunk_id: str
    text: str


class BM25Retriever:
    def __init__(self, documents: list[BM25Document], k1: float = 1.5, b: float = 0.75) -> None:
        self.documents = documents
        self.k1 = k1
        self.b = b
        self.term_frequency: list[Counter[str]] = []
        self.doc_lengths: list[int] = []
        self.document_frequency: Counter[str] = Counter()
        for document in documents:
            terms = tokenize(document.text)
            frequencies = Counter(terms)
            self.term_frequency.append(frequencies)
            self.doc_lengths.append(len(terms))
            self.document_frequency.update(frequencies.keys())
        self.average_length = sum(self.doc_lengths) / max(1, len(documents))
        self.document_count = len(documents)

    def search(
        self,
        query: str,
        top_k: int = 10,
        allowed_chunk_ids: set[str] | None = None,
    ) -> list[tuple[str, float]]:
        query_terms = Counter(tokenize(query))
        scores: list[tuple[str, float]] = []
        for index, document in enumerate(self.documents):
            if allowed_chunk_ids is not None and document.chunk_id not in allowed_chunk_ids:
                continue
            score = 0.0
            length = self.doc_lengths[index]
            for term, query_frequency in query_terms.items():
                frequency = self.term_frequency[index].get(term, 0)
                if frequency == 0:
                    continue
                idf = math.log(
                    1 + (self.document_count - self.document_frequency[term] + 0.5)
                    / (self.document_frequency[term] + 0.5)
                )
                denominator = frequency + self.k1 * (
                    1 - self.b + self.b * length / max(1.0, self.average_length)
                )
                score += query_frequency * idf * frequency * (self.k1 + 1) / denominator
            scores.append((document.chunk_id, score))
        scores.sort(key=lambda item: (-item[1], item[0]))
        return [item for item in scores[:top_k] if item[1] > 0]
