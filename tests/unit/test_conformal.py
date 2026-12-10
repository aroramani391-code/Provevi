from __future__ import annotations

import numpy as np

from provevi.calibration.conformal import ConformalThreshold, coverage, fit


def test_conformal_quantile_is_correct_at_alpha_levels():
    rng = np.random.default_rng(0)
    scores = rng.uniform(size=10_000)
    thr = fit(scores, alpha=0.10)
    assert abs(thr.tau - 0.90) < 0.01


def test_coverage_matches_threshold():
    rng = np.random.default_rng(1)
    cal = rng.uniform(size=5000)
    test = rng.uniform(size=5000)
    thr = fit(cal, alpha=0.20)
    cov = coverage(test, thr)
    assert 0.75 < cov < 0.85
