"""Span-consistency residual between primary and secondary recovery paths.

Feeds the alignment-integrity channel in Section 4.8. Conflicting byte ranges
are *not* resolved silently; they are placed in R_unc and down-weighted via
the reliability score.
"""

from __future__ import annotations

from dataclasses import dataclass

from provevi.recovery.base import BasicBlock


@dataclass
class SpanResidual:
    agreed_bytes: int
    primary_only_bytes: int
    secondary_only_bytes: int
    disagreement_regions: list[tuple[int, int]]

    @property
    def residual_ratio(self) -> float:
        total = self.agreed_bytes + self.primary_only_bytes + self.secondary_only_bytes
        return 0.0 if total == 0 else (self.primary_only_bytes + self.secondary_only_bytes) / total


def _coverage(blocks: list[BasicBlock]) -> list[tuple[int, int]]:
    return sorted((b.start_offset, b.end_offset) for b in blocks)


def _merge(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for s, e in ranges:
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def compute(primary: list[BasicBlock], secondary: list[BasicBlock]) -> SpanResidual:
    p = _merge(_coverage(primary))
    s = _merge(_coverage(secondary))
    agreed = 0
    primary_only = 0
    secondary_only = 0
    disagreement: list[tuple[int, int]] = []
    # Simple sweep: for each primary range, split by overlap with secondary.
    i = j = 0
    while i < len(p):
        a, b = p[i]
        length = b - a
        covered = 0
        for s_a, s_b in s:
            o_a, o_b = max(a, s_a), min(b, s_b)
            if o_a < o_b:
                covered += o_b - o_a
        agreed += covered
        if covered < length:
            primary_only += length - covered
            disagreement.append((a, b))
        i += 1
    for s_a, s_b in s:
        length = s_b - s_a
        covered = 0
        for a, b in p:
            o_a, o_b = max(a, s_a), min(b, s_b)
            if o_a < o_b:
                covered += o_b - o_a
        if covered < length:
            secondary_only += length - covered
    return SpanResidual(
        agreed_bytes=agreed,
        primary_only_bytes=primary_only,
        secondary_only_bytes=secondary_only,
        disagreement_regions=disagreement,
    )
