"""PyTorch-compatible dataset over processed samples.

This class lazily reads the on-disk, per-sample JSON index produced by
``scripts/06_build_representations.py`` and assembles the tensors needed by
the dual-view encoder. It deliberately does not import ``torch`` at module
import time so the rest of the pipeline can be inspected without a GPU
install.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class SampleRecord:
    sample_id: str
    sha256: str
    label: int
    byte_image_path: Path
    cfg_path: Path
    provenance_path: Path
    regions_path: Path
    split: str


def read_index(path: str | Path) -> list[SampleRecord]:
    records: list[SampleRecord] = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        obj: dict[str, Any] = json.loads(line)
        records.append(SampleRecord(
            sample_id=obj["sample_id"],
            sha256=obj["sha256"],
            label=int(obj["label"]),
            byte_image_path=Path(obj["byte_image_path"]),
            cfg_path=Path(obj["cfg_path"]),
            provenance_path=Path(obj["provenance_path"]),
            regions_path=Path(obj["regions_path"]),
            split=obj["split"],
        ))
    return records


class ProvEviDataset:
    """Lazy PyTorch Dataset. ``torch`` is imported lazily on first ``__getitem__``."""

    def __init__(self, index_path: str | Path):
        self.records = read_index(index_path)

    def __len__(self) -> int:
        return len(self.records)

    def __getitem__(self, i: int):  # pragma: no cover — illustrative path
        import torch  # noqa: WPS433

        rec = self.records[i]
        # In a full implementation these would be deserialised tensors.
        return {
            "sample_id": rec.sample_id,
            "label": torch.tensor(rec.label, dtype=torch.long),
            "byte_image_path": str(rec.byte_image_path),
            "cfg_path": str(rec.cfg_path),
        }


def collate(batch: list[dict]) -> dict:  # pragma: no cover — illustrative
    """Collate a list of samples into a batched dict for the model."""
    import torch

    return {
        "sample_ids": [b["sample_id"] for b in batch],
        "labels": torch.stack([b["label"] for b in batch]),
    }
