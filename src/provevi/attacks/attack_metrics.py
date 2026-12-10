"""Attack success rate (ASR), degradation, provenance failure, abstention."""

from __future__ import annotations

import numpy as np


def asr(pre_pred: np.ndarray, post_pred: np.ndarray, true_label: np.ndarray) -> float:
    """ASR = share of samples whose prediction flipped from correct to wrong."""
    initially_correct = pre_pred == true_label
    now_wrong = post_pred != true_label
    denom = max(1, initially_correct.sum())
    return float((initially_correct & now_wrong).sum() / denom)


def provenance_failure_rate(primary_covered: np.ndarray, secondary_covered: np.ndarray) -> float:
    """Share of samples where the primary recovery path covered < 50 % of the file."""
    return float((primary_covered < 0.5).mean())


def abstained_fraction(scores: np.ndarray, tau: float) -> float:
    return float((scores > tau).mean())
