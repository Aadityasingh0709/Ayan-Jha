"""Reproducible candidate-dataset validation and audit report generator.

Never modifies the raw CSV or promotes unreviewed synthetic data to APPROVED.
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

from ml.src.intent.constants import (
    ALLOWED_LANGUAGES,
    CANONICAL_INTENTS,
    CONTEXT_REQUIRED_INTENTS,
    EXPECTED_RAW_COLUMNS,
    PROCESSED_DIR,
    RAW_DATASET_PATH,
    REQUIRED_NON_EMPTY_COLUMNS,
)
from ml.src.intent.preprocessing import normalize_for_dedupe


def find_near_duplicate_pairs(
    rows: list[dict[str, str]],
    threshold: float = 0.90,
) -> list[dict[str, Any]]:
    """Detect high-similarity pairs within the same (intent_id, language) stratum."""
    by_stratum: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for r in rows:
        by_stratum[(r["intent_id"], r["language"])].append(r)

    pairs: list[dict[str, Any]] = []
    for (intent_id, lang), group in sorted(by_stratum.items()):
        norms = [(r, normalize_for_dedupe(r["text_original"])) for r in group]
        for i in range(len(norms)):
            r1, n1 = norms[i]
            if not n1:
                continue
            for j in range(i + 1, len(norms)):
                r2, n2 = norms[j]
                if not n2:
                    continue
                ratio = SequenceMatcher(None, n1, n2).ratio()
                if ratio >= threshold:
                    pairs.append(
                        {
                            "sample_id_A": r1["sample_id"],
                            "sample_id_B": r2["sample_id"],
                            "intent_id": intent_id,
                            "language": lang,
                            "similarity": round(ratio, 4),
                            "text_A": r1["text_original"],
                            "text_B": r2["text_original"],
                            "context_A": r1["context_text"],
                            "context_B": r2["context_text"],
                        }
                    )
    return pairs


def validate_dataset(
    raw_path: Path = RAW_DATASET_PATH,
    near_dup_threshold: float = 0.90,
) -> dict[str, Any]:
    """Run full structural, schema, status, duplicate, and context validations."""
    with open(raw_path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        columns = list(reader.fieldnames or [])
        rows = list(reader)

    issues: list[dict[str, Any]] = []

    missing_cols = [c for c in EXPECTED_RAW_COLUMNS if c not in columns]
    extra_cols = [c for c in columns if c not in EXPECTED_RAW_COLUMNS]
    if missing_cols:
        issues.append({"type": "MISSING_COLUMNS", "detail": missing_cols})
    if extra_cols:
        issues.append({"type": "EXTRA_COLUMNS", "detail": extra_cols})

    sample_ids = [r.get("sample_id", "") for r in rows]
    id_counts = Counter(sample_ids)
    dup_ids = sorted(k for k, v in id_counts.items() if v > 1)
    if dup_ids:
        issues.append({"type": "DUPLICATE_SAMPLE_IDS", "detail": dup_ids})

    invalid_intents: list[dict[str, str]] = []
    invalid_langs: list[dict[str, str]] = []
    empty_required: list[dict[str, str]] = []
    missing_context: list[dict[str, str]] = []
    malformed_rows: list[int] = []

    for idx, r in enumerate(rows, start=2):
        sid = r.get("sample_id", f"ROW_{idx}")
        if None in r or any(v is None for v in r.values()):
            malformed_rows.append(idx)
        for col in REQUIRED_NON_EMPTY_COLUMNS:
            if not (r.get(col) or "").strip():
                empty_required.append({"sample_id": sid, "column": col})
        iid = (r.get("intent_id") or "").strip()
        ilbl = (r.get("intent_label") or "").strip()
        if CANONICAL_INTENTS.get(iid) != ilbl:
            invalid_intents.append({"sample_id": sid, "intent_id": iid, "intent_label": ilbl})
        lang = (r.get("language") or "").strip()
        if lang not in ALLOWED_LANGUAGES:
            invalid_langs.append({"sample_id": sid, "language": lang})
        if iid in CONTEXT_REQUIRED_INTENTS:
            if (
                not (r.get("context_text") or "").strip()
                or not (r.get("conversation_id") or "").strip()
                or not (r.get("turn_id") or "").strip()
            ):
                missing_context.append(
                    {
                        "sample_id": sid,
                        "intent_id": iid,
                        "has_context": str(bool((r.get("context_text") or "").strip())),
                        "has_conversation_id": str(bool((r.get("conversation_id") or "").strip())),
                        "turn_id": (r.get("turn_id") or "").strip(),
                    }
                )

    # Exact duplicate check (full key: text + context + language)
    full_key_groups: dict[tuple[str, str, str], list[str]] = defaultdict(list)
    # Target-text-only duplicate check (same text_original + language across different contexts)
    text_only_groups: dict[tuple[str, str], list[str]] = defaultdict(list)
    for r in rows:
        t_norm = normalize_for_dedupe(r.get("text_original"))
        c_norm = normalize_for_dedupe(r.get("context_text"))
        lang = (r.get("language") or "").strip()
        full_key_groups[(t_norm, c_norm, lang)].append(r["sample_id"])
        text_only_groups[(t_norm, lang)].append(r["sample_id"])

    exact_dups = {str(k): v for k, v in full_key_groups.items() if len(v) > 1}
    text_only_dups = [
        {"normalized_text": k[0], "language": k[1], "sample_ids": v}
        for k, v in text_only_groups.items()
        if len(v) > 1
    ]

    near_dup_pairs = find_near_duplicate_pairs(rows, threshold=near_dup_threshold)

    statuses = Counter(
        (
            r.get("annotation_status", ""),
            r.get("source_type", ""),
            r.get("human_review_decision", ""),
            r.get("candidate_readiness", ""),
        )
        for r in rows
    )
    lang_counts = Counter(r.get("language", "") for r in rows)
    intent_counts = Counter(f"{r.get('intent_id', '')}:{r.get('intent_label', '')}" for r in rows)
    provider_counts = Counter(r.get("source_provider", "") for r in rows)
    nd_flagged_rows = sum(
        1 for r in rows if int((r.get("near_duplicate_pair_count") or "0").strip() or 0) > 0
    )

    strata_counts = Counter((r.get("intent_id", ""), r.get("language", "")) for r in rows)

    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "raw_path": str(raw_path),
        "row_count": len(rows),
        "column_count": len(columns),
        "unique_sample_ids": len(id_counts),
        "missing_columns": missing_cols,
        "extra_columns": extra_cols,
        "malformed_rows": malformed_rows,
        "duplicate_sample_ids": dup_ids,
        "invalid_intent_mappings": invalid_intents,
        "invalid_languages": invalid_langs,
        "empty_required_fields": empty_required,
        "missing_context_for_i09_i10": missing_context,
        "exact_duplicate_full_key_count": len(exact_dups),
        "exact_duplicate_full_key_groups": exact_dups,
        "target_text_only_duplicate_group_count": len(text_only_dups),
        "target_text_only_duplicate_groups": text_only_dups,
        "near_duplicate_threshold": near_dup_threshold,
        "detected_near_duplicate_pair_count": len(near_dup_pairs),
        "detected_near_duplicate_pairs": near_dup_pairs,
        "raw_near_duplicate_flagged_row_count": nd_flagged_rows,
        "status_breakdown": {
            "|".join(k): v for k, v in sorted(statuses.items())
        },
        "language_counts": dict(sorted(lang_counts.items())),
        "intent_counts": dict(sorted(intent_counts.items())),
        "provider_counts": dict(sorted(provider_counts.items())),
        "stratum_count": len(strata_counts),
        "min_stratum_size": min(strata_counts.values()) if strata_counts else 0,
        "max_stratum_size": max(strata_counts.values()) if strata_counts else 0,
        "structural_validation_passed": not (
            missing_cols
            or malformed_rows
            or dup_ids
            or invalid_intents
            or invalid_langs
            or empty_required
            or missing_context
        ),
        "note": "Structural validation does NOT constitute human label approval. Data remains LLM_GENERATED_UNREVIEWED.",
    }
    return report


def write_validation_reports(
    report: dict[str, Any],
    output_dir: Path = PROCESSED_DIR,
) -> tuple[Path, Path]:
    """Write machine-readable JSON and human-readable Markdown validation reports."""
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "validation_report.json"
    md_path = output_dir / "data_quality_audit_report.md"

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    lines = [
        "# Shakti Phase 1 — Candidate Dataset Validation & Quality Audit",
        "",
        f"- **Generated (UTC):** `{report['generated_at_utc']}`",
        f"- **Raw file:** `{report['raw_path']}`",
        f"- **Rows / Columns:** `{report['row_count']}` rows × `{report['column_count']}` columns",
        f"- **Unique `sample_id`s:** `{report['unique_sample_ids']}`",
        f"- **Structural Validation Passed:** `{report['structural_validation_passed']}`",
        "- **Human Approval Status:** `PENDING` (`LLM_GENERATED_UNREVIEWED` / `CANDIDATE_ONLY_NOT_APPROVED`)",
        "",
        "## Structural Checks",
        f"- Missing columns: `{len(report['missing_columns'])}`",
        f"- Extra columns: `{len(report['extra_columns'])}`",
        f"- Malformed rows: `{len(report['malformed_rows'])}`",
        f"- Duplicate `sample_id`s: `{len(report['duplicate_sample_ids'])}`",
        f"- Invalid intent mappings: `{len(report['invalid_intent_mappings'])}`",
        f"- Invalid languages: `{len(report['invalid_languages'])}`",
        f"- Empty required fields: `{len(report['empty_required_fields'])}`",
        f"- Missing context/conversation/turn for `I09`/`I10`: `{len(report['missing_context_for_i09_i10'])}`",
        "",
        "## Duplicate & Leakage Findings",
        f"- Exact duplicates (`text` + `context` + `language`): `{report['exact_duplicate_full_key_count']}` groups",
        f"- Repeated target text across different contexts (`text_original` + `language`): `{report['target_text_only_duplicate_group_count']}` groups",
        f"- Near-duplicate pairs detected (≥`{int(report['near_duplicate_threshold'] * 100)}%` char similarity within intent+lang): `{report['detected_near_duplicate_pair_count']}` pairs",
        f"- Rows with `near_duplicate_pair_count > 0` in raw metadata: `{report['raw_near_duplicate_flagged_row_count']}`",
        "",
        "## Distributions",
        f"- **Languages:** `{report['language_counts']}`",
        f"- **Strata (`I01`–`I12` × 3 langs):** `{report['stratum_count']}` strata (min `{report['min_stratum_size']}`, max `{report['max_stratum_size']}`)",
        f"- **Providers:** `{report['provider_counts']}`",
        "",
        "## Caveat",
        report["note"],
        "",
    ]
    md_path.write_text("\n".join(lines), encoding="utf-8")
    return json_path, md_path


if __name__ == "__main__":
    rep = validate_dataset()
    j_path, m_path = write_validation_reports(rep)
    print(f"Validation complete. Passed={rep['structural_validation_passed']}")
    print(f"JSON: {j_path}")
    print(f"MD:   {m_path}")
