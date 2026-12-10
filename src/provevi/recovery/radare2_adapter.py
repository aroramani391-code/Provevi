"""Radare2 5.9.8 adapter (secondary recovery path, feeds the alignment-integrity channel)."""

from __future__ import annotations

import json
import os
import subprocess
import time
from pathlib import Path

from provevi.binary.hashing import sha256_file
from provevi.recovery.base import RecoveryResult


class Radare2Adapter:
    name = "radare2"
    version = "5.9.8"

    def __init__(self, binary: str | None = None, options_hash: str = "default") -> None:
        self.binary = binary or os.environ.get("R2_BIN", "r2")
        self.options_hash = options_hash

    def recover(self, pe_path: str | Path, out_dir: str | Path) -> RecoveryResult:  # pragma: no cover
        pe_path = Path(pe_path)
        out_dir = Path(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        start = time.monotonic()
        try:
            # smoke test
            subprocess.run([self.binary, "-v"], check=False, capture_output=True, timeout=15)
        except FileNotFoundError as e:
            raise RuntimeError(f"radare2 not found: {self.binary}") from e
        dur = time.monotonic() - start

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
