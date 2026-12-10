"""T1 — transformation-only attack with no detector knowledge."""

from __future__ import annotations

from provevi.transforms.provedit import ProvEdit
from provevi.transforms.base import TransformSpec


def run(sample_bytes: bytes, edit_class: str, budget_kb: int, seed: int) -> tuple[bytes, list[dict]]:
    spec = TransformSpec(name=edit_class, budget_kb=budget_kb, seed=seed)
    return ProvEdit(spec=spec).apply(sample_bytes, spec)
