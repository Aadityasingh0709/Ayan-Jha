"""Phase 3 retrieval contracts."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass
class SourceRecord:
    source_id: str
    publisher_name: str
    publisher_type: str
    authority_tier: str
    jurisdiction_country_codes: list[str]
    jurisdiction_region: str
    content_domain: str
    source_title: str
    canonical_url: str
    source_language: str
    published_at: str | None
    updated_at: str | None
    retrieved_at: str | None
    valid_from: str | None
    valid_until: str | None
    licence_or_terms_url: str | None
    reuse_permission_status: str
    ingestion_status: str
    review_interval_days: int | None
    next_review_at: str | None
    content_hash: str | None
    document_class: str


@dataclass
class ChunkRecord:
    document_id: str
    source_id: str
    document_version: str
    content_hash: str
    chunk_id: str
    chunk_index: int
    parent_section: str
    text_original: str
    language_original: str
    translation_language: str | None
    translation_source: str | None
    page_number_or_anchor: str | None
    jurisdiction: str
    domain_tags: list[str]
    published_at: str | None
    updated_at: str | None
    retrieved_at: str
    validity_status: str
    freshness_status: str
    rights_status: str


@dataclass
class RetrievalResult:
    query_id: str
    document_id: str
    chunk_id: str
    rank: int
    bm25_rank: int | None
    dense_rank: int | None
    fusion_score_or_rank: float
    excerpt: str
    canonical_url: str
    source_title: str
    publisher_name: str
    authority_tier: str
    jurisdiction: str
    language_original: str
    published_at: str | None
    updated_at: str | None
    retrieved_at: str
    freshness_status: str
    validity_status: str
    rights_status: str
    retrieval_method: str
    index_version: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
