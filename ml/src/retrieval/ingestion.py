"""Controlled text-only CDC HTML ingestion."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests
from bs4 import BeautifulSoup

from ml.src.retrieval.freshness import freshness_status
from ml.src.retrieval.source_registry import eligible_for_ingestion, validate_source
from ml.src.retrieval.normalization import normalize_text

USER_AGENT = "ShaktiML-Phase3-Development/1.0"


def fetch_html(url: str, timeout: int = 30) -> str:
    response = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=timeout)
    response.raise_for_status()
    response.encoding = response.encoding or "utf-8"
    return response.text


def extract_html_text(html: str) -> dict[str, str]:
    soup = BeautifulSoup(html, "html.parser")
    for element in soup(["script", "style", "nav", "header", "footer", "aside", "svg"]):
        element.decompose()
    title = normalize_text(soup.title.get_text(" ", strip=True) if soup.title else "")
    main = (
        soup.select_one("div.cdc-dfe-body__center")
        or soup.select_one("div.cdc-dfe-body")
        or soup.find("article")
        or soup.find("main")
        or soup.find("body")
    )
    text = normalize_text(main.get_text("\n", strip=True) if main else "")
    return {"title": title, "text": text}


def build_document_record(
    source: dict[str, Any],
    html: str,
    retrieved_at: str,
) -> dict[str, Any]:
    extracted = extract_html_text(html)
    content_hash = hashlib.sha256(extracted["text"].encode("utf-8")).hexdigest()
    document_id = hashlib.sha256(
        f"{source['canonical_url']}:{content_hash}".encode("utf-8")
    ).hexdigest()
    jurisdiction_codes = source.get("jurisdiction_country_codes") or []
    jurisdiction = str(source.get("jurisdiction") or (jurisdiction_codes[0] if jurisdiction_codes else "")).strip().upper()
    rights_status = str(source.get("reuse_permission_status") or source.get("rights_status") or "PENDING").strip().upper()
    validity_status = str(source.get("validity_status") or "CURRENT").strip().upper()
    record = {
        "document_id": document_id,
        "source_id": source["source_id"],
        "document_version": source.get("document_version") or "2026-04-23",
        "content_hash": content_hash,
        "canonical_url": source["canonical_url"],
        "source_title": extracted["title"] or source.get("source_title") or source["canonical_url"].rstrip("/").split("/")[-1],
        "publisher_name": source["publisher_name"],
        "authority_tier": source["authority_tier"],
        "jurisdiction": jurisdiction,
        "jurisdiction_country_codes": list(jurisdiction_codes) if jurisdiction_codes else ([jurisdiction] if jurisdiction else []),
        "jurisdiction_region": source.get("jurisdiction_region", ""),
        "language_original": source.get("source_language", "EN"),
        "published_at": source.get("publication_date") or source.get("published_at"),
        "updated_at": source.get("updated_at"),
        "retrieved_at": retrieved_at,
        "valid_from": source.get("valid_from"),
        "valid_until": source.get("valid_until"),
        "next_review_at": source.get("next_review_at"),
        "review_interval_days": source.get("review_interval_days"),
        "validity_status": validity_status,
        "rights_status": rights_status,
        "licence": source.get("licence") or source.get("licence_or_terms_url"),
        "attribution": source.get("attribution"),
        "disclaimer": source.get("disclaimer"),
        "text_original": extracted["text"],
        "document_class": source.get("document_class", "DEVELOPMENT_CORPUS_US_CDC_ONLY"),
    }
    record["freshness_status"] = freshness_status(record)
    return record


def ingest_sources(
    sources: list[dict[str, Any]],
    output_dir: Path,
    html_dir: Path | None = None,
) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    retrieved_at = datetime.now(timezone.utc).isoformat()
    documents = []
    seen_hashes: set[str] = set()
    duplicates = []
    excluded_sources = []
    for source in sources:
        if not eligible_for_ingestion(source):
            reasons = validate_source(source)
            ing_status = str(source.get("ingestion_status") or "MISSING").strip().upper()
            if ing_status != "APPROVED_FOR_INGESTION":
                reasons.append(f"INGESTION_STATUS_{ing_status}")
            excluded_sources.append(
                {
                    "source_id": source.get("source_id"),
                    "canonical_url": source.get("canonical_url"),
                    "ingestion_status": source.get("ingestion_status"),
                    "reuse_permission_status": source.get("reuse_permission_status"),
                    "exclusion_reasons": sorted(set(reasons)),
                }
            )
            continue
        if html_dir is not None:
            file_name = source["canonical_url"].rstrip("/").split("/")[-1]
            html_path = html_dir / file_name
            if not html_path.exists():
                raise FileNotFoundError(f"Approved source HTML capture missing: {html_path}")
            html = html_path.read_text(encoding="utf-8")
        else:
            html = fetch_html(source["canonical_url"])
        document = build_document_record(source, html, retrieved_at)
        if document["content_hash"] in seen_hashes:
            duplicates.append(document["document_id"])
            continue
        seen_hashes.add(document["content_hash"])
        documents.append(document)

    manifest = {
        "corpus_label": "DEVELOPMENT_CORPUS_US_CDC_ONLY",
        "retrieved_at": retrieved_at,
        "document_count": len(documents),
        "duplicate_document_count": len(duplicates),
        "excluded_source_count": len(excluded_sources),
        "excluded_sources": excluded_sources,
        "documents": [
            {
                "document_id": document["document_id"],
                "source_id": document["source_id"],
                "canonical_url": document["canonical_url"],
                "content_hash": document["content_hash"],
                "source_title": document["source_title"],
                "publisher_name": document["publisher_name"],
                "jurisdiction": document["jurisdiction"],
                "retrieved_at": document["retrieved_at"],
                "rights_status": document["rights_status"],
            }
            for document in documents
        ],
    }
    manifest_bytes = json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2).encode("utf-8")
    manifest["manifest_sha256"] = hashlib.sha256(manifest_bytes).hexdigest()
    manifest_path = output_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2), encoding="utf-8")
    corpus_path = output_dir / "documents.jsonl"
    with corpus_path.open("w", encoding="utf-8") as handle:
        for document in documents:
            handle.write(json.dumps(document, ensure_ascii=False, sort_keys=True) + "\n")
    return manifest
