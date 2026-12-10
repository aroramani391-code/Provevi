"""Regression tests pinning the shape of the metric computations."""
from __future__ import annotations

import numpy as np

from provevi.evaluation.calibration import brier, ece_equal_mass, nll


def test_ece_known_case():
    # Perfectly calibrated probabilities.
    rng = np.random.default_rng(0)
    y_prob = np.linspace(0.01, 0.99, 10_000)
    y_true = (rng.uniform(size=y_prob.size) < y_prob).astype(int)
    assert ece_equal_mass(y_true, y_prob) < 0.02


def test_brier_bounds():
    y_true = np.array([0, 1, 0, 1])
    assert brier(y_true, np.array([0.0, 1.0, 0.0, 1.0])) == 0.0
    assert brier(y_true, np.array([1.0, 0.0, 1.0, 0.0])) == 1.0


def test_nll_is_finite():
    y_true = np.array([0, 1])
    assert np.isfinite(nll(y_true, np.array([0.1, 0.9])))
