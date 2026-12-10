from __future__ import annotations

from provevi.provenance.uncovered_regions import uncovered


def test_uncovered_fills_gaps():
    # file_size=100, covered = [(10,20),(30,40)]
    assert uncovered(100, [(10, 20), (30, 40)]) == [(0, 10), (20, 30), (40, 100)]


def test_uncovered_handles_overlap():
    assert uncovered(50, [(0, 25), (20, 40)]) == [(40, 50)]


def test_uncovered_empty():
    assert uncovered(10, []) == [(0, 10)]
