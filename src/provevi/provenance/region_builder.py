"""Build basic-block / function / section / uncovered regions."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from provevi.provenance.offset_map import Interval
from provevi.provenance.uncovered_regions import uncovered


class RegionType(str, Enum):
    BLOCK = "basic_block"
    FUNCTION = "function"
    SECTION = "section"
    UNCOVERED = "uncovered"


@dataclass
class Region:
    region_id: str
    sample_id: str
    region_type: RegionType
    start_offset: int
    end_offset: int
    section_id: str | None = None
    function_id: str | None = None
    block_id: str | None = None
    context_signature: str = ""


def build_regions(
    *,
    sample_id: str,
    file_size: int,
    blocks: list[tuple[str, Interval, str, str, str]],   # (block_id, span, func_id, section_id, ctx_sig)
    functions: list[tuple[str, Interval, str]],          # (func_id, span, ctx_sig)
    sections: list[tuple[str, Interval, str]],           # (section_id, span, ctx_sig)
) -> list[Region]:
    regions: list[Region] = []
    for sec_id, span, sig in sections:
        regions.append(Region(
            region_id=f"{sample_id}:sec:{sec_id}",
            sample_id=sample_id,
            region_type=RegionType.SECTION,
            start_offset=span.start, end_offset=span.end,
            section_id=sec_id, context_signature=sig,
        ))
    for fn_id, span, sig in functions:
        regions.append(Region(
            region_id=f"{sample_id}:fn:{fn_id}",
            sample_id=sample_id,
            region_type=RegionType.FUNCTION,
            start_offset=span.start, end_offset=span.end,
            function_id=fn_id, context_signature=sig,
        ))
    for blk_id, span, fn_id, sec_id, sig in blocks:
        regions.append(Region(
            region_id=f"{sample_id}:blk:{blk_id}",
            sample_id=sample_id,
            region_type=RegionType.BLOCK,
            start_offset=span.start, end_offset=span.end,
            function_id=fn_id, section_id=sec_id, block_id=blk_id,
            context_signature=sig,
        ))
    # Uncovered ranges
    covered = [(b[1].start, b[1].end) for b in blocks]
    for i, (s, e) in enumerate(uncovered(file_size, covered)):
        regions.append(Region(
            region_id=f"{sample_id}:unc:{i:04d}",
            sample_id=sample_id,
            region_type=RegionType.UNCOVERED,
            start_offset=s, end_offset=e,
        ))
    return regions
