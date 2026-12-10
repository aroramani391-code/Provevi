"""T2 — transferred attacks optimised against a surrogate detector."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TransferConfig:
    surrogate: str = "dsmalconv_reimpl"
    query_budget: int = 2000
    joint_budget_kb: int = 128
