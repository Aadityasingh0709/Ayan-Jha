"""Deterministic freshness and rights eligibility checks."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


def freshness_status(
    document: dict[str, Any],
    now: datetime | None = None,
) -> str:
    next_review = document.get("next_review_at")
    if not next_review:
        return "UNKNOWN"
    current = now or datetime.now(timezone.utc)
    try:
        expiry = datetime.fromisoformat(str(next_review).replace("Z", "+00:00"))
        if expiry.tzinfo is None:
            expiry = expiry.replace(tzinfo=timezone.utc)
    except ValueError:
        return "UNKNOWN"
    return "STALE" if current > expiry else "FRESH"
