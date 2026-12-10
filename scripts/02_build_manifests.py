#!/usr/bin/env python
"""Walk data/raw/<dataset>/ and emit SHA-256 manifests."""
from __future__ import annotations

import argparse
from pathlib import Path

from provevi.data.manifests import sha256_of_file
from provevi.settings import load_settings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--datasets", nargs="+", default=None,
                    help="limit to listed dataset names")
    args = ap.parse_args()

    cfg = load_settings(args.config)
    raw = Path(cfg.get("paths.raw", "data/raw"))
    out = Path(cfg.get("paths.manifests", "data/manifests")) / "sha256"
    out.mkdir(parents=True, exist_ok=True)

    for ds_dir in sorted(p for p in raw.iterdir() if p.is_dir()):
        if args.datasets and ds_dir.name not in args.datasets:
            continue
        files = sorted(p for p in ds_dir.rglob("*") if p.is_file())
        manifest = out / f"{ds_dir.name}.sha256"
        with manifest.open("w", encoding="utf-8") as f:
            for p in files:
                f.write(f"{sha256_of_file(p)}  {p.relative_to(raw)}\n")
        print(f"[manifest] {manifest}  ({len(files)} files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
