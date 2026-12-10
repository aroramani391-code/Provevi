#!/usr/bin/env python
"""Run the single-factor ablation suite from configs/experiments/ablations.yaml."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from provevi.settings import load_settings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--out", type=Path, default=Path("reports/metrics/ablations.json"))
    args = ap.parse_args()
    cfg = load_settings(args.config)
    variants = cfg.get("variants", [])
    # Scaffold: dump variant ids and overrides for later execution.
    payload = [{"id": v["id"], "overrides": v.get("overrides", {})} for v in variants]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[ablations] queued {len(payload)} variants -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
