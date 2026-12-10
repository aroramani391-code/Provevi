"""Inference-efficiency breakdown (Table 9(a) in revised manuscript)."""

from __future__ import annotations

import time
from contextlib import contextmanager
from dataclasses import dataclass


@dataclass
class EfficiencyBreakdown:
    params_millions: float
    preprocessing_ms: float
    encoder_forward_ms: float
    fusion_ms: float
    batch1_latency_ms: float
    throughput_bs64_sps: float


@contextmanager
def timer():
    t = time.perf_counter()
    out = {}
    yield out
    out["elapsed_ms"] = (time.perf_counter() - t) * 1000
