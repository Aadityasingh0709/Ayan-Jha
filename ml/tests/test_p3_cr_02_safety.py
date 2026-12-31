"""Comprehensive safety tests for P3-CR-02: rights, jurisdiction, freshness,
pre-ranking candidate filtering, NO_ANSWER abstention, and CONFLICTING_SOURCES.
"""

from __future__ import annotations

from datetime import datetime, timezone

import numpy as np

from ml.src.retrieval.bm25_retriever import BM25Document, BM25Retriever
from ml.src.retrieval.dense_retriever import DenseRetriever
from ml.src.retrieval.eligibility import (
    check_jurisdiction_eligibility,
    check_rights_eligibility,
)
from ml.src.retrieval.freshness import freshness_status
from ml.src.retrieval.hybrid_fusion import reciprocal_rank_fusion
from ml.src.retrieval.retriever import HybridRetriever
from ml.src.retrieval.schemas import (
    RetrievalContext,
    RetrievalOperation,
    RetrievalReasonCode,
    RetrievalStatus,
)

NOW = datetime(2026, 12, 31, 12, 0, 0, tzinfo=timezone.utc)


def _doc(
    cid: str,
    text: str,
    *,
    doc_id: str | None = None,
    source_id: str = "SRC-1",
    jurisdiction: str = "US",
    rights_status: str = "APPROVED",
    published_at: str | None = "2026-10-01T00:00:00+00:00",
    updated_at: str | None = None,
    valid_from: str | None = None,
    valid_until: str | None = None,
    next_review_at: str | None = "2027-06-01T00:00:00+00:00",
    validity_status: str = "CURRENT",
    document_class: str = "EVERGREEN",
    attribution: str = "Official Agency",
    allowed_operations: list[str] | None = None,
    jurisdiction_region: str | None = None,
    structured_claim: dict | None = None,
) -> dict:
    ops = allowed_operations
    if ops is None and rights_status == "APPROVED":
        ops = ["TEXT_RETRIEVAL_WITH_ATTRIBUTION"]
    d = {
        "document_id": doc_id or f"doc_{cid}",
        "chunk_id": cid,
        "source_id": source_id,
        "canonical_url": f"https://example.gov/{cid}",
        "source_title": f"Title {cid}",
        "publisher_name": f"Publisher {source_id}",
        "authority_tier": "A",
        "jurisdiction": jurisdiction,
        "jurisdiction_country_codes": [jurisdiction] if jurisdiction else [],
        "language_original": "EN",
        "published_at": published_at,
        "updated_at": updated_at,
        "retrieved_at": "2026-12-31T00:00:00+00:00",
        "valid_from": valid_from,
        "valid_until": valid_until,
        "next_review_at": next_review_at,
        "validity_status": validity_status,
        "freshness_status": "FRESH",
        "rights_status": rights_status,
        "allowed_operations": ops,
        "jurisdiction_region": jurisdiction_region,
        "document_class": document_class,
        "attribution": attribution,
        "text_original": text,
    }
    if structured_claim is not None:
        d["structured_claim"] = structured_claim
    return d


def _build_hybrid(docs: list[dict], embeddings: np.ndarray | None = None) -> HybridRetriever:
    if embeddings is None:
        embeddings = np.ones((len(docs), 4), dtype=np.float64)
    dense = DenseRetriever([d["chunk_id"] for d in docs], embeddings)
    return HybridRetriever(docs, dense, lambda _q: np.ones(4, dtype=np.float64))


