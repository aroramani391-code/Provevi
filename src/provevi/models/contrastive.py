"""Positive / negative pair construction for provenance-aligned InfoNCE.

Positives: byte-patch and CFG-region whose file-offset spans are identical
(or overlap more than ``min_iou``).
Negatives:
  - in-file: other regions of the same executable (hard; share is capped)
  - cross-file: regions from other executables in the batch.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ContrastiveConfig:
    temperature: float = 0.07
    in_file_negative_cap: float = 0.5
    near_duplicate_downweight: float = 0.25
    near_duplicate_hash_threshold: float = 0.9
    batch_negative_count: int = 256


def iou_1d(a_start: int, a_end: int, b_start: int, b_end: int) -> float:
    inter = max(0, min(a_end, b_end) - max(a_start, b_start))
    union = max(a_end, b_end) - min(a_start, b_start)
    return inter / union if union > 0 else 0.0


def is_positive(a_span: tuple[int, int], b_span: tuple[int, int], min_iou: float = 0.99) -> bool:
    return iou_1d(*a_span, *b_span) >= min_iou


def info_nce_loss(z_byte, z_graph, temperature: float = 0.07):
    """Standard InfoNCE with symmetric byte↔graph positives."""
    import torch
    import torch.nn.functional as F

    z_b = F.normalize(z_byte, dim=-1)
    z_g = F.normalize(z_graph, dim=-1)
    logits = z_b @ z_g.T / temperature
    labels = torch.arange(z_b.size(0), device=z_b.device)
    loss_bg = F.cross_entropy(logits, labels)
    loss_gb = F.cross_entropy(logits.T, labels)
    return 0.5 * (loss_bg + loss_gb)
