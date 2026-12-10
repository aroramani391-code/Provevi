"""Reshape raw bytes into a grayscale raster at fixed width W=512 (Definition 1)."""

from __future__ import annotations

import numpy as np

DEFAULT_W = 512


def rasterize(data: bytes, width: int = DEFAULT_W) -> np.ndarray:
    """Return an (H, W) uint8 array; the last row is zero-padded if needed."""
    n = len(data)
    rows = (n + width - 1) // width
    padded = np.zeros(rows * width, dtype=np.uint8)
    padded[:n] = np.frombuffer(data, dtype=np.uint8)
    return padded.reshape(rows, width)


def offsets_to_rows(start_offset: int, end_offset: int, width: int = DEFAULT_W) -> tuple[int, int]:
    """Return the (start_row, end_row) half-open row span covering [start,end) bytes."""
    start_row = start_offset // width
    end_row = (end_offset + width - 1) // width
    return start_row, end_row
