"""Monotone partial alignment map μ_T (Definition 4)."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path


SENTINEL_UNMAPPED = -1   # ⊥ in the paper


@dataclass
class EditLog:
    """Generator edit log: one record per edit event."""

    events: list[dict] = field(default_factory=list)   # {op: ins|del|ovw, src_range:[s,e), dst_range:[s,e)}

    @classmethod
    def from_file(cls, path: str | Path) -> "EditLog":
        return cls(events=[json.loads(x) for x in Path(path).read_text().splitlines() if x.strip()])


def apply_log_to_offset(offset: int, log: EditLog) -> int:
    """Return μ_T(offset) for an in-house edit log; SENTINEL_UNMAPPED if deleted."""
    mapped = offset
    for ev in log.events:
        s, e = ev["src_range"]
        if ev["op"] == "del" and s <= offset < e:
            return SENTINEL_UNMAPPED
        if ev["op"] == "ovw":
            # overwrites preserve offset in-place
            continue
        if ev["op"] == "ins" and offset >= s:
            mapped += (ev["dst_range"][1] - ev["dst_range"][0])
    return mapped


def diff_match_patch_align(original: bytes, modified: bytes, min_match: int = 64) -> list[tuple[int, int, int]]:
    """Fallback aligner for test-only transformations without a log.

    Returns a list of ``(orig_start, orig_end, delta_to_modified)`` runs of at
    least ``min_match`` matching bytes. Offsets not in any run are considered
    modified.
    """
    from diff_match_patch import diff_match_patch   # dependency

    dmp = diff_match_patch()
    diffs = dmp.diff_main(original.decode("latin1"), modified.decode("latin1"), checklines=False)
    dmp.diff_cleanupEfficiency(diffs)

    runs: list[tuple[int, int, int]] = []
    orig = mod = 0
    for op, text in diffs:
        L = len(text)
        if op == 0 and L >= min_match:    # EQUAL
            runs.append((orig, orig + L, mod - orig))
        if op == 0:
            orig += L; mod += L
        elif op == -1:  # DELETE
            orig += L
        elif op == 1:   # INSERT
            mod += L
    return runs
