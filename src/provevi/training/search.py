"""48-trial validation-only random hyper-parameter search (Appendix B)."""

from __future__ import annotations

import json
import random
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class SearchSpace:
    temperature:   tuple[float, float] = (0.03, 0.2)
    hidden_width:  tuple[int, ...]     = (64, 128, 256)
    graph_depth:   tuple[int, ...]     = (2, 3, 4, 5)
    vacuity_floor: tuple[float, float] = (0.1, 0.5)
    loss_weights:  tuple[float, float] = (0.05, 1.0)


@dataclass
class Trial:
    trial_id: int
    sampled: dict = field(default_factory=dict)


def sample_trials(space: SearchSpace, n_trials: int = 48, seed: int = 97) -> list[Trial]:
    rng = random.Random(seed)
    trials = []
    for i in range(n_trials):
        trials.append(Trial(trial_id=i, sampled={
            "temperature":   rng.uniform(*space.temperature),
            "hidden_width":  rng.choice(space.hidden_width),
            "graph_depth":   rng.choice(space.graph_depth),
            "vacuity_floor": rng.uniform(*space.vacuity_floor),
            "lambda_1":      rng.uniform(*space.loss_weights),
            "lambda_2":      rng.uniform(*space.loss_weights),
            "lambda_3":      rng.uniform(*space.loss_weights),
        }))
    return trials


def write_trials(path: str | Path, trials: list[Trial]) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(
        "\n".join(json.dumps({"trial_id": t.trial_id, **t.sampled}) for t in trials),
        encoding="utf-8",
    )