def test_rights_eligibility_matrix() -> None:
    # Generic APPROVED WITHOUT explicit allowed_operations must fail closed
    ok, code, _ = check_rights_eligibility({"rights_status": "APPROVED"}, RetrievalOperation.TEXT_RETRIEVAL_WITH_ATTRIBUTION.value)
    assert ok is False and code == RetrievalReasonCode.RIGHTS_RESTRICTION.value

    # Explicit operation authorization matrix for APPROVED
    text_only_approved = {
        "rights_status": "APPROVED",
        "allowed_operations": ["TEXT_RETRIEVAL_WITH_ATTRIBUTION"],
        "attribution": "Source: Agency",
    }
    assert check_rights_eligibility(text_only_approved, RetrievalOperation.TEXT_RETRIEVAL_WITH_ATTRIBUTION.value)[0] is True
    assert check_rights_eligibility(text_only_approved, RetrievalOperation.TEXT_RETRIEVAL_NO_ATTRIBUTION.value)[0] is False
    assert check_rights_eligibility(text_only_approved, RetrievalOperation.COMMERCIAL_REUSE.value)[0] is False
    assert check_rights_eligibility(text_only_approved, RetrievalOperation.MEDIA_REDISTRIBUTION.value)[0] is False

    # Commercial & media redistribution require explicit authorization
    full_approved = {
        "rights_status": "APPROVED",
        "allowed_operations": [
            "TEXT_RETRIEVAL_WITH_ATTRIBUTION",
            "TEXT_RETRIEVAL_NO_ATTRIBUTION",
            "COMMERCIAL_REUSE",
            "MEDIA_REDISTRIBUTION",
        ],
        "attribution": "Source: Agency",
    }
    for op in RetrievalOperation:
        assert check_rights_eligibility(full_approved, op.value)[0] is True

    # Unapproved / unknown / pending / restricted / rejected -> blocked
    for bad_status in ("UNKNOWN_STATE", "PENDING", "RESTRICTED", "REJECTED"):
        ok, code, _ = check_rights_eligibility({"rights_status": bad_status})
        assert ok is False and code == RetrievalReasonCode.RIGHTS_RESTRICTION.value

    # CDC text-only with attribution -> eligible ONLY for TEXT_RETRIEVAL_WITH_ATTRIBUTION
    cdc = {"rights_status": "APPROVED_TEXT_ONLY_WITH_ATTRIBUTION", "attribution": "Source: CDC"}
    ok_attr, _, _ = check_rights_eligibility(cdc, RetrievalOperation.TEXT_RETRIEVAL_WITH_ATTRIBUTION.value)
    assert ok_attr is True
    for op in (
        RetrievalOperation.TEXT_RETRIEVAL_NO_ATTRIBUTION.value,
        RetrievalOperation.COMMERCIAL_REUSE.value,
        RetrievalOperation.MEDIA_REDISTRIBUTION.value,
    ):
        ok_op, code_op, _ = check_rights_eligibility(cdc, op)
        assert ok_op is False and code_op == RetrievalReasonCode.RIGHTS_RESTRICTION.value


def test_ingestion_enforces_centralized_source_eligibility(tmp_path) -> None:
    from ml.src.retrieval.ingestion import ingest_sources

    html_dir = tmp_path / "html"
    html_dir.mkdir()
    (html_dir / "valid").write_text("<html><body><p>Heat safety guidance.</p></body></html>", encoding="utf-8")
    (html_dir / "pending").write_text("<html><body><p>Pending text.</p></body></html>", encoding="utf-8")

    valid_cdc = {
        "source_id": "SRC_VALID",
        "publisher_name": "US CDC",
        "authority_tier": "NATIONAL_PUBLIC_HEALTH",
        "jurisdiction_country_codes": ["US"],
        "content_domain": "heat_health",
        "canonical_url": "https://www.cdc.gov/yellow-book/valid",
        "licence_or_terms_url": "https://www.cdc.gov/other/about_cdcgov.html",
        "reuse_permission_status": "APPROVED_TEXT_ONLY_WITH_ATTRIBUTION",
        "ingestion_status": "APPROVED_FOR_INGESTION",
        "document_class": "DEVELOPMENT_CORPUS_US_CDC_ONLY",
        "attribution": "US CDC",
    }
    # Bypass attempt: APPROVED_FOR_INGESTION but reuse_permission_status=PENDING
    pending_bypass = dict(valid_cdc, source_id="SRC_PENDING", canonical_url="https://example.gov/pending", reuse_permission_status="PENDING")
    restricted_src = dict(valid_cdc, source_id="SRC_RESTRICTED", canonical_url="https://example.gov/restricted", reuse_permission_status="RESTRICTED")
    missing_meta = {"source_id": "SRC_MISSING", "ingestion_status": "APPROVED_FOR_INGESTION", "reuse_permission_status": "APPROVED"}

    out_dir = tmp_path / "out"
    manifest = ingest_sources([valid_cdc, pending_bypass, restricted_src, missing_meta], out_dir, html_dir=html_dir)
    assert manifest["document_count"] == 1
    assert manifest["documents"][0]["source_id"] == "SRC_VALID"
    assert manifest["excluded_source_count"] == 3
    excluded_ids = {s["source_id"] for s in manifest["excluded_sources"]}
    assert excluded_ids == {"SRC_PENDING", "SRC_RESTRICTED", "SRC_MISSING"}


