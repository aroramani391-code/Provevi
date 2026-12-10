"""Calibrated logistic reliability link ρ(r) (equations 14-15).

Paper-fitted parameters for the reported configuration:
    γ_0 = -4.18,   γ_1 = 7.63
Fitted on 1.42 M clean validation regions and frozen afterwards.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class ReliabilityLink:
    gamma_0: float = -4.18
    gamma_1: float = 7.63

    def apply(self, cosine_agreement: np.ndarray) -> np.ndarray:
        return 1.0 / (1.0 + np.exp(-(self.gamma_0 + self.gamma_1 * cosine_agreement)))


def fit(cos: np.ndarray, label: np.ndarray) -> ReliabilityLink:
    """Fit γ_0, γ_1 by maximum likelihood on clean validation data.

    Implementation uses :func:`sklearn.linear_model.LogisticRegression` so
    there is no custom optimiser to validate.
    """
    from sklearn.linear_model import LogisticRegression

    model = LogisticRegression(solver="lbfgs", max_iter=200)
    model.fit(cos.reshape(-1, 1), label.astype(int))
    return ReliabilityLink(gamma_0=float(model.intercept_[0]), gamma_1=float(model.coef_[0, 0]))
