"""Library-stub stripping via Ghidra FID databases (match score ≥ 20)."""

from __future__ import annotations

from dataclasses import dataclass

DEFAULT_FID_DBS = (
    "vs2012_x86", "vs2012_x64",
    "vs2015_x86", "vs2015_x64",
    "vs2017_x86", "vs2017_x64",
    "vs2019_x86", "vs2019_x64",
    "mingw_bundled",
)


@dataclass
class FidMatch:
    function_id: str
    matched_name: str
    score: int
    database: str


def should_strip(match: FidMatch, min_score: int = 20) -> bool:
    return match.score >= min_score


def filter_functions(matches: list[FidMatch], min_score: int = 20) -> list[str]:
    """Return function ids to strip from region-level analysis."""
    return [m.function_id for m in matches if should_strip(m, min_score)]
