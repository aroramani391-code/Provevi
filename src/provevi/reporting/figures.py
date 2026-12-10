"""Regenerate the paper's figures from raw metric files.

Each figure is a thin wrapper around a matplotlib call. In the real
pipeline these are driven by scripts/13_export_paper_results.py.
"""

from __future__ import annotations

from pathlib import Path
from typing import Mapping


def temporal_degradation(path: str | Path, f1_by_month: Mapping[str, dict[str, float]]) -> None:
    import matplotlib.pyplot as plt

    Path(path).parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(6, 3))
    months = sorted(next(iter(f1_by_month.values())).keys())
    for method, series in f1_by_month.items():
        ax.plot(months, [series[m] for m in months], marker="o", label=method)
    ax.set_xlabel("Test month, 2020"); ax.set_ylabel("F1 (%)")
    ax.set_title("Temporal degradation, BODMAS")
    ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(path, dpi=180); plt.close(fig)


def reliability_diagram(path: str | Path, bins: list[tuple[float, float]], method: str) -> None:
    import matplotlib.pyplot as plt

    Path(path).parent.mkdir(parents=True, exist_ok=True)
    conf = [b[0] for b in bins]; acc = [b[1] for b in bins]
    fig, ax = plt.subplots(figsize=(4, 4))
    ax.plot([0, 1], [0, 1], "--", color="grey", label="perfect calibration")
    ax.plot(conf, acc, marker="o", label=method)
    ax.set_xlabel("Predicted confidence"); ax.set_ylabel("Empirical accuracy")
    ax.legend(); fig.tight_layout(); fig.savefig(path, dpi=180); plt.close(fig)
