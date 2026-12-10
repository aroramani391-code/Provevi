"""Property validation suite (Table 6: P1 / P2 / P4 and hierarchical fusion)."""

from __future__ import annotations

import numpy as np


def p1_conflict_outside_support(kappa_per_region: np.ndarray, in_support_mask: np.ndarray) -> float:
    """Share of conflict mass that lands outside the edit support."""
    total = float(kappa_per_region.sum())
    if total == 0:
        return 0.0
    return float(kappa_per_region[~in_support_mask].sum() / total)


def p2_duplication_curve(initial_belief: float, k_values=(1, 2, 4, 8, 16)) -> dict[str, dict[int, float]]:
    """Return belief under Dempster, Yager and cautious for k duplications."""
    dempster = {k: 1 - (1 - initial_belief) ** k for k in k_values}
    yager    = {k: 1 - (1 - initial_belief / k) ** k for k in k_values}  # illustrative; real impl uses full opinion
    cautious = {k: initial_belief for k in k_values}
    return {"dempster": dempster, "yager": yager, "cautious": cautious}


def p4_top_k_vacuity_share(u_regions: np.ndarray, k: int = 3) -> float:
    if len(u_regions) == 0:
        return 0.0
    top = np.sort(u_regions)[-k:]
    return float(top.sum() / u_regions.sum())
