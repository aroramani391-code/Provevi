"""Subjective-logic opinion arithmetic.

Equations (17)-(19) from the paper:
  α_{v,k}(r) = e_{v,k}(r) + 1
  S_v(r)     = Σ_k α_{v,k}(r)
  b_{v,k}(r) = e_{v,k}(r) / S_v(r)
  u_v(r)     = K / S_v(r)
  b_{v,k}^ρ  = ρ(r) · b_{v,k}(r)
  u_v^ρ      = 1 − ρ(r) (1 − u_v(r))
"""

from __future__ import annotations


def dirichlet_params(evidence):
    import torch

    return evidence + 1.0


def opinion(evidence):
    """Return (belief, uncertainty, S)."""
    import torch

    alpha = dirichlet_params(evidence)
    S = alpha.sum(dim=-1, keepdim=True)
    K = evidence.shape[-1]
    belief = evidence / S
    uncertainty = K / S.squeeze(-1)
    return belief, uncertainty, S.squeeze(-1)


def discount(belief, uncertainty, reliability, u_min: float = 0.30):
    """ρ(r)-discounted opinion with a floor on vacuity for uncovered regions."""
    import torch

    rho = reliability.unsqueeze(-1).clamp(0.0, 1.0)
    b_rho = rho * belief
    u_rho = 1.0 - rho.squeeze(-1) * (1.0 - uncertainty)
    u_rho = torch.maximum(u_rho, torch.full_like(u_rho, u_min))
    return b_rho, u_rho
