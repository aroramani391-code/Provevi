"""Project both modality outputs to a shared ``d``-dimensional space."""

from __future__ import annotations


def RegionProjector(input_dim: int = 128, output_dim: int = 128):
    import torch
    import torch.nn as nn

    class _RP(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.net = nn.Sequential(
                nn.Linear(input_dim, output_dim),
                nn.LayerNorm(output_dim),
            )

        def forward(self, z):
            return self.net(z)

    return _RP()
