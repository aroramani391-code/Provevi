from __future__ import annotations

import numpy as np

from provevi.representations.byte_raster import DEFAULT_W, offsets_to_rows, rasterize


def test_rasterize_padding():
    data = bytes(range(256))
    raster = rasterize(data, width=DEFAULT_W)
    assert raster.shape == (1, DEFAULT_W)
    assert raster[0, :256].tolist() == list(range(256))
    assert int(raster[0, 256:].sum()) == 0


def test_rasterize_two_rows():
    data = b"\xff" * (DEFAULT_W + 10)
    raster = rasterize(data, width=DEFAULT_W)
    assert raster.shape == (2, DEFAULT_W)
    assert int(raster[1, 10:].sum()) == 0


def test_offsets_to_rows_half_open():
    assert offsets_to_rows(0, DEFAULT_W, DEFAULT_W) == (0, 1)
    assert offsets_to_rows(DEFAULT_W, 2 * DEFAULT_W + 1, DEFAULT_W) == (1, 3)
