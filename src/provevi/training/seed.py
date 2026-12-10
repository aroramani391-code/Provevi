"""Deterministic seeding for Python, NumPy, PyTorch, CUDA and workers."""

from __future__ import annotations

import os
import random

import numpy as np


def seed_everything(seed: int) -> None:
    os.environ["PYTHONHASHSEED"] = str(seed)
    random.seed(seed)
    np.random.seed(seed)
    try:
        import torch

        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
        torch.backends.cudnn.deterministic = True
        torch.backends.cudnn.benchmark = False
    except Exception:  # pragma: no cover
        pass


def worker_init(seed: int):
    def _init(worker_id: int) -> None:
        seed_everything(seed + worker_id)
    return _init
