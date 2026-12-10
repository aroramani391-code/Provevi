#!/usr/bin/env python
"""Build byte raster + CFG features + per-region tensors; write sample index."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from provevi.settings import load_settings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, type=Path)
    args = ap.parse_args()
    cfg = load_settings(args.config)
    processed = Path(cfg.get("paths.processed", "data/processed"))
    index_path = processed / "sample_index.jsonl"
    index_path.parent.mkdir(parents=True, exist_ok=True)
    # Scaffold: write an empty index that scripts/08_train.py can read.
    index_path.write_text("", encoding="utf-8")
    print(f"[representations] wrote index stub -> {index_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
