#!/usr/bin/env python
"""Fit split-conformal thresholds at the nominal α values from the config."""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

from provevi.calibration.conformal import fit
from provevi.calibration.thresholds import save
from provevi.settings import load_settings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--scores", type=Path, default=Path("artifacts/predictions/calibration_scores.npy"))
    ap.add_argument("--out", type=Path, default=Path("artifacts/calibration/thresholds.json"))
    args = ap.parse_args()

    cfg = load_settings(args.config)
    nominal_alphas = cfg.get("metrics.conformal.report_coverage_at", [0.20, 0.10, 0.05])
    if args.scores.exists():
        scores = np.load(args.scores)
    else:
        # illustrative: synthetic scores so the script completes end-to-end
        scores = np.random.default_rng(13).beta(a=2.0, b=8.0, size=5000)
        print("[conformal] WARNING: using synthetic scores — supply real calibration scores for a real run.")
    thresholds = {f"alpha_{a:.2f}": fit(scores, 1 - a) for a in nominal_alphas}
    save(thresholds, args.out)
    print(f"[conformal] wrote {len(thresholds)} thresholds -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
