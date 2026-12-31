"""Phase 3 hybrid retrieval facade with runtime eligibility, NO_ANSWER, and conflict handling."""

from __future__ import annotations

from collections import Counter
from typing import Any

from ml.src.retrieval.bm25_retriever import BM25Document, BM25Retriever
from ml.src.retrieval.conflicts import detect_conflicts
from ml.src.retrieval.dense_retriever import DenseRetriever
from ml.src.retrieval.eligibility import evaluate_document_eligibility
from ml.src.retrieval.hybrid_fusion import reciprocal_rank_fusion
from ml.src.retrieval.schemas import (
    ExcludedSourceRecord,
    RetrievalContext,
    RetrievalReasonCode,
    RetrievalResponse,
    RetrievalStatus,
)


class HybridRetriever:
    def __init__(
        self,
        documents: list[dict[str, Any]],
        dense_retriever: DenseRetriever,
        dense_query_embedding: Any,
    ) -> None:
        self.documents = {document["chunk_id"]: document for document in documents}
        self.bm25 = BM25Retriever(
            [
                BM25Document(chunk_id=document["chunk_id"], text=document["text_original"])
                for document in documents
            ]
        )
        self.dense = dense_retriever
        self.dense_query_embedding = dense_query_embedding

    def search(
        self,
        query: str,
        top_k: int = 10,
        context: RetrievalContext | None = None,
        *,
        min_dense_score: float = 0.25,
    ) -> RetrievalResponse:
        ctx = context or RetrievalContext()

        # 1. Fail closed if jurisdiction-specific official guidance is required but unresolved
        if ctx.requires_jurisdiction_specific_guidance and not (ctx.country_code or "").strip():
            return RetrievalResponse(
                status=RetrievalStatus.NO_ANSWER.value,
                results=[],
                conflicts=[],
                excluded_sources=[],
                reason=RetrievalReasonCode.JURISDICTION_UNRESOLVED.value,
                diagnostics={"eligible_chunk_count": 0, "total_chunk_count": len(self.documents)},
            )

        # 2. Pre-ranking eligibility check across all corpus chunks (never drop after top-k)
        eligible_ids: set[str] = set()
        computed_freshness_by_id: dict[str, str] = {}
        excluded: list[dict[str, Any]] = []
        exclusion_reasons: Counter[str] = Counter()

        for cid, doc in self.documents.items():
            ok, reason_code, detail, comp_fresh = evaluate_document_eligibility(doc, ctx)
            if ok:
                eligible_ids.add(cid)
                computed_freshness_by_id[cid] = comp_fresh
            else:
                rcode = reason_code or RetrievalReasonCode.NO_ELIGIBLE_SOURCES.value
                exclusion_reasons[rcode] += 1
                excluded.append(
                    ExcludedSourceRecord(
                        document_id=doc.get("document_id"),
                        chunk_id=cid,
                        source_id=doc.get("source_id"),
                        reason_code=rcode,
                        detail=detail,
                    ).to_dict()
                )

        if not eligible_ids:
            # Determine dominant exclusion reason
            dominant = (
                exclusion_reasons.most_common(1)[0][0]
                if exclusion_reasons
                else RetrievalReasonCode.NO_ELIGIBLE_SOURCES.value
            )
            return RetrievalResponse(
                status=RetrievalStatus.NO_ANSWER.value,
                results=[],
                conflicts=[],
                excluded_sources=excluded,
                reason=dominant,
                diagnostics={
                    "eligible_chunk_count": 0,
                    "total_chunk_count": len(self.documents),
                    "exclusion_counts": dict(exclusion_reasons),
                },
            )

        # 3. Search ONLY over eligible_ids in both BM25 and Dense before fusion
        pool_k = max(top_k, 50)
        bm25_hits = self.bm25.search(query, top_k=pool_k, allowed_chunk_ids=eligible_ids)
        dense_hits = self.dense.search(
            self.dense_query_embedding(query),
            top_k=pool_k,
            allowed_chunk_ids=eligible_ids,
        )

        # 4. Evidence sufficiency / NO_ANSWER checks (RRF score is NOT a probability;
        # min_dense_score is an uncalibrated conservative development heuristic)
        if not bm25_hits and not dense_hits:
            return RetrievalResponse(
                status=RetrievalStatus.NO_ANSWER.value,
                results=[],
                conflicts=[],
                excluded_sources=excluded,
                reason=RetrievalReasonCode.NO_RETRIEVAL_CANDIDATES.value,
                diagnostics={
                    "eligible_chunk_count": len(eligible_ids),
                    "total_chunk_count": len(self.documents),
                },
            )

        max_dense = max((score for _, score in dense_hits), default=0.0)
        max_bm25 = max((score for _, score in bm25_hits), default=0.0)
        if max_dense < min_dense_score:
            return RetrievalResponse(
                status=RetrievalStatus.NO_ANSWER.value,
                results=[],
                conflicts=[],
                excluded_sources=excluded,
                reason=RetrievalReasonCode.BELOW_EVIDENCE_THRESHOLD.value,
                diagnostics={
                    "eligible_chunk_count": len(eligible_ids),
                    "bm25_hit_count": len(bm25_hits),
                    "max_bm25_score": round(max_bm25, 4),
                    "max_dense_score": round(max_dense, 4),
                    "min_dense_score": min_dense_score,
                },
            )

        # 5. Hybrid RRF fusion over broader eligible candidate pool BEFORE top_k truncation
        pool_fused = reciprocal_rank_fusion(bm25_hits, dense_hits, top_k=pool_k)
        if not pool_fused:
            return RetrievalResponse(
                status=RetrievalStatus.NO_ANSWER.value,
                results=[],
                conflicts=[],
                excluded_sources=excluded,
                reason=RetrievalReasonCode.NO_RETRIEVAL_CANDIDATES.value,
                diagnostics={"eligible_chunk_count": len(eligible_ids)},
            )

        bm25_positions = {chunk_id: rank for rank, (chunk_id, _) in enumerate(bm25_hits, start=1)}
        dense_positions = {chunk_id: rank for rank, (chunk_id, _) in enumerate(dense_hits, start=1)}

        pool_results: list[dict[str, Any]] = []
        for rank, (chunk_id, score) in enumerate(pool_fused, start=1):
            document = dict(self.documents[chunk_id])
            document["freshness_status"] = computed_freshness_by_id.get(
                chunk_id, document.get("freshness_status", "UNKNOWN")
            )
            document.update(
                {
                    "rank": rank,
                    "bm25_rank": bm25_positions.get(chunk_id),
                    "dense_rank": dense_positions.get(chunk_id),
                    "fusion_score_or_rank": score,
                    "retrieval_method": "HYBRID_RRF",
                }
            )
            pool_results.append(document)

        # 6. Structured conflict detection across broader eligible pool (not just top_k)
        conflicts = detect_conflicts(pool_results)
        if conflicts:
            conflict_chunk_ids = {
                src["chunk_id"]
                for conflict in conflicts
                for src in conflict.get("conflicting_sources", [])
                if src.get("chunk_id")
            }
            top_results = pool_results[:top_k]
            top_ids = {r["chunk_id"] for r in top_results}
            extra_conflict_results = [
                r for r in pool_results[top_k:] if r["chunk_id"] in conflict_chunk_ids and r["chunk_id"] not in top_ids
            ]
            return RetrievalResponse(
                status=RetrievalStatus.CONFLICTING_SOURCES.value,
                results=top_results + extra_conflict_results,
                conflicts=conflicts,
                excluded_sources=excluded,
                reason=RetrievalReasonCode.AUTHORITATIVE_SOURCES_DISAGREE.value,
                diagnostics={
                    "eligible_chunk_count": len(eligible_ids),
                    "total_chunk_count": len(self.documents),
                    "pool_candidate_count": len(pool_results),
                    "conflict_count": len(conflicts),
                },
            )

        return RetrievalResponse(
            status=RetrievalStatus.ANSWER_FOUND.value,
            results=pool_results[:top_k],
            conflicts=[],
            excluded_sources=excluded,
            reason=None,
            diagnostics={
                "eligible_chunk_count": len(eligible_ids),
                "total_chunk_count": len(self.documents),
                "bm25_hit_count": len(bm25_hits),
                "dense_hit_count": len(dense_hits),
            },
        )
