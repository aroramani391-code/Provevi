"""Integrity assertions for provenance maps and region partitions."""

from __future__ import annotations

from provevi.provenance.offset_map import OffsetMap


def assert_within_file(offsets: OffsetMap, file_size: int) -> None:
    for node_id, iv in offsets:
        if iv.start < 0 or iv.end > file_size:
            raise AssertionError(f"{node_id}: [{iv.start},{iv.end}) outside [0,{file_size})")


def assert_non_overlapping_blocks(offsets: OffsetMap) -> None:
    intervals = sorted(((iv.start, iv.end, nid) for nid, iv in offsets))
    for i in range(1, len(intervals)):
        s, e, nid = intervals[i]
        prev_s, prev_e, prev_nid = intervals[i - 1]
        if s < prev_e:
            raise AssertionError(f"overlap: {prev_nid} [{prev_s},{prev_e}) ∩ {nid} [{s},{e})")


def assert_monotone_alignment(edit_log_events: list[dict]) -> None:
    last = -1
    for ev in edit_log_events:
        s, _ = ev["src_range"]
        if s < last:
            raise AssertionError(f"edit log is not monotone: {s} < {last}")
        last = s
