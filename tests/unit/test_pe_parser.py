"""Smoke tests for the PE parser."""
from __future__ import annotations

import pytest

pytest.importorskip("pefile")

from provevi.binary.file_validation import validate_pe


def test_validate_missing_file(tmp_path):
    assert not validate_pe(tmp_path / "nope.exe").ok


def test_validate_rejects_non_pe(tmp_path):
    p = tmp_path / "junk.bin"
    p.write_bytes(b"not a pe file")
    assert not validate_pe(p).ok
