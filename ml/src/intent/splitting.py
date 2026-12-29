"""Deterministic, leakage-safe group-stratified train/val/test splitting.

Groups together:
1. All turns sharing the same `conversation_id`.
2. All rows sharing the same normalized exact target text (`text_original` + `language`).
3. All near-duplicate pairs (>= threshold char similarity within same intent + language).
"""

from __future__ import annotations

import json
import random
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import pandas as pd

from ml.src.intent.constants import PROCESSED_DIR, RANDOM_SEED
from ml.src.intent.preprocessing import normalize_for_dedupe
from ml.src.intent.validate_dataset import find_near_duplicate_pairs


class _UnionFind:
    def __init__(self, items: list[str]) -> None:
        self.parent = {x: x for x in items}

    def find(self, x: str) -> str:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: str, b: str) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            if ra < rb:
                self.parent[rb] = ra
            else:
                self.parent[ra] = rb


def assign_leakage_groups(
    rows: list[dict[str, str]],
    near_dup_threshold: float = 0.90,
) -> dict[str, str]:
    """Return mapping sample_id -> canonical leakage group_id."""
    ids = [r["sample_id"] for r in rows]
    uf = _UnionFind(ids)

    # 1. Group by conversation_id
    conv_map: dict[str, str] = {}
    for r in rows:
        cid = (r.get("conversation_id") or "").strip()
        if cid:
            if cid in conv_map:
                uf.union(conv_map[cid], r["sample_id"])
            else:
                conv_map[cid] = r["sample_id"]

    # 2. Group by normalized exact target text + language
    text_map: dict[tuple[str, str], str] = {}
    for r in rows:
        key = (normalize_for_dedupe(r.get("text_original")), (r.get("language") or "").strip())
        if key[0]:
            if key in text_map:
                uf.union(text_map[key], r["sample_id"])
            else:
                text_map[key] = r["sample_id"]

    # 3. Group by near-duplicate pairs
    nd_pairs = find_near_duplicate_pairs(rows, threshold=near_dup_threshold)
    for p in nd_pairs:
        uf.union(p["sample_id_A"], p["sample_id_B"])

    return {sid: uf.find(sid) for sid in ids}