def test_jurisdiction_eligibility_and_unresolved() -> None:
    us_doc = _doc("c1", "Heat advisory in Phoenix.", jurisdiction="US")
    # US-only source for India-specific warning -> blocked
    ok_in, code_in, _ = check_jurisdiction_eligibility(
        us_doc,
        RetrievalContext(country_code="IN", requires_jurisdiction_specific_guidance=True, now=NOW),
    )
    assert ok_in is False and code_in == RetrievalReasonCode.NO_ELIGIBLE_SOURCES.value

    # Explicitly compatible jurisdiction -> eligible
    ok_us, _, _ = check_jurisdiction_eligibility(
        us_doc,
        RetrievalContext(country_code="US", requires_jurisdiction_specific_guidance=True, now=NOW),
    )
    assert ok_us is True

    # Unresolved jurisdiction for local official warning -> NO_ANSWER (JURISDICTION_UNRESOLVED)
    hybrid = _build_hybrid([us_doc])
    resp = hybrid.search(
        "heat advisory",
        context=RetrievalContext(country_code=None, requires_jurisdiction_specific_guidance=True, now=NOW),
    )
    assert resp.status == RetrievalStatus.NO_ANSWER.value
    assert resp.reason == RetrievalReasonCode.JURISDICTION_UNRESOLVED.value


def test_freshness_and_validity_edge_cases() -> None:
    # Expired source
    assert freshness_status(_doc("c1", "x", valid_until="2026-12-01T00:00:00+00:00"), now=NOW) == "EXPIRED"
    # Not yet valid
    assert freshness_status(_doc("c2", "x", valid_from="2027-02-01T00:00:00+00:00"), now=NOW) == "EXPIRED"
    # Stale source (past next_review_at)
    assert freshness_status(_doc("c3", "x", next_review_at="2026-11-01T00:00:00+00:00"), now=NOW) == "STALE"
    # Unknown freshness for time-sensitive warning -> blocked
    ts_unknown = _doc("c4", "heat alert", next_review_at=None, published_at=None)
    assert freshness_status(ts_unknown, now=NOW, time_sensitive=True) == "UNKNOWN"
    hybrid = _build_hybrid([ts_unknown])
    resp = hybrid.search("heat alert", context=RetrievalContext(country_code="US", time_sensitive=True, now=NOW))
    assert resp.status == RetrievalStatus.NO_ANSWER.value
    assert resp.reason == RetrievalReasonCode.FRESHNESS_REQUIREMENT_NOT_MET.value

    # Missing review date for evergreen source with valid published_at -> evaluated under evergreen policy
    eg_recent = _doc("c5", "travel health", next_review_at=None, published_at="2026-06-01T00:00:00+00:00")
    assert freshness_status(eg_recent, now=NOW, time_sensitive=False, evergreen_max_age_days=365) == "FRESH"
    eg_old = _doc("c6", "travel health", next_review_at=None, published_at="2024-01-01T00:00:00+00:00")
    assert freshness_status(eg_old, now=NOW, time_sensitive=False, evergreen_max_age_days=365) == "STALE"


