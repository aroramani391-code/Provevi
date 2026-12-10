"""L_inv — edit-invariance loss (equation 12)."""

from __future__ import annotations


def loss(z_v_original, z_v_transformed):
    """Mean squared distance between corresponding region embeddings."""
    import torch

    return ((z_v_original - z_v_transformed) ** 2).sum(dim=-1).mean()
