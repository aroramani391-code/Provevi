from __future__ import annotations

import pytest

from provevi.provenance.offset_map import Interval, OffsetMap


def test_interval_rejects_inverted():
    with pytest.raises(ValueError):
        Interval(start=10, end=5)


def test_offset_map_union_merges_overlaps():
    m = OffsetMap()
    m.add("a", 0, 10)
    m.add("b", 5, 20)
    m.add("c", 100, 150)
    assert m.union_coverage() == [(0, 20), (100, 150)]


def test_offset_map_contains_and_len():
    m = OffsetMap()
    m.add("x", 0, 1)
    assert "x" in m and "y" not in m and len(m) == 1
