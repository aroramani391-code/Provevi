"""Transformation interface."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass
class TransformSpec:
    name: str
    budget_kb: int
    seed: int


class Transform(Protocol):
    spec: TransformSpec

    def apply(self, data: bytes, spec: TransformSpec) -> tuple[bytes, list[dict]]:
        """Return (modified_bytes, edit_log). The log is a list of records
        suitable for :class:`provevi.provenance.edit_correspondence.EditLog`."""
        ...
