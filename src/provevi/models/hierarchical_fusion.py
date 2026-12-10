"""Block → function → file hierarchical aggregation (equations 23–25).

Function-level step uses weighted evidence accumulation; file-level step
uses Dempster's rule across distinct functions (see Section 4.6.1 of the
revised manuscript for the assumptions and limitations).
"""

from __future__ import annotations

from provevi.models.cautious_fusion import dempster_two_class


def function_level(block_belief, block_vacuity, block_reliability, block_span_length):
    """Accumulate block-level evidence into one function-level opinion.

    Weights are ρ(r) · |π(r)|. The output has the same two-class shape as
    the inputs, so ``dempster_two_class`` can be applied at the next level.
    """
    import torch

    w = (block_reliability.clamp(0.0, 1.0) * block_span_length.float()).unsqueeze(-1)
    weighted = (w * block_belief).sum(dim=0) / w.sum(dim=0).clamp_min(1e-9)
    weighted_u = (w.squeeze(-1) * block_vacuity).sum(dim=0) / w.sum(dim=0).squeeze(-1).clamp_min(1e-9)
    return weighted, weighted_u


def file_level(function_beliefs, function_vacuities):
    """Combine function-level opinions with Dempster's rule, pairwise."""
    import torch

    b = function_beliefs[0]
    u = function_vacuities[0]
    for i in range(1, function_beliefs.shape[0]):
        b_g = function_beliefs[i]
        u_g = function_vacuities[i]
        b, u, _ = dempster_two_class(b.unsqueeze(0), b_g.unsqueeze(0),
                                     u.unsqueeze(0), u_g.unsqueeze(0))
        b = b.squeeze(0); u = u.squeeze(0)
    return b, u


def file_vacuity_pool(region_vacuity, region_reliability, region_span_length):
    """u_file (equation 25) as a normalised weighted sum."""
    import torch

    w = region_reliability.clamp(0.0, 1.0) * region_span_length.float()
    return float((w * region_vacuity).sum() / w.sum().clamp_min(1e-9))
