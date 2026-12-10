"""L — total loss (equation 30).

L = L_EDL^file + λ1 · L_EDL^reg + λ2 · L_loc + λ3 · L_KL

L_EDL is the evidential deep-learning NLL (Sensoy et al., 2018).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class LossWeights:
    lambda_1: float = 0.5
    lambda_2: float = 0.3
    lambda_3: float = 0.1


def evidential_nll(alpha, y_onehot):
    """L_EDL — expected cross-entropy under the Dirichlet, equations (12)-(16) of
    Sensoy, Kaplan & Kandemir (2018).
    """
    import torch

    S = alpha.sum(dim=-1, keepdim=True)
    return (y_onehot * (torch.digamma(S) - torch.digamma(alpha))).sum(dim=-1).mean()


def kl_regulariser(alpha, n_classes: int):
    """KL(D(α̃) || D(1)) where α̃ removes mass from the correct class."""
    import torch

    K = alpha.shape[-1]
    beta = torch.ones_like(alpha)
    S_a = alpha.sum(dim=-1, keepdim=True)
    S_b = beta.sum(dim=-1, keepdim=True)
    term1 = torch.lgamma(S_a) - torch.lgamma(torch.tensor(float(K))) - (torch.lgamma(alpha).sum(dim=-1, keepdim=True))
    term2 = ((alpha - 1) * (torch.digamma(alpha) - torch.digamma(S_a))).sum(dim=-1, keepdim=True)
    return (term1 + term2).mean()


def total(
    *,
    file_alpha, file_y_onehot,
    region_alpha, region_y_onehot,
    localization_loss,
    weights: LossWeights,
    n_classes: int = 2,
):
    L_file = evidential_nll(file_alpha, file_y_onehot)
    L_reg  = evidential_nll(region_alpha, region_y_onehot)
    L_loc  = localization_loss
    L_kl   = kl_regulariser(region_alpha, n_classes)
    return L_file + weights.lambda_1 * L_reg + weights.lambda_2 * L_loc + weights.lambda_3 * L_kl