def create_stratified_group_splits(
    df: pd.DataFrame,
    train_ratio: float = 0.70,
    val_ratio: float = 0.15,
    test_ratio: float = 0.15,
    random_seed: int = RANDOM_SEED,
    near_dup_threshold: float = 0.90,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Assign each row to train / val / test with group integrity & stratum balance."""
    if abs((train_ratio + val_ratio + test_ratio) - 1.0) > 1e-6:
        raise ValueError("Split ratios must sum to 1.0")

    rows = df.astype(object).where(df.notna(), "").astype(str).to_dict(orient="records")
    group_map = assign_leakage_groups(rows, near_dup_threshold=near_dup_threshold)

    groups: dict[str, list[dict[str, str]]] = defaultdict(list)
    for r in rows:
        groups[group_map[r["sample_id"]]].append(r)

    # Sort groups deterministically, larger groups first for better balance
    rng = random.Random(random_seed)
    group_items = list(groups.items())
    rng.shuffle(group_items)
    group_items.sort(key=lambda kv: (-len(kv[1]), kv[0]))

    ratios = {"train": train_ratio, "val": val_ratio, "test": test_ratio}
    total_n = len(rows)
    target_total = {s: total_n * r for s, r in ratios.items()}

    # Target per (intent_id, language) stratum
    stratum_totals = Counter((r["intent_id"], r["language"]) for r in rows)
    stratum_assigned: dict[str, Counter[tuple[str, str]]] = {
        s: Counter() for s in ratios
    }
    split_sizes: dict[str, int] = {s: 0 for s in ratios}
    split_of_sample: dict[str, str] = {}

    for _gid, members in group_items:
        g_strata = Counter((m["intent_id"], m["language"]) for m in members)
        best_split = None
        best_score = None
        for s in ("train", "val", "test"):
            # Minimize normalized stratum shortfall + total shortfall penalty
            stratum_penalty = 0.0
            for st, cnt in g_strata.items():
                target_st = stratum_totals[st] * ratios[s]
                after = stratum_assigned[s][st] + cnt
                stratum_penalty += max(0.0, after - target_st) / max(1.0, target_st)
            total_penalty = max(
                0.0, (split_sizes[s] + len(members)) - target_total[s]
            ) / max(1.0, target_total[s])
            score = (stratum_penalty + 0.5 * total_penalty, split_sizes[s] / max(1.0, target_total[s]))
            if best_score is None or score < best_score:
                best_score = score
                best_split = s
        assert best_split is not None
        for m in members:
            split_of_sample[m["sample_id"]] = best_split
        split_sizes[best_split] += len(members)
        for st, cnt in g_strata.items():
            stratum_assigned[best_split][st] += cnt

    out = df.copy()
    out["leakage_group_id"] = out["sample_id"].map(group_map)
    out["split"] = out["sample_id"].map(split_of_sample)

    leakage_audit = verify_no_leakage(out, near_dup_threshold=near_dup_threshold)
    summary = {
        "random_seed": random_seed,
        "ratios": ratios,
        "near_dup_threshold": near_dup_threshold,
        "total_rows": total_n,
        "total_groups": len(groups),
        "split_counts": {k: int((out["split"] == k).sum()) for k in ("train", "val", "test")},
        "leakage_audit": leakage_audit,
    }
    return out, summary


def verify_no_leakage(df_split: pd.DataFrame, near_dup_threshold: float = 0.90) -> dict[str, Any]:
    """Assert zero leakage across splits by conversation, exact target text, or near-dup."""
    rows = df_split.astype(object).where(df_split.notna(), "").astype(str).to_dict(orient="records")

    conv_splits: dict[str, set[str]] = defaultdict(set)
    text_splits: dict[tuple[str, str], set[str]] = defaultdict(set)
    group_splits: dict[str, set[str]] = defaultdict(set)
    sample_split: dict[str, str] = {}

    for r in rows:
        sp = r["split"]
        sample_split[r["sample_id"]] = sp
        group_splits[r["leakage_group_id"]].add(sp)
        cid = r.get("conversation_id", "").strip()
        if cid:
            conv_splits[cid].add(sp)
        t_norm = normalize_for_dedupe(r.get("text_original"))
        if t_norm:
            text_splits[(t_norm, r["language"])].add(sp)

    cross_group = [k for k, v in group_splits.items() if len(v) > 1]
    cross_conv = [k for k, v in conv_splits.items() if len(v) > 1]
    cross_text = [f"{k[1]}:{k[0]}" for k, v in text_splits.items() if len(v) > 1]

    nd_pairs = find_near_duplicate_pairs(rows, threshold=near_dup_threshold)
    cross_nd = [
        p for p in nd_pairs if sample_split[p["sample_id_A"]] != sample_split[p["sample_id_B"]]
    ]

    return {
        "passed": not (cross_group or cross_conv or cross_text or cross_nd),
        "cross_split_group_count": len(cross_group),
        "cross_split_conversation_count": len(cross_conv),
        "cross_split_exact_text_count": len(cross_text),
        "cross_split_near_duplicate_count": len(cross_nd),
    }


def save_splits(
    df_split: pd.DataFrame,
    summary: dict[str, Any],
    output_dir: Path = PROCESSED_DIR,
) -> tuple[Path, Path]:
    """Save provisional split CSV and summary JSON."""
    output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = output_dir / "shakti_phase1_provisional_splits.csv"
    summary_path = output_dir / "provisional_split_summary.json"
    df_split.to_csv(csv_path, index=False, encoding="utf-8")
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return csv_path, summary_path
