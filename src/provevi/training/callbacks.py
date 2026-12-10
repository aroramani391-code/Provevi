"""Training callbacks: metrics logger, best-epoch tracker, early stopping."""

from __future__ import annotations

import math
from dataclasses import dataclass, field


@dataclass
class EarlyStopping:
    patience: int = 10
    min_delta: float = 1e-4
    best: float = math.inf
    bad_epochs: int = 0
    mode: str = "min"      # "min" for loss, "max" for metric

    def step(self, value: float) -> bool:
        improved = (self.mode == "min" and value < self.best - self.min_delta) \
                or (self.mode == "max" and value > self.best + self.min_delta)
        if improved:
            self.best = value
            self.bad_epochs = 0
        else:
            self.bad_epochs += 1
        return self.bad_epochs >= self.patience


@dataclass
class MetricLogger:
    history: list[dict] = field(default_factory=list)

    def log(self, epoch: int, **metrics: float) -> None:
        self.history.append({"epoch": epoch, **metrics})

    def best(self, key: str, mode: str = "max") -> dict:
        if not self.history:
            return {}
        return max(self.history, key=lambda h: h.get(key, -math.inf)) if mode == "max" \
          else min(self.history, key=lambda h: h.get(key,  math.inf))
