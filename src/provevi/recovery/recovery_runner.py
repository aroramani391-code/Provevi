"""Runs both recovery paths and writes immutable audit logs.

Primary path (Ghidra) feeds every downstream stage. Secondary path (Radare2)
feeds only the alignment-integrity channel in Section 4.8; it never silently
replaces the primary output.
"""

from __future__ import annotations

import json
import time
from dataclasses import asdict
from pathlib import Path

from provevi.recovery.base import RecoveryResult
from provevi.recovery.ghidra_adapter import GhidraAdapter
from provevi.recovery.radare2_adapter import Radare2Adapter


def run_both(
    pe_path: str | Path,
    out_dir: str | Path,
    audit_dir: str | Path,
) -> tuple[RecoveryResult, RecoveryResult]:
    primary = GhidraAdapter().recover(pe_path, out_dir)
    secondary = Radare2Adapter().recover(pe_path, out_dir)
    audit_dir = Path(audit_dir)
    audit_dir.mkdir(parents=True, exist_ok=True)
    stem = Path(pe_path).name
    with (audit_dir / f"{stem}.audit.jsonl").open("w", encoding="utf-8") as f:
        for tag, res in (("primary_ghidra", primary), ("secondary_radare2", secondary)):
            payload = {"tag": tag, "ts": time.time()}
            payload.update({
                "tool_name": res.tool_name,
                "tool_version": res.tool_version,
                "options_hash": res.options_hash,
                "file_sha256": res.file_sha256,
                "n_functions": len(res.functions),
                "n_blocks": len(res.blocks),
                "n_edges": len(res.edges),
                "duration_s": res.duration_s,
            })
            f.write(json.dumps(payload) + "\n")
    return primary, secondary
