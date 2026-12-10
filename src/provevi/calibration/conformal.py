"""Split-conformal threshold τ̂ (equations 28-29)."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class ConformalThreshold:
    alpha: float
    tau: float
    n_cal: int


def fit(scores: np.ndarray, alpha: float) -> ConformalThreshold:
    """Fit a one-sided split-conformal threshold on ``scores`` (higher = more suspicious)."""
    if scores.ndim != 1:
        raise ValueError("scores must be 1-D")
    n = scores.shape[0]
    k = int(np.ceil(n * (1.0 - alpha)))
    k = min(max(k, 1), n)
    tau = float(np.sort(scores)[k - 1])
    return ConformalThreshold(alpha=alpha, tau=tau, n_cal=n)


def coverage(scores_test: np.ndarray, thr: ConformalThreshold) -> float:
    return float((scores_test <= thr.tau).mean())


def selective_accuracy(y_true: np.ndarray, y_pred: np.ndarray, scores: np.ndarray,
                       thr: ConformalThreshold) -> float:
    retained = scores <= thr.tau
    if not retained.any():
        return 0.0
    return float((y_true[retained] == y_pred[retained]).mean())
