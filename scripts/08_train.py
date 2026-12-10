#!/usr/bin/env python
"""Train one seed of ProvEvi under the given experiment config."""
from __future__ import annotations

import argparse
from pathlib import Path

from provevi.reporting.run_card import RunCard, write as write_run_card
from provevi.settings import load_settings
from provevi.training.seed import seed_everything


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--seed", type=int, default=13)
    ap.add_argument("--run-dir", type=Path, default=Path("experiments/temporal/seed-13"))
    args = ap.parse_args()

    cfg = load_settings(args.config)
    seed_everything(args.seed)
    args.run_dir.mkdir(parents=True, exist_ok=True)
    card = RunCard(run_id=args.run_dir.name, seed=args.seed, config_snapshot=cfg.to_dict())
    card.finalise()
    write_run_card(args.run_dir / "run_card.json", card)
    print(f"[train] (scaffold) wrote run card to {args.run_dir/'run_card.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
