"""Detection metrics (Tables 3 and 4)."""

from __future__ import annotations

import numpy as np
from sklearn.metrics import (accuracy_score, f1_score, precision_score,
                             recall_score, roc_auc_score, roc_curve)


def detection_metrics(y_true: np.ndarray, y_prob: np.ndarray, threshold: float = 0.5) -> dict:
    y_pred = (y_prob >= threshold).astype(int)
    out = {
        "accuracy":  float(accuracy_score(y_true, y_pred)),
        "precision": float(precision_score(y_true, y_pred, zero_division=0)),
        "recall":    float(recall_score(y_true, y_pred, zero_division=0)),
        "f1":        float(f1_score(y_true, y_pred, zero_division=0)),
    }
    if len(np.unique(y_true)) > 1:
        out["roc_auc"] = float(roc_auc_score(y_true, y_prob))
        fpr, tpr, _ = roc_curve(y_true, y_prob)
        out["tpr_at_fpr_1pct"] = float(_tpr_at_fpr(fpr, tpr, 0.01))
        out["tpr_at_fpr_0_1pct"] = float(_tpr_at_fpr(fpr, tpr, 0.001))
    return out


def _tpr_at_fpr(fpr: np.ndarray, tpr: np.ndarray, target_fpr: float) -> float:
    idx = np.searchsorted(fpr, target_fpr, side="right") - 1
    return float(tpr[max(0, idx)])
