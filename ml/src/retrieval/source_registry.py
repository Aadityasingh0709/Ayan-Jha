"""Source registry status and eligibility policy."""

from __future__ import annotations

from typing import Any

SOURCE_STATUSES = {
    "DISCOVERED",
    "AUTHORITY_VERIFIED",
    "RIGHTS_PENDING",
    "APPROVED_FOR_INGESTION",
    "INGESTED",
    "SUSPENDED",
    "REJECTED",
}

REUSE_STATUSES = {
    "PENDING",
    "APPROVED",
    "RESTRICTED",
    "REJECTED",
    "APPROVED_TEXT_ONLY_WITH_ATTRIBUTION",
}


ALLOWED_INGESTION_REUSE_STATUSES = {
    "APPROVED",
    "APPROVED_TEXT_ONLY_WITH_ATTRIBUTION",
}


def validate_source(source: dict[str, Any]) -> list[str]:
    errors = []
    required = [
        "source_id",
        "publisher_name",
        "authority_tier",
        "jurisdiction_country_codes",
        "content_domain",
        "canonical_url",
        "licence_or_terms_url",
        "reuse_permission_status",
        "ingestion_status",
        "document_class",
    ]
    for field in required:
        if field not in source or source[field] in (None, ""):
            errors.append(f"MISSING_{field}")
    if source.get("ingestion_status") not in SOURCE_STATUSES:
        errors.append("INVALID_INGESTION_STATUS")
    if source.get("reuse_permission_status") not in REUSE_STATUSES:
        errors.append("INVALID_REUSE_PERMISSION_STATUS")
    if source.get("reuse_permission_status") not in ALLOWED_INGESTION_REUSE_STATUSES:
        errors.append("INGESTION_REQUIRES_APPROVED_RIGHTS")
    if source.get("ingestion_status") == "APPROVED_FOR_INGESTION":
        if source.get("reuse_permission_status") not in ALLOWED_INGESTION_REUSE_STATUSES:
            errors.append("APPROVED_SOURCE_WITHOUT_APPROVED_RIGHTS")
    return errors


def eligible_for_ingestion(source: dict[str, Any]) -> bool:
    return (
        source.get("ingestion_status") == "APPROVED_FOR_INGESTION"
        and source.get("reuse_permission_status") in ALLOWED_INGESTION_REUSE_STATUSES
        and not validate_source(source)
    )
