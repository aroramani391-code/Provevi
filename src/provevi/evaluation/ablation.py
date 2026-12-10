"""Run one single-factor ablation and pack its metrics.

Each variant changes one factor only (see configs/experiments/ablations.yaml).
This module is a thin orchestration helper; the training loop is in training/.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class AblationResult:
    variant_id: str
    random_accuracy: float
    temporal_accuracy: float
    ece: float
    localization_map: float
    config_diff_sha256: str