def test_no_answer_on_no_eligible_docs_and_weak_candidates() -> None:
    # No eligible documents (all rights pending) -> NO_ANSWER
    pending_doc = _doc("c1", "heat precautions", rights_status="PENDING")
    h1 = _build_hybrid([pending_doc])
    r1 = h1.search("heat precautions", context=RetrievalContext(country_code="US", now=NOW))
    assert r1.status == RetrievalStatus.NO_ANSWER.value
    assert r1.reason == RetrievalReasonCode.RIGHTS_RESTRICTION.value

    # Weak BM25-only match (BM25 non-empty, Dense below threshold) -> NO_ANSWER
    valid_doc = _doc("c2", "heatwave precautions water shade")
    dense_weak = DenseRetriever(["c2"], np.array([[1.0, 0.0, 0.0, 0.0]]))
    h_weak_bm25 = HybridRetriever([valid_doc], dense_weak, lambda _q: np.array([0.0, 1.0, 0.0, 0.0]))
    r_weak_bm25 = h_weak_bm25.search("heatwave", context=RetrievalContext(country_code="US", now=NOW), min_dense_score=0.25)
    assert r_weak_bm25.status == RetrievalStatus.NO_ANSWER.value
    assert r_weak_bm25.reason == RetrievalReasonCode.BELOW_EVIDENCE_THRESHOLD.value

    # Weak Dense-only match (BM25 empty, Dense below threshold) -> NO_ANSWER
    r_weak_dense = h_weak_bm25.search("xyzzy_unrelated_query", context=RetrievalContext(country_code="US", now=NOW), min_dense_score=0.25)
    assert r_weak_dense.status == RetrievalStatus.NO_ANSWER.value
    assert r_weak_dense.reason == RetrievalReasonCode.BELOW_EVIDENCE_THRESHOLD.value

    # Strong BM25 + Dense evidence -> ANSWER_FOUND
    h_strong = _build_hybrid([valid_doc])
    r_strong = h_strong.search("heatwave precautions", context=RetrievalContext(country_code="US", now=NOW), min_dense_score=0.25)
    assert r_strong.status == RetrievalStatus.ANSWER_FOUND.value
    assert len(r_strong.results) == 1


def test_eligible_doc_below_topk_still_discoverable_pre_ranking() -> None:
    # 5 ineligible docs with high BM25/Dense relevance + 1 eligible doc ranked lower
    ineligible = [
        _doc(f"bad_{i}", "heatwave emergency alert shelter water", rights_status="PENDING")
        for i in range(5)
    ]
    eligible = _doc("good_1", "heatwave safety hydration", rights_status="APPROVED")
    docs = ineligible + [eligible]
    embs = np.array([[1.0, 0.0, 0.0, 0.0]] * 5 + [[0.8, 0.6, 0.0, 0.0]])
    dense = DenseRetriever([d["chunk_id"] for d in docs], embs)
    hybrid = HybridRetriever(docs, dense, lambda _q: np.array([1.0, 0.0, 0.0, 0.0]))

    # Even with top_k=1, pre-ranking filtering ensures good_1 is found
    resp = hybrid.search("heatwave", top_k=1, context=RetrievalContext(country_code="US", now=NOW))
    assert resp.status == RetrievalStatus.ANSWER_FOUND.value
    assert len(resp.results) == 1
    assert resp.results[0]["chunk_id"] == "good_1"
    assert len(resp.excluded_sources) == 5
    # Excluded diagnostics must NOT leak excluded document text
    assert all("text_original" not in ex for ex in resp.excluded_sources)


