"""Checkpoint save/load — stores model, optimiser, scheduler, seed and config."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass
class RunMetadata:
    run_id: str
    git_commit: str
    git_dirty: bool
    config_sha256: str
    seed: int
    dataset: str
    protocol: str
    pytorch_version: str
    cuda_version: str
    device_name: str


def save(path: str | Path, state: dict[str, Any], meta: RunMetadata) -> None:   # pragma: no cover
    import torch
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    torch.save({"state": state, "meta": asdict(meta)}, path)


def load(path: str | Path):   # pragma: no cover
    import torch
    return torch.load(path, map_location="cpu")


def write_run_card(path: str | Path, meta: RunMetadata, metrics: dict) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps({"meta": asdict(meta), "metrics": metrics}, indent=2), encoding="utf-8")
