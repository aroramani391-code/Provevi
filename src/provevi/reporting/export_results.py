"""Export machine-readable results in CSV/JSON/Markdown."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any


def export_detection_table(path: str | Path, rows: list[dict[str, Any]]) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    keys = list(rows[0].keys()) if rows else []
    with Path(path).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def export_bundle(base_dir: str | Path, payload: dict[str, Any]) -> list[Path]:
    base = Path(base_dir); base.mkdir(parents=True, exist_ok=True)
    out: list[Path] = []
    for name, obj in payload.items():
        p = base / f"{name}.json"
        p.write_text(json.dumps(obj, indent=2, default=str), encoding="utf-8")
        out.append(p)
    return out
