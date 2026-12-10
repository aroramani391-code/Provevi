"""Shared pytest fixtures."""
from __future__ import annotations

from pathlib import Path

import pytest

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def benign_toy_pe_path() -> Path:
    return FIXTURES / "benign_toy_pe" / "hello.exe"


@pytest.fixture
def synthetic_cfg_path() -> Path:
    return FIXTURES / "synthetic_cfg" / "cfg.json"
