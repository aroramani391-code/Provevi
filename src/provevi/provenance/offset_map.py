"""Half-open byte-interval offset map (Definition 2 in the paper)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterator


@dataclass(frozen=True)
class Interval:
    start: int
    end: int   # half-open

    def __post_init__(self) -> None:
        if self.end < self.start:
            raise ValueError(f"end < start: [{self.start}, {self.end})")

    @property
    def length(self) -> int:
        return self.end - self.start

    def overlaps(self, other: "Interval") -> bool:
        return not (self.end <= other.start or other.end <= self.start)


@dataclass
class OffsetMap:
    """π: node_id -> half-open file interval."""
    _by_id: dict[str, Interval] = field(default_factory=dict)

    def add(self, node_id: str, start: int, end: int) -> None:
        self._by_id[node_id] = Interval(start, end)

    def get(self, node_id: str) -> Interval:
        return self._by_id[node_id]

    def __contains__(self, node_id: str) -> bool:
        return node_id in self._by_id

    def __iter__(self) -> Iterator[tuple[str, Interval]]:
        return iter(self._by_id.items())

    def __len__(self) -> int:
        return len(self._by_id)

    def union_coverage(self) -> list[tuple[int, int]]:
        intervals = sorted((iv.start, iv.end) for iv in self._by_id.values())
        merged: list[tuple[int, int]] = []
        for s, e in intervals:
            if merged and s <= merged[-1][1]:
                merged[-1] = (merged[-1][0], max(merged[-1][1], e))
            else:
                merged.append((s, e))
        return merged
