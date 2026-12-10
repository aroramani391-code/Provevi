#!/usr/bin/env python
"""Run Ghidra (primary) and Radare2 (secondary) over every sample."""
from __future__ import annotations

import argparse
from pathlib import Path

from provevi.recovery.recovery_runner import run_both
from provevi.settings import load_settings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--dataset", required=False)
    args = ap.parse_args()

    cfg = load_settings(args.config)
    raw = Path(cfg.get("paths.raw", "data/raw"))
    interim = Path(cfg.get("paths.interim", "data/interim"))
    audit = Path(cfg.get("recovery.log_dir", "artifacts/provenance_audits"))

    ds_dirs = [raw / args.dataset] if args.dataset else [p for p in raw.iterdir() if p.is_dir()]
    for ds_dir in ds_dirs:
        for pe in ds_dir.rglob("*.bin"):
            out_dir = interim / "recovery" / pe.relative_to(raw).with_suffix("")
            run_both(pe, out_dir, audit)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
