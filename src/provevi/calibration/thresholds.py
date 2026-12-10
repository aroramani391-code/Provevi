"""Serialise/deserialise per-protocol conformal thresholds."""

from __future__ import annotations

import json
from pathlib import Path

from provevi.calibration.conformal import ConformalThreshold


def save(thresholds: dict[str, ConformalThreshold], path: str | Path) -> None:
    out = {k: {"alpha": v.alpha, "tau": v.tau, "n_cal": v.n_cal} for k, v in thresholds.items()}
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(out, indent=2), encoding="utf-8")


def load(path: str | Path) -> dict[str, ConformalThreshold]:
    obj = json.loads(Path(path).read_text(encoding="utf-8"))
    return {k: ConformalThreshold(alpha=v["alpha"], tau=v["tau"], n_cal=v["n_cal"]) for k, v in obj.items()}
