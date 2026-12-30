"""Provenance-preserving deterministic chunking."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


def chunk_text(
    document: dict[str, Any],
    target_tokens: int = 350,
    overlap_tokens: int = 50,
) -> list[dict[str, Any]]:
    if target_tokens <= 0 or overlap_tokens < 0 or overlap_tokens >= target_tokens:
        raise ValueError("Invalid chunk-size or overlap configuration")
    tokens = document["text_original"].split()
    chunks = []
    start = 0
    index = 0
    while start < len(tokens):
        end = min(start + target_tokens, len(tokens))
        text = " ".join(tokens[start:end])
        chunk_id = hashlib.sha256(
            f"{document['document_id']}:{index}:{text}".encode("utf-8")
        ).hexdigest()
        chunk = dict(document)
        chunk.update(
            {
                "chunk_id": chunk_id,
                "chunk_index": index,
                "text_original": text,
                "content_hash": hashlib.sha256(text.encode("utf-8")).hexdigest(),
            }
        )
        chunks.append(chunk)
        if end == len(tokens):
            break
        start = end - overlap_tokens
        index += 1
    return chunks


def build_chunk_manifest(
    documents_path: Path,
    output_dir: Path,
    target_tokens: int = 350,
    overlap_tokens: int = 50,
) -> dict[str, Any]:
    documents = [
        json.loads(line)
        for line in documents_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    chunks = []
    for document in documents:
        chunks.extend(chunk_text(document, target_tokens, overlap_tokens))

    output_dir.mkdir(parents=True, exist_ok=True)
    chunks_path = output_dir / "chunks.jsonl"
    with chunks_path.open("w", encoding="utf-8") as handle:
        for chunk in chunks:
            handle.write(json.dumps(chunk, ensure_ascii=False, sort_keys=True) + "\n")

    manifest = {
        "corpus_label": "DEVELOPMENT_CORPUS_US_CDC_ONLY",
        "chunk_count": len(chunks),
        "document_count": len(documents),
        "target_tokens": target_tokens,
        "overlap_tokens": overlap_tokens,
        "chunks_sha256": hashlib.sha256(chunks_path.read_bytes()).hexdigest(),
    }
    manifest_path = output_dir / "chunk_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2), encoding="utf-8")
    return manifest
