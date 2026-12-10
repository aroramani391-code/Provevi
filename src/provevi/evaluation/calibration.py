"""Calibration metrics: ECE (10 equal-mass bins), NLL, Brier, AURC."""

from __future__ import annotations

import numpy as np


def ece_equal_mass(y_true: np.ndarray, y_prob: np.ndarray, n_bins: int = 10) -> float:
    order = np.argsort(y_prob)
    y_true = y_true[order]
    y_prob = y_prob[order]
    n = len(y_prob)
    bin_edges = np.linspace(0, n, n_bins + 1, dtype=int)
    err = 0.0
    for i in range(n_bins):
        lo, hi = bin_edges[i], bin_edges[i + 1]
        if hi <= lo:
            continue
        p = y_prob[lo:hi].mean()
        a = y_true[lo:hi].mean()
        err += (hi - lo) / n * abs(p - a)
    return float(err)


def nll(y_true: np.ndarray, y_prob: np.ndarray, eps: float = 1e-12) -> float:
    p = np.clip(y_prob, eps, 1 - eps)
    return float(-(y_true * np.log(p) + (1 - y_true) * np.log(1 - p)).mean())


def brier(y_true: np.ndarray, y_prob: np.ndarray) -> float:
    return float(((y_prob - y_true) ** 2).mean())


def aurc(y_true: np.ndarray, y_prob: np.ndarray, confidence: np.ndarray) -> float:
    """Area under the risk-coverage curve."""
    order = np.argsort(-confidence)
    y_true, y_prob = y_true[order], y_prob[order]
    y_pred = (y_prob >= 0.5).astype(int)
    errors = (y_pred != y_true).astype(float)
    n = len(errors)
    cum_err = np.cumsum(errors) / np.arange(1, n + 1)
    coverages = np.arange(1, n + 1) / n
    return float(np.trapz(cum_err, coverages))
