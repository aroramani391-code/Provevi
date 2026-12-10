"""Aggregate per-seed metric files into mean ± std + 95 % bootstrap CI + Cohen's d."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from statistics import mean, pstdev

import numpy as np


@dataclass
class Aggregated:
    name: str
    mean: float
    std: float
    ci_low: float
    ci_high: float
    n_seeds: int


def bootstrap_ci(values: list[float], resamples: int = 1000, level: float = 0.95, seed: int = 0) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    arr = np.asarray(values, dtype=float)
    if len(arr) == 0:
        return 0.0, 0.0
    boots = [rng.choice(arr, size=len(arr), replace=True).mean() for _ in range(resamples)]
    lo, hi = np.percentile(boots, [(1 - level) / 2 * 100, (1 + level) / 2 * 100])
    return float(lo), float(hi)


def cohens_d(a: list[float], b: list[float]) -> float:
    a_arr, b_arr = np.asarray(a), np.asarray(b)
    n_a, n_b = len(a_arr), len(b_arr)
    s_pooled = np.sqrt(((n_a - 1) * a_arr.var(ddof=1) + (n_b - 1) * b_arr.var(ddof=1)) / max(1, n_a + n_b - 2))
    return float((a_arr.mean() - b_arr.mean()) / s_pooled) if s_pooled else 0.0


def aggregate_runs(per_seed_paths: list[str | Path], metric: str) -> Aggregated:
    values = []
    for p in per_seed_paths:
        obj = json.loads(Path(p).read_text(encoding="utf-8"))
        values.append(float(obj[metric]))
    lo, hi = bootstrap_ci(values)
    return Aggregated(
        name=metric,
        mean=mean(values),
        std=pstdev(values),
        ci_low=lo, ci_high=hi,
        n_seeds=len(values),
    )
