"""Build random / temporal / family-holdout splits deterministically.

The builder is deliberately simple: a split is a function of the full label
file plus a split_seed. Every record carries ``split_protocol`` so downstream
code cannot mix protocols accidentally.
"""

from __future__ import annotations

import json
import random
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Iterable


@dataclass
class SplitConfig:
    protocol: str                        # random | temporal | family_holdout | operational
    seed: int = 13
    ratios: dict[str, float] | None = None   # for random
    temporal_cut: str | None = None          # YYYY-MM-DD, for temporal
    holdout_families: list[str] | None = None  # for family_holdout
    n_cal: int = 5000


def _stratify(records: list[dict], ratios: dict[str, float], seed: int) -> dict[str, list[dict]]:
    rng = random.Random(seed)
    by_label: dict[str, list[dict]] = defaultdict(list)
    for r in records:
        by_label[str(r.get("label"))].append(r)
    out: dict[str, list[dict]] = {k: [] for k in ratios}
    for _, bucket in by_label.items():
        rng.shuffle(bucket)
        n = len(bucket)
        start = 0
        for i, (split_name, frac) in enumerate(ratios.items()):
            end = n if i == len(ratios) - 1 else start + int(frac * n)
            out[split_name].extend(bucket[start:end])
            start = end
    return out


def build_random(records: list[dict], cfg: SplitConfig) -> list[dict]:
    assert cfg.ratios, "random split requires ratios"
    split = _stratify(records, cfg.ratios, cfg.seed)
    annotated = []
    for name, bucket in split.items():
        for r in bucket:
            r = {**r, "split": name, "split_protocol": "random"}
            annotated.append(r)
    return annotated


def build_temporal(records: list[dict], cfg: SplitConfig) -> list[dict]:
    assert cfg.temporal_cut, "temporal split requires temporal_cut"
    cut = date.fromisoformat(cfg.temporal_cut)
    train, test = [], []
    for r in records:
        fs = r.get("first_seen")
        if not fs:
            continue
        d = date.fromisoformat(fs)
        bucket = train if d < cut else test
        bucket.append({**r, "split": "train" if bucket is train else "test", "split_protocol": "temporal"})
    # calibration uses the last 30 days before the cut
    cal_window = sorted((r for r in train if _days_before(r, cut) <= 30),
                        key=lambda x: x.get("first_seen"))
    cal = cal_window[-cfg.n_cal:]
    cal_ids = {r["sample_id"] for r in cal}
    for r in train:
        if r["sample_id"] in cal_ids:
            r["split"] = "calibration"
    return train + test


def _days_before(r: dict, cut: date) -> int:
    return (cut - date.fromisoformat(r["first_seen"])).days


def build_family_holdout(records: list[dict], cfg: SplitConfig) -> list[dict]:
    assert cfg.holdout_families is not None, "family_holdout needs holdout_families"
    held = set(cfg.holdout_families)
    out = []
    for r in records:
        fam = r.get("family_id")
        split = "test" if fam in held else "train"
        out.append({**r, "split": split, "split_protocol": "family_holdout"})
    return out


def write_split(path: str | Path, records: Iterable[dict]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
