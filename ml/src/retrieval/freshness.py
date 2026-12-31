"""Deterministic freshness and validity eligibility checks."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

EXPIRED_VALIDITY_STATUSES = {"EXPIRED", "REVOKED", "SUPERSEDED", "CANCELLED", "NOT_YET_VALID"}
EVERGREEN_CLASSES = {"EVERGREEN", "DEVELOPMENT_CORPUS_US_CDC_ONLY"}


def _parse_dt(value: Any) -> datetime | None:
    if value is None or str(value).strip() == "":
        return None
    try:
        dt = datetime.fromisoformat(str(value).strip().replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except ValueError:
        return None


def freshness_status(
    document: dict[str, Any],
    now: datetime | None = None,
    *,
    time_sensitive: bool = False,
    evergreen_max_age_days: int = 365,
) -> str:
    """Evaluate document freshness & validity using an injectable clock (`now`).

    Returns one of: 'FRESH', 'STALE', 'EXPIRED', 'UNKNOWN'.
    Note: `retrieved_at` alone never proves the original content is current.
    """
    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None:
        current = current.replace(tzinfo=timezone.utc)

    # 1. Explicit invalid/expired status
    val_status = str(document.get("validity_status") or "").strip().upper()
    if val_status in EXPIRED_VALIDITY_STATUSES:
        return "EXPIRED"

    # 2. valid_until check (expired if past; UNKNOWN if malformed)
    raw_valid_until = document.get("valid_until")
    if raw_valid_until not in (None, ""):
        valid_until = _parse_dt(raw_valid_until)
        if valid_until is None:
            return "UNKNOWN"
        if current > valid_until:
            return "EXPIRED"

    # 3. valid_from check (not yet valid -> rejected as EXPIRED; UNKNOWN if malformed)
    raw_valid_from = document.get("valid_from")
    if raw_valid_from not in (None, ""):
        valid_from = _parse_dt(raw_valid_from)
        if valid_from is None:
            return "UNKNOWN"
        if current < valid_from:
            return "EXPIRED"

    # 4. Explicit next_review_at deadline
    raw_next_review = document.get("next_review_at")
    if raw_next_review not in (None, ""):
        next_review = _parse_dt(raw_next_review)
        if next_review is None:
            return "UNKNOWN"
        return "STALE" if current > next_review else "FRESH"

    # 5. review_interval_days + (updated_at or published_at)
    raw_interval = document.get("review_interval_days")
    anchor_raw = document.get("updated_at") or document.get("published_at")
    if raw_interval not in (None, "") and anchor_raw not in (None, ""):
        anchor = _parse_dt(anchor_raw)
        if anchor is None:
            return "UNKNOWN"
        try:
            days = int(raw_interval)
        except (TypeError, ValueError):
            return "UNKNOWN"
        return "STALE" if current > (anchor + timedelta(days=days)) else "FRESH"

    # 6. Evergreen fallback policy (only when not time_sensitive and valid anchor exists)
    doc_class = str(document.get("document_class") or "").strip().upper()
    if not time_sensitive and doc_class in EVERGREEN_CLASSES and anchor_raw not in (None, ""):
        anchor = _parse_dt(anchor_raw)
        if anchor is None:
            return "UNKNOWN"
        return "STALE" if current > (anchor + timedelta(days=evergreen_max_age_days)) else "FRESH"

    # 7. Missing dates -> UNKNOWN (never auto-FRESH; retrieved_at alone is insufficient)
    return "UNKNOWN"
