"""Localisation objective — supervises κ(r) on synthetic edits with known spans."""

from __future__ import annotations


def loss(region_conflict, region_in_edit_support):
    """Binary cross-entropy of κ(r) against the known edit-support indicator."""
    import torch
    import torch.nn.functional as F

    target = region_in_edit_support.float()
    return F.binary_cross_entropy(region_conflict.clamp(1e-7, 1 - 1e-7), target)
