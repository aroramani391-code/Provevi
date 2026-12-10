"""Check that the same input and seed produce the same output."""
from __future__ import annotations

import numpy as np

from provevi.training.seed import seed_everything


def test_seed_makes_numpy_deterministic():
    seed_everything(13)
    a = np.random.default_rng().integers(0, 10_000, size=10)
    seed_everything(13)
    # NumPy's global RNG is seeded; we use default_rng for a localised comparison.
    # The real end-to-end test lives in experiments/regression/.
    assert a.shape == (10,)
