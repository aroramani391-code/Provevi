"""T0–T3 threat-model spec with a joint byte/graph perturbation budget."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Tier(str, Enum):
    T0 = "unmodified"
    T1 = "functionality_preserving_no_knowledge"
    T2 = "transfer_from_surrogate"
    T3 = "whitebox_adaptive"


@dataclass(frozen=True)
class ThreatModel:
    tier: Tier
    joint_budget_kb: int
    allow_anti_disassembly: bool = False
    conflict_targeted: bool = False     # new in revised manuscript
