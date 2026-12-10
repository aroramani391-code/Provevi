#!/usr/bin/env python
"""Build random, temporal, or family-holdout splits."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from provevi.data.split_builder import SplitConfig, build_family_holdout, build_random, build_temporal, write_split
from provevi.settings import load_settings


def _read_labels(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--seed", type=int, default=13)
    args = ap.parse_args()

    cfg = load_settings(args.config)
    dataset = cfg.get("dataset.name")
    protocol = cfg.get("dataset.split_protocol")
    label_file = Path(cfg.get("dataset.label_file"))
    records = _read_labels(label_file)

    sc = SplitConfig(protocol=protocol, seed=args.seed)
    if protocol == "random":
        sc.ratios = cfg.get("split.ratios")
        out = build_random(records, sc)
    elif protocol == "temporal":
        sc.temporal_cut = cfg.get("split.temporal_cut")
        out = build_temporal(records, sc)
    elif protocol == "family_holdout":
        fam_file = Path(cfg.get("dataset.family_list_file"))
        sc.holdout_families = [l.strip() for l in fam_file.read_text().splitlines()
                               if l.strip() and not l.startswith("#")]
        out = build_family_holdout(records, sc)
    else:
        raise ValueError(f"unknown protocol: {protocol}")

    manifest_dir = Path("data/manifests/splits")
    manifest_dir.mkdir(parents=True, exist_ok=True)
    out_path = manifest_dir / f"{dataset}_{protocol}.jsonl"
    write_split(out_path, out)
    print(f"[splits] wrote {len(out)} records -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
