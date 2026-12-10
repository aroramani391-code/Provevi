"""Extract per-region byte-image patches preserving raster phase."""

from __future__ import annotations

import numpy as np

from provevi.representations.byte_raster import DEFAULT_W, offsets_to_rows, rasterize


def region_patch(data: bytes, start: int, end: int, *, width: int = DEFAULT_W, boundary_rows: int = 1) -> np.ndarray:
    """Return a (H, W) uint8 patch of ``data`` for the region ``[start, end)``.

    The ``boundary_rows`` argument extends the patch above/below so the CNN
    sees adjacent raster rows for the bounded-context model.
    """
    raster = rasterize(data, width=width)
    r0, r1 = offsets_to_rows(start, end, width)
    r0 = max(0, r0 - boundary_rows)
    r1 = min(raster.shape[0], r1 + boundary_rows)
    return raster[r0:r1]
