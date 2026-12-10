"""External diff-match-patch fallback for test-only transformations."""

from __future__ import annotations

from provevi.provenance.edit_correspondence import diff_match_patch_align


def recover_correspondence(original: bytes, modified: bytes, min_match: int = 64) -> list[tuple[int, int, int]]:
    return diff_match_patch_align(original, modified, min_match=min_match)
