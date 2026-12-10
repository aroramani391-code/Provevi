"""Per-view evidential head: produces non-negative class evidence.

Follows equation (16): e_v(r) = softmax(W_v z_v(r) + β_v) (shifted by a tiny
epsilon so belief masses are strictly non-negative when used downstream).
"""

from __future__ import annotations


def EvidenceHead(input_dim: int, n_classes: int):
    import torch
    import torch.nn as nn

    class _Head(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.proj = nn.Linear(input_dim, n_classes)

        def forward(self, z):
            return torch.softmax(self.proj(z), dim=-1)

    return _Head()
