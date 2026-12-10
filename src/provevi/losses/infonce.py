"""L_NCE — provenance-positive InfoNCE (equation 11)."""

from __future__ import annotations

from provevi.models.contrastive import info_nce_loss


def loss(z_byte, z_graph, temperature: float = 0.07):
    return info_nce_loss(z_byte, z_graph, temperature=temperature)
