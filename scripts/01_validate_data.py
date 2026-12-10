#!/usr/bin/env python
"""Validate SHA-256 of files under data/raw/ against the committed manifests."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from provevi.data.manifests import read_manifest, verify
from provevi.settings import load_settings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--manifest", type=Path, required=False,
                    help="override: point at a single manifest file")
    args = ap.parse_args()

    cfg = load_settings(args.config)
    raw_root = Path(cfg.get("paths.raw", "data/raw"))
    manifest_dir = Path(cfg.get("paths.manifests", "data/manifests")) / "sha256"

    manifests = [args.manifest] if args.manifest else sorted(manifest_dir.glob("*.sha256"))
    if not manifests:
        print(f"[validate] no manifests under {manifest_dir}", file=sys.stderr)
        return 2

    failures = 0
    for mpath in manifests:
        print(f"[validate] {mpath}")
        entries = read_manifest(mpath)
        bad = verify(raw_root, entries)
        for rel, why in bad:
            print(f"  FAIL {rel}  ({why})")
        failures += len(bad)
    print(f"[validate] {failures} failures across {len(manifests)} manifests")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
