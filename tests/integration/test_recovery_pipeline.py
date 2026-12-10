from __future__ import annotations

import shutil
from pathlib import Path

import pytest


@pytest.mark.integration
@pytest.mark.skipif(not shutil.which("radare2") and not shutil.which("r2"),
                    reason="radare2 not installed")
def test_recovery_runner_smoke(tmp_path: Path, benign_toy_pe_path: Path):
    if not benign_toy_pe_path.exists():
        pytest.skip("fixture missing")
    from provevi.recovery.recovery_runner import run_both

    out_dir = tmp_path / "recovery"
    audit = tmp_path / "audit"
    primary, secondary = run_both(benign_toy_pe_path, out_dir, audit)
    assert primary.tool_name == "ghidra"
    assert secondary.tool_name == "radare2"
    assert (audit / f"{benign_toy_pe_path.name}.audit.jsonl").exists()
