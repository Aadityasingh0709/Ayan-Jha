"""Tests for the Shakti Phase 3 hybrid retrieval baseline."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
import json
import hashlib
from pathlib import Path

import numpy as np

from ml.src.entities.extractor import extract_entities
from ml.src.retrieval.bm25_retriever import BM25Document, BM25Retriever
from ml.src.retrieval.chunking import chunk_text
from ml.src.retrieval.dense_retriever import DenseRetriever
from ml.src.retrieval.freshness import freshness_status
from ml.src.retrieval.hybrid_fusion import reciprocal_rank_fusion
from ml.src.retrieval.normalization import normalize_text
from ml.src.retrieval.query_builder import build_query
from ml.src.retrieval.source_registry import eligible_for_ingestion, validate_source
from ml.src.retrieval.dataset import PHASE3_DIR
from ml.src.retrieval.ingestion import extract_html_text


def test_unicode_safe_normalization_and_bm25() -> None:
    assert normalize_text("  कल   मौसम  ") == "कल मौसम"
    retriever = BM25Retriever(
        [
            BM25Document("c1", "Heat-health guidance for travellers"),
            BM25Document("c2", "Travel advice and destination context"),
        ]
    )
    assert retriever.search("heat health")[0][0] == "c1"


def test_dense_exact_cosine_and_rrf() -> None:
    dense = DenseRetriever(["c1", "c2"], np.array([[1.0, 0.0], [0.0, 1.0]]))
    assert dense.search(np.array([1.0, 0.0]), top_k=1)[0][0] == "c1"
    fused = reciprocal_rank_fusion([("c1", 2.0), ("c2", 1.0)], [("c2", 0.9), ("c1", 0.8)])
    assert len(fused) == 2
    assert fused[0][0] in {"c1", "c2"}


def test_query_builder_uses_intent_and_selected_entities() -> None:
    intent = {"predicted_intent_id": "I02"}
    entities = extract_entities(
        "Will it rain in Darjeeling tomorrow?",
        reference_datetime=datetime(2026, 12, 29),
        timezone_name="Asia/Kolkata",
    )
    query, filters = build_query(
        "Will it rain in Darjeeling tomorrow?",
        intent_prediction=intent,
        entities=entities["entities"],
    )
    assert "Darjeeling" in query
    assert "2026-12-30" in query
    assert filters["intent_id"] == "I02"


def test_source_ingestion_requires_authority_and_approved_rights() -> None:
    source = {
        "source_id": "SRC-TEST",
        "publisher_name": "Official authority",
        "authority_tier": "B",
        "jurisdiction_country_codes": ["US"],
        "content_domain": "WEATHER",
        "canonical_url": "https://example.gov/source",
        "licence_or_terms_url": "https://example.gov/terms",
        "reuse_permission_status": "PENDING",
        "ingestion_status": "DISCOVERED",
        "document_class": "EVERGREEN",
    }
    assert validate_source(source)
    assert eligible_for_ingestion(source) is False
    source["reuse_permission_status"] = "APPROVED"
    source["ingestion_status"] = "APPROVED_FOR_INGESTION"
    assert eligible_for_ingestion(source) is True


def test_chunking_preserves_provenance_and_freshness() -> None:
    document = {
        "document_id": "doc-1",
        "source_id": "src-1",
        "document_version": "v1",
        "text_original": " ".join(f"word{i}" for i in range(20)),
        "next_review_at": (datetime.now(timezone.utc) + timedelta(days=1)).isoformat(),
    }
    chunks = chunk_text(document, target_tokens=8, overlap_tokens=2)
    assert len(chunks) > 1
    assert all(chunk["document_id"] == "doc-1" for chunk in chunks)
    assert chunks[0]["chunk_index"] == 0
    assert freshness_status(document) == "FRESH"


def test_phase3_candidate_pilot_is_unreviewed_and_balanced() -> None:
    query_path = PHASE3_DIR / "candidate_queries.jsonl"
    qrel_path = PHASE3_DIR / "relevance_judgements_candidate.jsonl"
    assert query_path.exists()
    assert qrel_path.exists()
    queries = [json.loads(line) for line in query_path.read_text(encoding="utf-8").splitlines()]
    qrels = [json.loads(line) for line in qrel_path.read_text(encoding="utf-8").splitlines()]
    assert len(queries) == 120
    assert len(qrels) == 120
    assert {language: sum(row["language"] == language for row in queries) for language in ("EN", "HI", "HINGLISH")} == {
        "EN": 40,
        "HI": 40,
        "HINGLISH": 40,
    }
    assert all(row["source_type"] == "LLM_GENERATED_UNREVIEWED" for row in queries)
    assert all(row["review_status"] == "UNREVIEWED" for row in queries)
    assert all(row["review_status"] == "UNREVIEWED" for row in qrels)


def test_initial_document_registry_preserves_pdfs_and_checksums() -> None:
    registry_path = PHASE3_DIR / "document_source_registry.json"
    checksums_path = PHASE3_DIR / "SHA256SUMS.txt"
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    assert len(registry) == 17

    pdf_records = [record for record in registry if record["source_id"].startswith("SRC-PDF")]
    assert len(pdf_records) == 10
    checksum_lines = checksums_path.read_text(encoding="utf-8").splitlines()
    expected_checksums = {
        Path(line.split()[1]).name: line.split()[0].upper()
        for line in checksum_lines
        if line.strip()
    }
    for record in pdf_records:
        pdf_path = PHASE3_DIR / "source_pdfs" / record["file_name"]
        assert pdf_path.exists()
        actual = hashlib.sha256(pdf_path.read_bytes()).hexdigest().upper()
        assert actual == record["sha256"]
        assert actual == expected_checksums[record["file_name"]]

    who = [record for record in pdf_records if record["licence"] == "CC BY-NC-SA 3.0 IGO"]
    assert len(who) == 3
    assert all(record["reuse_permission_status"] == "RESTRICTED_NONCOMMERCIAL_SHAREALIKE" for record in who)

    cdc = [record for record in registry if record["source_id"].startswith("SRC-CDC")]
    assert len(cdc) == 7
    assert all(record["decision"] == "APPROVE_TEXT_ONLY" for record in cdc)


def test_controlled_cdc_corpus_is_separate_and_traceable() -> None:
    corpus_dir = PHASE3_DIR / "development_corpus"
    manifest = json.loads((corpus_dir / "manifest.json").read_text(encoding="utf-8"))
    documents = [
        json.loads(line)
        for line in (corpus_dir / "documents.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    chunks = [
        json.loads(line)
        for line in (corpus_dir / "chunks.jsonl").read_text(encoding="utf-8").splitlines()
    ]

    assert manifest["corpus_label"] == "DEVELOPMENT_CORPUS_US_CDC_ONLY"
    assert manifest["document_count"] == 7
    assert len(documents) == 7
    assert len(chunks) == 88
    assert all(document["jurisdiction"] == "US" for document in documents)
    assert all(document["rights_status"] == "APPROVED_TEXT_ONLY_WITH_ATTRIBUTION" for document in documents)
    assert all(document["canonical_url"].startswith("https://www.cdc.gov/yellow-book/") for document in documents)
    assert all(chunk["document_id"] in {document["document_id"] for document in documents} for chunk in chunks)
    assert all(chunk["canonical_url"].startswith("https://www.cdc.gov/yellow-book/") for chunk in chunks)


def test_html_extraction_excludes_images_and_scripts() -> None:
    result = extract_html_text(
        "<html><head><title>CDC Test</title><script>alert('x')</script></head>"
        "<body><main><h1>Safe text</h1><img src='photo.jpg'><p>Travel guidance</p></main></body></html>"
    )
    assert "safe text" in result["text"]
    assert "travel guidance" in result["text"]
    assert "photo.jpg" not in result["text"]


def test_local_embedding_model_is_pinned_and_local_only() -> None:
    metadata = json.loads(
        (PHASE3_DIR.parent.parent / "models" / "embedding" / "model_metadata.json").read_text(
            encoding="utf-8"
        )
    )
    assert metadata["model_id"] == "intfloat/multilingual-e5-small"
    assert metadata["revision"] == "614241f622f53c4eeff9890bdc4f31cfecc418b3"
    assert metadata["license"] == "MIT"
    assert metadata["dimensions"] == 384
    assert metadata["local_only"] is True
