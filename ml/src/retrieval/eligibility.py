"""Centralized runtime eligibility policy for rights, jurisdiction, and freshness."""

from __future__ import annotations

from typing import Any

from ml.src.retrieval.freshness import freshness_status
from ml.src.retrieval.schemas import (
    RetrievalContext,
    RetrievalOperation,
    RetrievalReasonCode,
)

SUPPORTED_OPERATIONS = {op.value for op in RetrievalOperation}


def check_rights_eligibility(
    document: dict[str, Any],
    operation: str = RetrievalOperation.TEXT_RETRIEVAL_WITH_ATTRIBUTION.value,
) -> tuple[bool, str | None, str]:
    """Enforce operation-specific rights checks; unknown/pending/rejected fail closed."""
    if operation not in SUPPORTED_OPERATIONS:
        return False, RetrievalReasonCode.RIGHTS_RESTRICTION.value, f"Unsupported operation: {operation}"

    rights = str(document.get("rights_status") or document.get("reuse_permission_status") or "").strip().upper()
    if rights == "APPROVED":
        raw_ops = document.get("allowed_operations")
        if raw_ops is None:
            raw_ops = document.get("permitted_operations")
        if not isinstance(raw_ops, (list, tuple, set)):
            return (
                False,
                RetrievalReasonCode.RIGHTS_RESTRICTION.value,
                f"APPROVED record lacks explicit allowed_operations for {operation}",
            )
        allowed_ops = {str(op or "").strip().upper() for op in raw_ops if str(op or "").strip()}
        if operation not in allowed_ops:
            return (
                False,
                RetrievalReasonCode.RIGHTS_RESTRICTION.value,
                f"Operation {operation} not in explicit allowed_operations",
            )
        if operation == RetrievalOperation.TEXT_RETRIEVAL_WITH_ATTRIBUTION.value:
            has_attribution = bool(
                str(document.get("attribution") or "").strip()
                or str(document.get("publisher_name") or "").strip()
            )
            if not has_attribution:
                return (
                    False,
                    RetrievalReasonCode.RIGHTS_RESTRICTION.value,
                    "TEXT_RETRIEVAL_WITH_ATTRIBUTION requires attribution metadata",
                )
        return True, None, "APPROVED"

    if rights == "APPROVED_TEXT_ONLY_WITH_ATTRIBUTION":
        if operation == RetrievalOperation.TEXT_RETRIEVAL_WITH_ATTRIBUTION.value:
            has_attribution = bool(
                str(document.get("attribution") or "").strip()
                or str(document.get("publisher_name") or "").strip()
            )
            if not has_attribution:
                return (
                    False,
                    RetrievalReasonCode.RIGHTS_RESTRICTION.value,
                    "APPROVED_TEXT_ONLY_WITH_ATTRIBUTION requires attribution metadata",
                )
            return True, None, "APPROVED_TEXT_ONLY_WITH_ATTRIBUTION"
        return (
            False,
            RetrievalReasonCode.RIGHTS_RESTRICTION.value,
            f"Operation {operation} not permitted under APPROVED_TEXT_ONLY_WITH_ATTRIBUTION",
        )

    if rights in {"RESTRICTED", "PENDING", "REJECTED"}:
        return False, RetrievalReasonCode.RIGHTS_RESTRICTION.value, f"Rights status is {rights}"

    return False, RetrievalReasonCode.RIGHTS_RESTRICTION.value, f"Unknown or missing rights status: {rights or 'EMPTY'}"


def _doc_country_codes(document: dict[str, Any]) -> set[str]:
    codes: set[str] = set()
    raw_list = document.get("jurisdiction_country_codes")
    if isinstance(raw_list, list):
        for c in raw_list:
            s = str(c or "").strip().upper()
            if s:
                codes.add(s)
    raw_single = str(document.get("jurisdiction") or "").strip().upper()
    if raw_single:
        codes.add(raw_single)
    return codes


