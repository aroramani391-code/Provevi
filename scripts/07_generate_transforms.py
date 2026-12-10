#!/usr/bin/env python
"""Generate ProvEdit transformations for train or test pool (disjoint seeds)."""
from __future__ import annotations

import argparse
from pathlib import Path

from provevi.settings import load_settings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, type=Path)
    args = ap.parse_args()
    cfg = load_settings(args.config)
    name = cfg.get("transform_pool.name")
    seeds = cfg.get("transform_pool.seeds")
    classes = cfg.get("transform_pool.edit_classes")
    print(f"[transforms] pool={name} seeds={seeds} classes={len(classes)}")
    out = Path("data/processed/transformations") / name
    out.mkdir(parents=True, exist_ok=True)
    (out / "README.txt").write_text(
        f"Illustrative transform pool '{name}' — seeds {seeds}, {len(classes)} edit classes.\n",
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
