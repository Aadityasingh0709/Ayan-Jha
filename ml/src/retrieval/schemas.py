"""Phase 3 retrieval contracts and typed response schemas."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any


class RetrievalStatus(str, Enum):
    ANSWER_FOUND = "ANSWER_FOUND"
    NO_ANSWER = "NO_ANSWER"
    CONFLICTING_SOURCES = "CONFLICTING_SOURCES"


class RetrievalReasonCode(str, Enum):
    NO_ELIGIBLE_SOURCES = "NO_ELIGIBLE_SOURCES"
    NO_RETRIEVAL_CANDIDATES = "NO_RETRIEVAL_CANDIDATES"
    JURISDICTION_UNRESOLVED = "JURISDICTION_UNRESOLVED"
    BELOW_EVIDENCE_THRESHOLD = "BELOW_EVIDENCE_THRESHOLD"
    FRESHNESS_REQUIREMENT_NOT_MET = "FRESHNESS_REQUIREMENT_NOT_MET"
    RIGHTS_RESTRICTION = "RIGHTS_RESTRICTION"
    AUTHORITATIVE_SOURCES_DISAGREE = "AUTHORITATIVE_SOURCES_DISAGREE"


class RetrievalOperation(str, Enum):
    TEXT_RETRIEVAL_WITH_ATTRIBUTION = "TEXT_RETRIEVAL_WITH_ATTRIBUTION"
    TEXT_RETRIEVAL_NO_ATTRIBUTION = "TEXT_RETRIEVAL_NO_ATTRIBUTION"
    COMMERCIAL_REUSE = "COMMERCIAL_REUSE"
    MEDIA_REDISTRIBUTION = "MEDIA_REDISTRIBUTION"


@dataclass
class RetrievalContext:
    country_code: str | None = None
    region: str | None = None
    destination: str | None = None
    requires_jurisdiction_specific_guidance: bool = False
    operation: str = RetrievalOperation.TEXT_RETRIEVAL_WITH_ATTRIBUTION.value
    require_freshness: bool = True
    allow_stale_evergreen: bool = False
    time_sensitive: bool = False
    evergreen_max_age_days: int = 365
    requested_audience: str | None = None
    now: datetime | None = None


@dataclass
class ExcludedSourceRecord:
    document_id: str | None
    chunk_id: str | None
    source_id: str | None
    reason_code: str
    detail: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ConflictRecord:
    claim_subject: str
    jurisdiction: str
    validity_period: dict[str, str | None]
    audience: str | None
    conflicting_sources: list[dict[str, Any]]
    explanation: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class RetrievalResponse:
    status: str
    results: list[dict[str, Any]] = field(default_factory=list)
    conflicts: list[dict[str, Any]] = field(default_factory=list)
    excluded_sources: list[dict[str, Any]] = field(default_factory=list)
    reason: str | None = None
    diagnostics: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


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