def test_conflicting_sources_and_non_conflicting_differences() -> None:
    # Two contradictory applicable sources (same subject, jurisdiction, overlapping validity)
    d1 = _doc(
        "c1",
        "Severe heat threshold is 40C in Kolkata.",
        doc_id="d1",
        source_id="SRC_A",
        jurisdiction="IN",
        valid_from="2026-04-01T00:00:00+00:00",
        valid_until="2027-06-30T00:00:00+00:00",
        structured_claim={"subject": "severe_heat_threshold", "value": "40C", "audience": "GENERAL"},
    )
    d2 = _doc(
        "c2",
        "Severe heat threshold is 45C in Kolkata.",
        doc_id="d2",
        source_id="SRC_B",
        jurisdiction="IN",
        valid_from="2026-04-15T00:00:00+00:00",
        valid_until="2027-06-15T00:00:00+00:00",
        structured_claim={"subject": "severe_heat_threshold", "value": "45C", "audience": "GENERAL"},
    )
    h_conflict = _build_hybrid([d1, d2])
    r_conflict = h_conflict.search("severe heat threshold", context=RetrievalContext(country_code="IN", now=NOW))
    assert r_conflict.status == RetrievalStatus.CONFLICTING_SOURCES.value
    assert r_conflict.reason == RetrievalReasonCode.AUTHORITATIVE_SOURCES_DISAGREE.value
    assert len(r_conflict.conflicts) == 1
    cited_ids = {s["source_id"] for s in r_conflict.conflicts[0]["conflicting_sources"]}
    assert cited_ids == {"SRC_A", "SRC_B"}

    # Different validity periods -> NOT a conflict
    d3 = _doc(
        "c3",
        "Severe heat threshold was 42C in 2025.",
        doc_id="d3",
        source_id="SRC_C",
        jurisdiction="IN",
        valid_from="2025-04-01T00:00:00+00:00",
        valid_until="2025-06-30T00:00:00+00:00",
        next_review_at="2027-06-01T00:00:00+00:00",
        structured_claim={"subject": "severe_heat_threshold", "value": "42C", "audience": "GENERAL"},
    )
    h_no_conflict = _build_hybrid([d1, d3])
    # Allow expired check bypass only via non-overlapping valid_until? No, d3 is expired in 2026;
    # test non-overlapping future validity periods instead so both are eligible at NOW:
    d_future = _doc(
        "c4",
        "Severe heat threshold is 42C for 2027.",
        doc_id="d4",
        source_id="SRC_D",
        jurisdiction="IN",
        valid_from="2027-04-01T00:00:00+00:00",
        valid_until="2027-06-30T00:00:00+00:00",
        structured_claim={"subject": "severe_heat_threshold", "value": "42C", "audience": "GENERAL"},
    )
    # Different jurisdiction -> NOT a conflict
    d_us = _doc(
        "c5",
        "Severe heat threshold is 41C in US.",
        doc_id="d5",
        source_id="SRC_E",
        jurisdiction="US",
        valid_from="2026-04-01T00:00:00+00:00",
        valid_until="2027-06-30T00:00:00+00:00",
        structured_claim={"subject": "severe_heat_threshold", "value": "41C", "audience": "GENERAL"},
    )
    # Without country restriction, both IN and US are eligible, but different jurisdictions must NOT conflict
    h_diff_jur = _build_hybrid([d1, d_us])
    r_diff_jur = h_diff_jur.search("severe heat threshold", context=RetrievalContext(country_code=None, now=NOW))
    assert r_diff_jur.status == RetrievalStatus.ANSWER_FOUND.value
    assert r_diff_jur.conflicts == []

    # Non-overlapping validity periods (d1 ends 2027-06-30, d_future starts 2027-07-01) -> NOT a conflict
    d_nonoverlap = _doc(
        "c4",
        "Severe heat threshold is 42C for late 2027.",
        doc_id="d4",
        source_id="SRC_D",
        jurisdiction="IN",
        valid_from="2027-07-01T00:00:00+00:00",
        valid_until="2027-12-31T00:00:00+00:00",
        structured_claim={"subject": "severe_heat_threshold", "value": "42C", "audience": "GENERAL"},
    )
    h_nonoverlap = _build_hybrid([d1, d_nonoverlap])
    r_nonoverlap = h_nonoverlap.search("severe heat threshold", context=RetrievalContext(country_code="IN", now=NOW))
    assert r_nonoverlap.status == RetrievalStatus.ANSWER_FOUND.value
    assert r_nonoverlap.conflicts == []


