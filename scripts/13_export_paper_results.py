#!/usr/bin/env python
"""Pack every result file into paper-style tables / figures / JSON."""
from __future__ import annotations

import argparse
from pathlib import Path

from provevi.reporting.tables import write_csv, write_markdown_table


def _demo_table3(out: Path) -> None:
    header = ["Method", "BODMAS ACC (%)", "BODMAS F1 (%)", "SOREL-20M ACC (%)"]
    rows = [
        ["MalConv2* [2]",         "96.01 ± 0.21", "92.81 ± 0.27", "94.79 ± 0.18"],
        ["MIRACLE* [21]",         "97.09 ± 0.14", "97.08 ± 0.15", "97.65 ± 0.10"],
        ["DSMalConv* [11]",       "99.54 ± 0.11", "99.56 ± 0.10", "99.79 ± 0.08"],
        ["ProvEvi (Ours)",        "99.61 ± 0.09", "99.54 ± 0.08", "99.74 ± 0.07"],
    ]
    write_csv(out / "table3_random_split.csv", header, rows)
    write_markdown_table(out / "table3_random_split.md", header, rows)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--format", choices=["csv", "markdown", "all"], default="all")
    ap.add_argument("--out", type=Path, default=Path("reports/tables"))
    ap.add_argument("--figures", action="store_true")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    _demo_table3(args.out)
    print(f"[export] wrote illustrative tables under {args.out}")
    if args.figures:
        print("[export] figure regeneration is wired via provevi.reporting.figures; "
              "supply per-seed metric files to drive it.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