def check_jurisdiction_eligibility(
    document: dict[str, Any],
    context: RetrievalContext,
) -> tuple[bool, str | None, str]:
    """Check structured jurisdiction compatibility without guessing from raw query text."""
    req_country = str(context.country_code or "").strip().upper()
    if context.requires_jurisdiction_specific_guidance and not req_country:
        return False, RetrievalReasonCode.JURISDICTION_UNRESOLVED.value, "Required country_code is unresolved"

    if not req_country:
        return True, None, "No country restriction requested"

    doc_codes = _doc_country_codes(document)
    if not doc_codes:
        return False, RetrievalReasonCode.NO_ELIGIBLE_SOURCES.value, "Document has no declared jurisdiction"

    if req_country in doc_codes:
        req_region = str(context.region or "").strip().upper()
        doc_region = str(document.get("jurisdiction_region") or "").strip().upper()
        if req_region and doc_region and doc_region not in {"ALL", "NATIONAL", req_region}:
            return (
                False,
                RetrievalReasonCode.NO_ELIGIBLE_SOURCES.value,
                f"Document region {doc_region} does not match requested region {req_region}",
            )
        return True, None, f"Matched jurisdiction {req_country}"

    # Global sources are allowed ONLY when explicitly declared global & verified
    is_explicit_global = (
        "GLOBAL" in doc_codes
        and bool(document.get("global_applicable", False))
        and str(document.get("document_class") or "").strip().upper() != "DEVELOPMENT_CORPUS_US_CDC_ONLY"
    )
    if is_explicit_global:
        return True, None, "Explicitly declared global source"

    return (
        False,
        RetrievalReasonCode.NO_ELIGIBLE_SOURCES.value,
        f"Document jurisdiction {sorted(doc_codes)} incompatible with requested {req_country}",
    )


def check_freshness_eligibility(
    document: dict[str, Any],
    context: RetrievalContext,
) -> tuple[bool, str | None, str]:
    """Evaluate freshness & validity under time-sensitive vs evergreen policy."""
    status = freshness_status(
        document,
        now=context.now,
        time_sensitive=context.time_sensitive,
        evergreen_max_age_days=context.evergreen_max_age_days,
    )
    if status == "EXPIRED":
        return False, RetrievalReasonCode.FRESHNESS_REQUIREMENT_NOT_MET.value, "Document is EXPIRED or not yet valid"
    if status == "FRESH":
        return True, None, "FRESH"
    if status == "STALE":
        if not context.time_sensitive and context.allow_stale_evergreen:
            return True, None, "STALE_EVERGREEN_ALLOWED"
        return False, RetrievalReasonCode.FRESHNESS_REQUIREMENT_NOT_MET.value, "Document is STALE"
    # UNKNOWN
    if context.time_sensitive or context.require_freshness:
        return False, RetrievalReasonCode.FRESHNESS_REQUIREMENT_NOT_MET.value, "Document freshness is UNKNOWN"
    return True, None, "UNKNOWN_ALLOWED_BY_POLICY"


def evaluate_document_eligibility(
    document: dict[str, Any],
    context: RetrievalContext,
) -> tuple[bool, str | None, str, str]:
    """Run rights, jurisdiction, and freshness checks; return (eligible, reason_code, detail, computed_freshness)."""
    ok_rights, r_code, r_detail = check_rights_eligibility(document, operation=context.operation)
    if not ok_rights:
        return False, r_code, r_detail, str(document.get("freshness_status") or "UNKNOWN")

    ok_jur, j_code, j_detail = check_jurisdiction_eligibility(document, context)
    if not ok_jur:
        return False, j_code, j_detail, str(document.get("freshness_status") or "UNKNOWN")

    computed_fresh = freshness_status(
        document,
        now=context.now,
        time_sensitive=context.time_sensitive,
        evergreen_max_age_days=context.evergreen_max_age_days,
    )
    ok_fresh, f_code, f_detail = check_freshness_eligibility(document, context)
    if not ok_fresh:
        return False, f_code, f_detail, computed_fresh

    return True, None, "ELIGIBLE", computed_fresh
