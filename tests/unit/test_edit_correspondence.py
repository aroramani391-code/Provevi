from __future__ import annotations

import json
from pathlib import Path

from provevi.provenance.edit_correspondence import EditLog, SENTINEL_UNMAPPED, apply_log_to_offset
from provevi.provenance.integrity_checks import assert_monotone_alignment


def test_apply_insertion_shifts_offsets_only_after_insertion_point():
    log = EditLog(events=[{"op": "ins", "src_range": [100, 100], "dst_range": [100, 150]}])
    assert apply_log_to_offset(50, log) == 50
    assert apply_log_to_offset(100, log) == 150
    assert apply_log_to_offset(200, log) == 250


def test_apply_deletion_returns_sentinel():
    log = EditLog(events=[{"op": "del", "src_range": [10, 20]}])
    assert apply_log_to_offset(15, log) == SENTINEL_UNMAPPED
    assert apply_log_to_offset(5, log) == 5


def test_monotone_assertion(tmp_path: Path):
    good = [{"src_range": [0, 1]}, {"src_range": [10, 20]}]
    assert_monotone_alignment(good)
