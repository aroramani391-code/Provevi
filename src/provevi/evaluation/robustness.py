"""Robustness tables (Table 8). Delegates ASR to attacks.attack_metrics."""

from __future__ import annotations

import numpy as np

from provevi.attacks.attack_metrics import abstained_fraction, asr


def tier_summary(y_true, pre_pred, post_pred, abstain_scores=None, tau=None) -> dict:
    out = {"asr": asr(pre_pred, post_pred, y_true)}
    if abstain_scores is not None and tau is not None:
        out["abstained_fraction"] = abstained_fraction(abstain_scores, tau)
    return out
