"""Compute uncovered ranges as the complement of recovered basic-block spans."""

from __future__ import annotations


def uncovered(file_size: int, covered: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Return [start,end) ranges that are not covered by any basic block.

    ``covered`` may be unsorted and contain overlaps; they are merged first.
    """
    if file_size <= 0:
        return []
    ranges = sorted((max(0, s), min(file_size, e)) for s, e in covered if e > s)
    merged: list[tuple[int, int]] = []
    for s, e in ranges:
        if merged and s <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))
    out: list[tuple[int, int]] = []
    cursor = 0
    for s, e in merged:
        if s > cursor:
            out.append((cursor, s))
        cursor = max(cursor, e)
    if cursor < file_size:
        out.append((cursor, file_size))
    return out
