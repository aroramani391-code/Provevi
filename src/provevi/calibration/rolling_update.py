"""Monthly rolling recalibration (Section 6.3.1).

Uses 500 labelled samples per month (lagged-label regime; see paper
Section 6.3.1 for operational justification). This module intentionally
*does not* use test-month labels for anything other than reporting; it uses
labels that would become available in a realistic triage lag.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from provevi.calibration.conformal import ConformalThreshold, fit


@dataclass
class RollingConfig:
    samples_per_month: int = 500
    alpha: float = 0.10
    aci_gamma: float = 0.01   # Gibbs & Candès (2021) step size


def recalibrate_monthly(
    scores_by_month: dict[str, np.ndarray],
    cfg: RollingConfig,
) -> dict[str, ConformalThreshold]:
    out: dict[str, ConformalThreshold] = {}
    for month, s in scores_by_month.items():
        subset = s[: cfg.samples_per_month]
        out[month] = fit(subset, alpha=cfg.alpha)
    return out


def aci_update(prev: ConformalThreshold, observed_coverage: float, cfg: RollingConfig) -> ConformalThreshold:
    """Adaptive conformal inference (ACI): shift α by γ·(cov − (1−α))."""
    new_alpha = max(1e-4, min(1.0 - 1e-4, prev.alpha + cfg.aci_gamma * (observed_coverage - (1 - prev.alpha))))
    return ConformalThreshold(alpha=new_alpha, tau=prev.tau, n_cal=prev.n_cal)