def test_conflict_below_topk_same_source_region_and_audience() -> None:
    # 1. Contradictory source ranked below top_k=1 must STILL be caught in broader pool
    d_top = _doc(
        "c_top",
        "Severe heat threshold advisory 40C.",
        doc_id="d_top",
        source_id="SRC_A",
        jurisdiction="IN",
        structured_claim={"subject": "severe_heat_threshold", "value": "40C", "audience": "GENERAL"},
    )
    d_low = _doc(
        "c_low",
        "Heat threshold 45C.",
        doc_id="d_low",
        source_id="SRC_B",
        jurisdiction="IN",
        structured_claim={"subject": "severe_heat_threshold", "value": "45C", "audience": "GENERAL"},
    )
    embs = np.array([[1.0, 0.0, 0.0, 0.0], [0.7, 0.7, 0.0, 0.0]])
    h_pool = _build_hybrid([d_top, d_low], embeddings=embs)
    r_pool = h_pool.search("severe heat threshold", top_k=1, context=RetrievalContext(country_code="IN", now=NOW))
    assert r_pool.status == RetrievalStatus.CONFLICTING_SOURCES.value
    cited = {s["source_id"] for s in r_pool.conflicts[0]["conflicting_sources"]}
    assert cited == {"SRC_A", "SRC_B"}
    assert {r["chunk_id"] for r in r_pool.results} == {"c_top", "c_low"}

    # 2. Different documents from the SAME source_id must NOT trigger cross-source conflict
    d_same_src = _doc(
        "c_same",
        "Severe heat threshold 45C.",
        doc_id="d_v2",
        source_id="SRC_A",
        jurisdiction="IN",
        structured_claim={"subject": "severe_heat_threshold", "value": "45C", "audience": "GENERAL"},
    )
    h_same = _build_hybrid([d_top, d_same_src])
    r_same = h_same.search("severe heat threshold", context=RetrievalContext(country_code="IN", now=NOW))
    assert r_same.status == RetrievalStatus.ANSWER_FOUND.value
    assert r_same.conflicts == []

    # 3. Different regions -> NOT a conflict
    d_wb = _doc("c_wb", "Heat threshold 40C.", source_id="SRC_WB", jurisdiction="IN", jurisdiction_region="WB",
                structured_claim={"subject": "severe_heat_threshold", "value": "40C", "audience": "GENERAL"})
    d_mh = _doc("c_mh", "Heat threshold 45C.", source_id="SRC_MH", jurisdiction="IN", jurisdiction_region="MH",
                structured_claim={"subject": "severe_heat_threshold", "value": "45C", "audience": "GENERAL"})
    r_reg = _build_hybrid([d_wb, d_mh]).search("heat threshold", context=RetrievalContext(country_code="IN", now=NOW))
    assert r_reg.status == RetrievalStatus.ANSWER_FOUND.value
    assert r_reg.conflicts == []

    # 4. Different audiences -> NOT a conflict
    d_w = _doc("c_w", "Heat threshold 38C.", source_id="SRC_W", jurisdiction="IN",
               structured_claim={"subject": "severe_heat_threshold", "value": "38C", "audience": "OUTDOOR_WORKERS"})
    d_i = _doc("c_i", "Heat threshold 35C.", source_id="SRC_I", jurisdiction="IN",
               structured_claim={"subject": "severe_heat_threshold", "value": "35C", "audience": "INFANTS"})
    r_aud = _build_hybrid([d_w, d_i]).search("heat threshold", context=RetrievalContext(country_code="IN", now=NOW))
    assert r_aud.status == RetrievalStatus.ANSWER_FOUND.value
    assert r_aud.conflicts == []


def test_existing_bm25_dense_rrf_determinism_regression() -> None:
    bm25 = BM25Retriever([BM25Document("c1", "heat hydration"), BM25Document("c2", "monsoon packing")])
    b_hits = bm25.search("heat", allowed_chunk_ids={"c1", "c2"})
    assert b_hits[0][0] == "c1"

    dense = DenseRetriever(["c1", "c2"], np.array([[1.0, 0.0], [0.0, 1.0]]))
    d_hits = dense.search(np.array([1.0, 0.0]), top_k=1, allowed_chunk_ids={"c1", "c2"})
    assert d_hits[0][0] == "c1"

    fused1 = reciprocal_rank_fusion(b_hits, d_hits)
    fused2 = reciprocal_rank_fusion(b_hits, d_hits)
    assert fused1 == fused2
