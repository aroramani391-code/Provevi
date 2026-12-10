"""Cautious conjunctive combination (Denoeux 2008) on BPA weight functions.

For non-dogmatic simple-support opinions on Ω = {benign, malicious} the
cautious rule reduces to taking the pointwise minimum of weight functions
w_v(A), which is what is implemented here. See equations (20)-(22) in the
paper and Appendix A.5 for idempotence.

Dempster's and Yager's rules are provided alongside for ablation.
"""

from __future__ import annotations


def cautious_two_class(b_B, b_G, u_B, u_G):
    """Cautious combination on {benign, malicious} with vacuity u.

    Represents each opinion as m({benign}), m({malicious}), m(Ω) and takes
    the pointwise minimum of the weight functions. Returns the combined
    belief vector and the leftover conflict mass κ used for localisation.
    """
    import torch

    # Masses per view (two-class)
    m_B_ben = b_B[..., 0]; m_B_mal = b_B[..., 1]; m_B_u = u_B
    m_G_ben = b_G[..., 0]; m_G_mal = b_G[..., 1]; m_G_u = u_G

    # Weight-function minimum: combined non-Ω mass equals the minimum per focal.
    ben = torch.minimum(m_B_ben, m_G_ben)
    mal = torch.minimum(m_B_mal, m_G_mal)
    u   = torch.minimum(m_B_u,   m_G_u)
    total = ben + mal + u
    # Normalise so total mass sums to 1 (+ keep leftover as conflict)
    s = total.clamp_min(1e-12)
    kappa = (1.0 - total).clamp_min(0.0)   # region-level conflict
    belief = torch.stack([ben / s, mal / s], dim=-1)
    return belief, u / s, kappa


def dempster_two_class(b_B, b_G, u_B, u_G):
    import torch

    m_B = torch.stack([b_B[..., 0], b_B[..., 1], u_B], dim=-1)
    m_G = torch.stack([b_G[..., 0], b_G[..., 1], u_G], dim=-1)
    # Joint focals: index 0 = benign, 1 = malicious, 2 = Ω
    joint = m_B.unsqueeze(-1) * m_G.unsqueeze(-2)   # (..., 3, 3)
    conflict = joint[..., 0, 1] + joint[..., 1, 0]
    ben = joint[..., 0, 0] + joint[..., 0, 2] + joint[..., 2, 0]
    mal = joint[..., 1, 1] + joint[..., 1, 2] + joint[..., 2, 1]
    u   = joint[..., 2, 2]
    denom = (1.0 - conflict).clamp_min(1e-9)
    return torch.stack([ben / denom, mal / denom], dim=-1), u / denom, conflict


def yager_two_class(b_B, b_G, u_B, u_G):
    import torch

    bel, u, conflict = dempster_two_class(b_B, b_G, u_B, u_G)
    # Yager: assign conflict to Ω instead of normalising.
    u = u + conflict
    s = bel.sum(dim=-1, keepdim=True) + u.unsqueeze(-1)
    return bel / s, u / s.squeeze(-1), conflict
