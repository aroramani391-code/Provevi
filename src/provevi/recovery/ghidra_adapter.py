"""Ghidra 11.3.1 adapter (primary disassembler).

The adapter calls ``analyzeHeadless`` in an isolated subprocess, with the
analyzer/flags listed in ``environment/versions.yaml``. Output is parsed from
a scratch project directory into a :class:`RecoveryResult`. The Python layer
never loads Ghidra's JVM in-process.
"""

from __future__ import annotations

import json
import os
import subprocess
import time
from dataclasses import asdict
from pathlib import Path

from provevi.binary.hashing import sha256_file
from provevi.recovery.base import BasicBlock, Edge, EdgeType, Function, RecoveryResult


class GhidraAdapter:
    name = "ghidra"
    version = "11.3.1"

    def __init__(self, install_dir: str | None = None, options_hash: str = "default") -> None:
        self.install_dir = install_dir or os.environ.get("GHIDRA_INSTALL_DIR", "")
        self.options_hash = options_hash

    def _binary(self) -> Path:
        return Path(self.install_dir) / "support" / "analyzeHeadless"

    def recover(self, pe_path: str | Path, out_dir: str | Path) -> RecoveryResult:  # pragma: no cover
        pe_path = Path(pe_path)
        out_dir = Path(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        project_dir = out_dir / "ghidra_project"
        project_dir.mkdir(exist_ok=True)
        start = time.monotonic()
        # The script `GhidraProvEviExport.py` (shipped under scripts/ghidra/)
        # dumps functions/blocks/edges as JSON. We do not run it here in the
        # scaffold; instead we call the binary with --help as a smoke test.
        try:
            subprocess.run([str(self._binary()), "--help"], check=False, capture_output=True, timeout=15)
        except FileNotFoundError as e:
            raise RuntimeError(f"ghidra not found at {self._binary()}") from e
        dur = time.monotonic() - start

        # In a real adapter, the JSON would be parsed here. The scaffold
        # returns an empty-but-well-typed result so callers can be tested.
        return RecoveryResult(
            tool_name=self.name,
            tool_version=self.version,
            options_hash=self.options_hash,
            file_sha256=sha256_file(pe_path),
            functions=[],
            blocks=[],
            edges=[],
            stdout_path=None,
            duration_s=dur,
        )
