"""Build the frozen Phase 3 relevance annotation workflow."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

from sentence_transformers import SentenceTransformer

from ml.src.retrieval.bm25_retriever import BM25Document, BM25Retriever
from ml.src.retrieval.dense_retriever import DenseRetriever
from ml.src.retrieval.hybrid_fusion import reciprocal_rank_fusion

PHASE3_DIR = Path(__file__).resolve().parents[2] / "datasets" / "phase3"
CORPUS_DIR = PHASE3_DIR / "development_corpus"
REVIEW_DIR = PHASE3_DIR / "relevance_review"
QUERY_PATH = PHASE3_DIR / "candidate_queries.jsonl"
FREEZE_PATH = REVIEW_DIR / "frozen_evaluation_input_manifest.json"
ANNOTATION_READY_PATH = REVIEW_DIR / "qrels_annotation_ready.csv"
ANNOTATION_TEMPLATE_PATH = REVIEW_DIR / "qrels_annotation_template.xlsx"
POOL_AUDIT_PATH = REVIEW_DIR / "qrels_candidate_pool_audit.json"
SUMMARY_PATH = REVIEW_DIR / "annotation_summary.json"
COVERAGE_REPORT_PATH = REVIEW_DIR / "query_coverage_report.json"

COVERAGE_STATUSES = {
    "COVERED",
    "PARTIALLY_COVERED",
    "NO_RELEVANT_SOURCE",
    "OUT_OF_CORPUS_SCOPE",
    "NEEDS_REVIEW",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def freeze_evaluation_inputs() -> dict[str, Any]:
    model_dir = Path(__file__).resolve().parents[2] / "models" / "embedding" / "multilingual-e5-small"
    model_files = sorted(path for path in model_dir.rglob("*") if path.is_file())
    model_hash = hashlib.sha256()
    for path in model_files:
        model_hash.update(sha256_file(path).encode("ascii"))
    manifest = {
        "snapshot_id": "phase3-frozen-2026-12-30",
        "frozen_at": datetime.now(timezone.utc).isoformat(),
        "corpus_label": "DEVELOPMENT_CORPUS_US_CDC_ONLY",
        "corpus_manifest_hash": sha256_file(CORPUS_DIR / "manifest.json"),
        "chunk_manifest_hash": sha256_file(CORPUS_DIR / "chunk_manifest.json"),
        "chunk_content_hash": sha256_file(CORPUS_DIR / "chunks.jsonl"),
        "embedding_artifact_hash": model_hash.hexdigest(),
        "query_dataset_version": "phase3-candidate-queries-v1",
        "query_dataset_hash": sha256_file(QUERY_PATH),
        "bm25_index_version": "phase3-bm25-v1",
        "dense_index_version": "phase3-dense-v1",
        "hybrid_retrieval_configuration": {
            "method": "RRF",
            "k": 60,
            "top_k": 10,
            "fusion_input": ["BM25", "DENSE"],
        },
        "review_status": "FROZEN",
        "benchmark_allowed": False,
    }
    REVIEW_DIR.mkdir(parents=True, exist_ok=True)
    FREEZE_PATH.write_text(json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2), encoding="utf-8")
    return manifest


def build_candidate_pool() -> tuple[list[dict[str, Any]], dict[str, Any]]:
    queries = load_jsonl(QUERY_PATH)
    chunks = load_jsonl(CORPUS_DIR / "chunks.jsonl")
    chunk_by_id = {chunk["chunk_id"]: chunk for chunk in chunks}

    bm25 = BM25Retriever(
        [BM25Document(chunk_id=chunk["chunk_id"], text=chunk["text_original"]) for chunk in chunks]
    )
    dense_ids = json.loads(
        (CORPUS_DIR / "indexes" / "dense" / "dense_chunk_ids.json").read_text(encoding="utf-8")
    )
    dense_embeddings = np.load(CORPUS_DIR / "indexes" / "dense" / "dense_embeddings.npy")
    dense = DenseRetriever(dense_ids, dense_embeddings)
    model = SentenceTransformer(
        str(Path(__file__).resolve().parents[2] / "models" / "embedding" / "multilingual-e5-small"),
        local_files_only=True,
    )

    rows = []
    audit_queries = []
    for query in queries:
        query_text = query["text_original"]
        bm25_ranked = bm25.search(query_text, top_k=10)
        dense_embedding = model.encode(
            [f"query: {query_text}"],
            normalize_embeddings=True,
            show_progress_bar=False,
        )[0]
        dense_ranked = dense.search(dense_embedding, top_k=10)
        hybrid_ranked = reciprocal_rank_fusion(bm25_ranked, dense_ranked, k=60, top_k=10)

        bm25_map = {chunk_id: {"rank": rank, "score": score} for rank, (chunk_id, score) in enumerate(bm25_ranked, 1)}
        dense_map = {chunk_id: {"rank": rank, "score": score} for rank, (chunk_id, score) in enumerate(dense_ranked, 1)}
        hybrid_map = {chunk_id: {"rank": rank, "score": score} for rank, (chunk_id, score) in enumerate(hybrid_ranked, 1)}
        unique_ids = set(bm25_map) | set(dense_map) | set(hybrid_map)
        for chunk_id in sorted(unique_ids):
            chunk = chunk_by_id[chunk_id]
            rows.append(
                {
                    "query_id": query["query_id"],
                    "query_text": query_text,
                    "language": query["language"],
                    "chunk_id": chunk_id,
                    "document_id": chunk["document_id"],
                    "source_title": chunk["source_title"],
                    "source_url": chunk["canonical_url"],
                    "jurisdiction": chunk["jurisdiction"],
                    "chunk_text": chunk["text_original"],
                    "relevance_grade": "",
                    "review_status": "PENDING",
                    "reviewer": "",
                    "reviewed_at": "",
                    "reviewer_notes": "",
                    "corpus_coverage_status": "NEEDS_REVIEW",
                }
            )
        audit_queries.append(
            {
                "query_id": query["query_id"],
                "language": query["language"],
                "bm25_top10": bm25_map,
                "dense_top10": dense_map,
                "hybrid_top10": hybrid_map,
                "pooled_unique_chunk_count": len(unique_ids),
            }
        )

    return rows, {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "query_count": len(queries),
        "candidate_row_count": len(rows),
        "unique_query_chunk_pairs": len({(row["query_id"], row["chunk_id"]) for row in rows}),
        "retrieval_top_k": 10,
        "systems": ["BM25", "DENSE", "HYBRID_RRF"],
        "reviewer_bias_control": "Algorithm names, ranks and scores are excluded from the reviewer-facing CSV.",
        "queries": audit_queries,
    }


def write_annotation_files(rows: list[dict[str, Any]], audit: dict[str, Any]) -> None:
    REVIEW_DIR.mkdir(parents=True, exist_ok=True)
    fields = [
        "query_id",
        "query_text",
        "language",
        "chunk_id",
        "document_id",
        "source_title",
        "source_url",
        "jurisdiction",
        "chunk_text",
        "relevance_grade",
        "review_status",
        "reviewer",
        "reviewed_at",
        "reviewer_notes",
        "corpus_coverage_status",
    ]
    with ANNOTATION_READY_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "Relevance Annotation"
    worksheet.append(fields)
    for cell in worksheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
        cell.alignment = Alignment(wrap_text=True)
    for row in rows:
        worksheet.append([row[field] for field in fields])
    worksheet.freeze_panes = "A2"
    worksheet.auto_filter.ref = f"A1:P{len(rows) + 1}"
    for column in ("A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O"):
        worksheet.column_dimensions[column].width = 18
    worksheet.column_dimensions["B"].width = 45
    worksheet.column_dimensions["I"].width = 70
    grade_validation = DataValidation(type="list", formula1='"0,1,2,3"', allow_blank=True)
    status_validation = DataValidation(type="list", formula1='"PENDING,APPROVED,NEEDS_ADJUDICATION,REJECTED"', allow_blank=False)
    coverage_validation = DataValidation(
        type="list",
        formula1='"COVERED,PARTIALLY_COVERED,NO_RELEVANT_SOURCE,OUT_OF_CORPUS_SCOPE,NEEDS_REVIEW"',
        allow_blank=False,
    )
    worksheet.add_data_validation(grade_validation)
    worksheet.add_data_validation(status_validation)
    worksheet.add_data_validation(coverage_validation)
    grade_validation.add(f"J2:J{len(rows) + 1}")
    status_validation.add(f"K2:K{len(rows) + 1}")
    coverage_validation.add(f"O2:O{len(rows) + 1}")
    for row_number in range(2, len(rows) + 2):
        worksheet[f"I{row_number}"].alignment = Alignment(wrap_text=True, vertical="top")
    workbook.save(ANNOTATION_TEMPLATE_PATH)

    POOL_AUDIT_PATH.write_text(json.dumps(audit, ensure_ascii=False, sort_keys=True, indent=2), encoding="utf-8")
    language_counts = defaultdict(int)
    for row in rows:
        language_counts[row["language"]] += 1
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "query_count": len({row["query_id"] for row in rows}),
        "candidate_pair_count": len(rows),
        "language_candidate_pair_counts": dict(sorted(language_counts.items())),
        "review_status_counts": {"PENDING": len(rows)},
        "coverage_status_counts": {"NEEDS_REVIEW": len(rows)},
        "reviewed_record_count": 0,
        "human_review_complete": False,
        "benchmark_ready": False,
    }
    SUMMARY_PATH.write_text(json.dumps(summary, ensure_ascii=False, sort_keys=True, indent=2), encoding="utf-8")
    coverage = []
    for query in audit["queries"]:
        query_rows = [row for row in rows if row["query_id"] == query["query_id"]]
        coverage.append(
            {
                "query_id": query["query_id"],
                "query_text": query_rows[0]["query_text"] if query_rows else "",
                "language": query["language"],
                "pooled_unique_chunk_count": query["pooled_unique_chunk_count"],
                "corpus_coverage_status": "NEEDS_REVIEW",
                "review_status": "PENDING",
                "coverage_note": "No human relevance judgement has been made.",
            }
        )
    COVERAGE_REPORT_PATH.write_text(
        json.dumps(
            {
                "generated_at": summary["generated_at"],
                "corpus_label": "DEVELOPMENT_CORPUS_US_CDC_ONLY",
                "query_count": len(coverage),
                "coverage_status_counts": {"NEEDS_REVIEW": len(coverage)},
                "queries": coverage,
            },
            ensure_ascii=False,
            sort_keys=True,
            indent=2,
        ),
        encoding="utf-8",
    )


def prepare_annotation_workflow() -> dict[str, Any]:
    freeze = freeze_evaluation_inputs()
    rows, audit = build_candidate_pool()
    write_annotation_files(rows, audit)
    return {
        "frozen": freeze,
        "candidate_pair_count": len(rows),
        "query_count": len({row["query_id"] for row in rows}),
        "annotation_ready_path": str(ANNOTATION_READY_PATH),
        "template_path": str(ANNOTATION_TEMPLATE_PATH),
    }


if __name__ == "__main__":
    print(json.dumps(prepare_annotation_workflow(), ensure_ascii=False, indent=2))
