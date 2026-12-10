"""L_mask — masked-byte reconstruction for uncovered regions (equation 13)."""

from __future__ import annotations


def loss(predicted_logits, target_byte_values):
    """Cross-entropy over the next-byte prediction for each masked position.

    ``predicted_logits`` has shape (N_masked, 256) and ``target_byte_values``
    has shape (N_masked,) with integer byte values in [0, 255].
    """
    import torch
    import torch.nn.functional as F

    return F.cross_entropy(predicted_logits, target_byte_values.long())
