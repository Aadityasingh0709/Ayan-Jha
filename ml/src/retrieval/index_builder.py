"""Build reproducible local dense and BM25 indexes for the CDC development corpus."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np
from sentence_transformers import SentenceTransformer


def build_dense_index(
    chunks_path: Path,
    model_path: Path,
    output_dir: Path,
) -> dict[str, Any]:
    chunks = [
        json.loads(line)
        for line in chunks_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    model = SentenceTransformer(str(model_path), local_files_only=True)
    passage_texts = [f"passage: {chunk['text_original']}" for chunk in chunks]
    embeddings = model.encode(passage_texts, normalize_embeddings=True, show_progress_bar=False)
    embeddings = np.asarray(embeddings, dtype=np.float32)

    output_dir.mkdir(parents=True, exist_ok=True)
    np.save(output_dir / "dense_embeddings.npy", embeddings)
    chunk_ids_path = output_dir / "dense_chunk_ids.json"
    chunk_ids_path.write_text(
        json.dumps([chunk["chunk_id"] for chunk in chunks], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    index_hash = hashlib.sha256((output_dir / "dense_embeddings.npy").read_bytes()).hexdigest()
    manifest = {
        "index_version": "phase3-dense-v1",
        "corpus_label": "DEVELOPMENT_CORPUS_US_CDC_ONLY",
        "model_id": "intfloat/multilingual-e5-small",
        "model_revision": "614241f622f53c4eeff9890bdc4f31cfecc418b3",
        "embedding_dimensions": int(embeddings.shape[1]),
        "chunk_count": len(chunks),
        "query_prefix": "query: ",
        "passage_prefix": "passage: ",
        "embeddings_sha256": index_hash,
    }
    (output_dir / "dense_index_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2),
        encoding="utf-8",
    )
    return manifest


def build_bm25_index_manifest(chunks_path: Path, output_dir: Path) -> dict[str, Any]:
    chunks_bytes = chunks_path.read_bytes()
    manifest = {
        "index_version": "phase3-bm25-v1",
        "corpus_label": "DEVELOPMENT_CORPUS_US_CDC_ONLY",
        "chunks_sha256": hashlib.sha256(chunks_bytes).hexdigest(),
        "tokenizer": "unicode_casefold_word",
        "k1": 1.5,
        "b": 0.75,
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "bm25_index_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2),
        encoding="utf-8",
    )
    return manifest
