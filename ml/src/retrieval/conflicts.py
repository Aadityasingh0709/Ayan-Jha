"""Deterministic conflict detection across eligible authoritative retrieval results.

Only declares a conflict when two distinct sources address a compatible:
- claim subject
- geographic scope (jurisdiction)
- validity period (overlapping valid_from / valid_until)
- audience (when specified on both)
and assert different structured claim values.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from ml.src.retrieval.schemas import ConflictRecord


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


def _periods_overlap(a: dict[str, Any], b: dict[str, Any]) -> bool:
    a_start = _parse_dt(a.get("valid_from")) or datetime.min.replace(tzinfo=timezone.utc)
    a_end = _parse_dt(a.get("valid_until")) or datetime.max.replace(tzinfo=timezone.utc)
    b_start = _parse_dt(b.get("valid_from")) or datetime.min.replace(tzinfo=timezone.utc)
    b_end = _parse_dt(b.get("valid_until")) or datetime.max.replace(tzinfo=timezone.utc)
    return a_start <= b_end and b_start <= a_end


def _audiences_compatible(a_aud: str | None, b_aud: str | None) -> bool:
    sa = (a_aud or "").strip().upper()
    sb = (b_aud or "").strip().upper()
    if not sa or not sb or sa == "GENERAL" or sb == "GENERAL":
        return True
    return sa == sb


def _extract_claims(doc: dict[str, Any]) -> list[dict[str, Any]]:
    claims = doc.get("structured_claims")
    if isinstance(claims, list):
        return [c for c in claims if isinstance(c, dict) and c.get("subject") and c.get("value") is not None]
    single = doc.get("structured_claim")
    if isinstance(single, dict) and single.get("subject") and single.get("value") is not None:
        return [single]
    return []


def detect_conflicts(results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Detect structured conflicts among eligible results without silent winner-picking."""
    entries: list[tuple[dict[str, Any], dict[str, Any]]] = []
    for doc in results:
        for claim in _extract_claims(doc):
            entries.append((doc, claim))

    conflicts: list[dict[str, Any]] = []
    seen_pairs: set[tuple[str, str, str]] = set()

    for i in range(len(entries)):
        doc_a, cl_a = entries[i]
        for j in range(i + 1, len(entries)):
            doc_b, cl_b = entries[j]
            src_a = str(doc_a.get("source_id") or "").strip().upper()
            src_b = str(doc_b.get("source_id") or "").strip().upper()
            if not src_a or not src_b or src_a == src_b:
                continue

            subj_a = str(cl_a["subject"]).strip().lower()
            subj_b = str(cl_b["subject"]).strip().lower()
            if subj_a != subj_b:
                continue

            jur_a = str(doc_a.get("jurisdiction") or "").strip().upper()
            jur_b = str(doc_b.get("jurisdiction") or "").strip().upper()
            if not jur_a or not jur_b or jur_a != jur_b:
                continue

            reg_a = str(doc_a.get("jurisdiction_region") or doc_a.get("region") or "").strip().upper()
            reg_b = str(doc_b.get("jurisdiction_region") or doc_b.get("region") or "").strip().upper()
            if reg_a and reg_b and reg_a not in {"ALL", "NATIONAL"} and reg_b not in {"ALL", "NATIONAL"} and reg_a != reg_b:
                continue

            if not _periods_overlap(
                {"valid_from": cl_a.get("valid_from") or doc_a.get("valid_from"), "valid_until": cl_a.get("valid_until") or doc_a.get("valid_until")},
                {"valid_from": cl_b.get("valid_from") or doc_b.get("valid_from"), "valid_until": cl_b.get("valid_until") or doc_b.get("valid_until")},
            ):
                continue

            aud_a = cl_a.get("audience") or doc_a.get("audience")
            aud_b = cl_b.get("audience") or doc_b.get("audience")
            if not _audiences_compatible(aud_a, aud_b):
                continue

            val_a = str(cl_a["value"]).strip().lower()
            val_b = str(cl_b["value"]).strip().lower()
            if val_a == val_b:
                continue

            pair_key = (subj_a, min(str(doc_a.get("chunk_id")), str(doc_b.get("chunk_id"))), max(str(doc_a.get("chunk_id")), str(doc_b.get("chunk_id"))))
            if pair_key in seen_pairs:
                continue
            seen_pairs.add(pair_key)

            def _cite(d: dict[str, Any], c: dict[str, Any]) -> dict[str, Any]:
                return {
                    "document_id": d.get("document_id"),
                    "chunk_id": d.get("chunk_id"),
                    "source_id": d.get("source_id"),
                    "publisher_name": d.get("publisher_name"),
                    "canonical_url": d.get("canonical_url"),
                    "authority_tier": d.get("authority_tier"),
                    "jurisdiction": d.get("jurisdiction"),
                    "claim_value": c.get("value"),
                    "unit": c.get("unit"),
                    "published_at": d.get("published_at"),
                    "valid_from": c.get("valid_from") or d.get("valid_from"),
                    "valid_until": c.get("valid_until") or d.get("valid_until"),
                }

            rec = ConflictRecord(
                claim_subject=subj_a,
                jurisdiction=jur_a,
                validity_period={
                    "valid_from": cl_a.get("valid_from") or doc_a.get("valid_from"),
                    "valid_until": cl_a.get("valid_until") or doc_a.get("valid_until"),
                },
                audience=aud_a or aud_b,
                conflicting_sources=[_cite(doc_a, cl_a), _cite(doc_b, cl_b)],
                explanation=(
                    f"Authoritative sources disagree on '{subj_a}' for jurisdiction '{jur_a}' "
                    f"({cl_a.get('value')} vs {cl_b.get('value')})."
                ),
            )
            conflicts.append(rec.to_dict())

    return conflicts
