"""Localisation metrics (Tables 7, 7(b), 7(c))."""

from __future__ import annotations

import numpy as np


def average_precision(y_true: np.ndarray, scores: np.ndarray) -> float:
    """Classical binary AP (area under PR curve) computed with the scikit API."""
    from sklearn.metrics import average_precision_score
    return float(average_precision_score(y_true, scores))


def iou_at_threshold(predicted: np.ndarray, truth: np.ndarray, thr: float = 0.5) -> float:
    pred_mask = predicted >= thr
    inter = (pred_mask & truth).sum()
    union = (pred_mask | truth).sum()
    return float(inter / union) if union else 0.0


def false_positive_untouched(predicted: np.ndarray, touched_mask: np.ndarray, thr: float = 0.5) -> float:
    """Share of untouched regions whose κ(r) exceeds the threshold."""
    untouched = ~touched_mask
    if not untouched.any():
        return 0.0
    return float(((predicted >= thr) & untouched).sum() / untouched.sum())


def iou_distribution(predicted: np.ndarray, truth: np.ndarray) -> dict[str, float]:
    ious = []
    for p, t in zip(predicted, truth):
        pm = p >= 0.5
        inter = (pm & t).sum()
        union = (pm | t).sum()
        ious.append(inter / union if union else 0.0)
    arr = np.asarray(ious, dtype=float)
    return {
        "p05": float(np.percentile(arr,  5)),
        "p50": float(np.percentile(arr, 50)),
        "p95": float(np.percentile(arr, 95)),
    }


def by_region_class(
    per_region_predictions: dict[str, np.ndarray],
    per_region_truth: dict[str, np.ndarray],
) -> dict[str, dict[str, float]]:
    """Return AP and FPR_un per {context_preserved, context_perturbed, recovery_perturbed}."""
    out: dict[str, dict[str, float]] = {}
    for cls, pred in per_region_predictions.items():
        truth = per_region_truth[cls].astype(bool)
        out[cls] = {
            "AP": average_precision(truth.astype(int), pred),
            "FPR_un": false_positive_untouched(pred, truth, thr=0.5),
        }
    return out
