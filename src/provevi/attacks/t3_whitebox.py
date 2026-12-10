"""T3 — adaptive white-box attacker with knowledge of ProvEvi internals.

Includes anti-disassembly tricks and the new conflict-targeted tier (Table
8(c) in the revised manuscript) that minimises regional conflict κ(r)
directly, in addition to the classification loss.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class WhiteboxConfig:
    anti_disassembly: tuple[str, ...] = (
        "opaque_predicate",
        "overlapping_instructions",
        "jump_into_middle",
        "bogus_control_flow",
    )
    joint_budget_kb: int = 128
    optimise_kappa: bool = False      # True ⇒ conflict-targeted tier
    kappa_weight: float = 1.0
    classification_weight: float = 1.0


def objective_name(cfg: WhiteboxConfig) -> str:
    return "classification_loss + kappa" if cfg.optimise_kappa else "classification_loss"
