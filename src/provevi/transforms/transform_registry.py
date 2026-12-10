"""Train/test transformation pool registry; enforces disjoint seeds."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable

from provevi.transforms.base import TransformSpec


@dataclass
class Pool:
    name: str
    seeds: range
    classes: tuple[str, ...]
    budgets_kb: tuple[int, ...]

    def specs(self) -> Iterable[TransformSpec]:
        for seed in self.seeds:
            for cls in self.classes:
                for b in self.budgets_kb:
                    yield TransformSpec(name=cls, budget_kb=b, seed=seed)


@dataclass
class Registry:
    train: Pool
    test: Pool
    _seed_set_train: set[int] = field(init=False)
    _seed_set_test: set[int] = field(init=False)

    def __post_init__(self) -> None:
        self._seed_set_train = set(self.train.seeds)
        self._seed_set_test = set(self.test.seeds)
        overlap = self._seed_set_train & self._seed_set_test
        if overlap:
            raise ValueError(f"train/test seeds overlap: {sorted(overlap)[:5]} ...")

    def assert_disjoint(self) -> None:
        overlap = self._seed_set_train & self._seed_set_test
        if overlap:
            raise AssertionError(f"train/test seed overlap: {len(overlap)} seeds")
