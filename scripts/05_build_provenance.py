#!/usr/bin/env python
"""Build the file-offset provenance map and region partition for every sample."""
from __future__ import annotations

import argparse
from pathlib import Path

from provevi.settings import load_settings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, type=Path)
    args = ap.parse_args()
    cfg = load_settings(args.config)
    interim = Path(cfg.get("paths.interim", "data/interim")) / "recovery"
    processed = Path(cfg.get("paths.processed", "data/processed")) / "provenance"
    processed.mkdir(parents=True, exist_ok=True)
    # The full walk/build implementation is in provevi.provenance.*;
    # this scaffold script wires the files but does not run them.
    print(f"[provenance] input dir : {interim}")
    print(f"[provenance] output dir: {processed}")
    print("[provenance] NOTE: illustrative — plug in recovery outputs to populate.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
