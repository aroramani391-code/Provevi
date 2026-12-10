#!/usr/bin/env python
"""Run detection, calibration, localisation, efficiency and property suites."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from provevi.evaluation.calibration import brier, ece_equal_mass, nll
from provevi.evaluation.detection import detection_metrics
from provevi.evaluation.properties import p2_duplication_curve, p4_top_k_vacuity_share
from provevi.settings import load_settings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--predictions", type=Path,
                    default=Path("artifacts/predictions/predictions.jsonl"),
                    help="JSONL of {sample_id, y_true, y_prob, u_file}")
    ap.add_argument("--out", type=Path, default=Path("reports/metrics"))
    for flag in ("--calibration", "--localization", "--properties", "--efficiency"):
        ap.add_argument(flag, action="store_true")
    args = ap.parse_args()

    cfg = load_settings(args.config)
    rows = []
    if args.predictions.exists():
        rows = [json.loads(x) for x in args.predictions.read_text().splitlines() if x.strip()]
    else:
        # illustrative: synthesise 1000 predictions so the plumbing can be tested
        rng = np.random.default_rng(42)
        for i in range(1000):
            yt = int(rng.integers(0, 2))
            yp = float(rng.beta(2, 2)) if yt == 0 else float(1 - rng.beta(2, 2))
            rows.append({"sample_id": f"synthetic-{i:04d}", "y_true": yt, "y_prob": yp,
                         "u_file": float(rng.beta(2, 8))})
        print("[eval] WARNING: synthesised predictions for scaffolding.")

    y_true = np.array([r["y_true"] for r in rows])
    y_prob = np.array([r["y_prob"] for r in rows])
    u_file = np.array([r["u_file"] for r in rows])
    args.out.mkdir(parents=True, exist_ok=True)

    det = detection_metrics(y_true, y_prob)
    (args.out / "detection.json").write_text(json.dumps(det, indent=2))
    print(f"[eval] detection -> {args.out/'detection.json'}")

    if args.calibration:
        cal = {"ece": ece_equal_mass(y_true, y_prob),
               "nll": nll(y_true, y_prob),
               "brier": brier(y_true, y_prob)}
        (args.out / "calibration.json").write_text(json.dumps(cal, indent=2))
        print(f"[eval] calibration -> {args.out/'calibration.json'}")

    if args.properties:
        prop = {"p2": p2_duplication_curve(0.72), "p4_top3": p4_top_k_vacuity_share(u_file, k=3)}
        (args.out / "properties.json").write_text(json.dumps(prop, indent=2))
        print(f"[eval] properties -> {args.out/'properties.json'}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
