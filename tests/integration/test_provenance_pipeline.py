from __future__ import annotations

import pytest

from provevi.provenance.offset_map import Interval
from provevi.provenance.region_builder import RegionType, build_regions


@pytest.mark.integration
def test_build_regions_covers_and_fills():
    sample_id = "toy"
    file_size = 100
    sections = [("s0", Interval(0, 100), "sig_s")]
    functions = [("f0", Interval(20, 80), "sig_f")]
    blocks = [("b0", Interval(20, 40), "f0", "s0", "sig_b0"),
              ("b1", Interval(60, 80), "f0", "s0", "sig_b1")]
    regions = build_regions(sample_id=sample_id, file_size=file_size,
                            blocks=blocks, functions=functions, sections=sections)
    types = [r.region_type for r in regions]
    assert RegionType.SECTION in types
    assert RegionType.FUNCTION in types
    assert RegionType.BLOCK in types
    assert RegionType.UNCOVERED in types
    unc = [r for r in regions if r.region_type == RegionType.UNCOVERED]
    assert sum(r.end_offset - r.start_offset for r in unc) == (20 + 20 + 20)
