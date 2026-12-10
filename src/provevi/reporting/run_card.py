"""Per-run run card: environment, config, seed, commit, metrics."""

from __future__ import annotations

import json
import os
import platform
import subprocess
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path


def _git(cmd: str) -> str:
    try:
        return subprocess.check_output(["git"] + cmd.split(), stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return ""


@dataclass
class RunCard:
    run_id: str
    ts_utc: str = ""
    git_commit: str = ""
    git_dirty: bool = False
    seed: int = 0
    config_snapshot: dict = field(default_factory=dict)
    env: dict = field(default_factory=dict)
    metrics: dict = field(default_factory=dict)

    def finalise(self) -> None:
        self.ts_utc = datetime.now(timezone.utc).isoformat(timespec="seconds")
        self.git_commit = _git("rev-parse HEAD")
        self.git_dirty  = bool(_git("status --porcelain"))
        self.env = {
            "python": platform.python_version(),
            "os": platform.platform(),
            "hostname": platform.node(),
            "pid": os.getpid(),
        }


def write(path: str | Path, card: RunCard) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(card.__dict__, indent=2, default=str), encoding="utf-8")
