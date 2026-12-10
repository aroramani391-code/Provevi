"""Byte-view CNN encoder f_B.

Illustrative four-block CNN with GELU + LayerNorm, emitting a 128-D region
vector. Exact depth/kernel/activation pending author confirmation.
"""

from __future__ import annotations


def ByteEncoder(input_channels: int = 1, embedding_dim: int = 128, dropout: float = 0.1):
    import torch
    import torch.nn as nn

    class _ByteEncoder(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.net = nn.Sequential(
                nn.Conv2d(input_channels, 32,  kernel_size=3, stride=1, padding=1),
                nn.GELU(),
                nn.Conv2d(32,  64,  kernel_size=3, stride=2, padding=1),
                nn.GELU(),
                nn.Conv2d(64,  128, kernel_size=3, stride=2, padding=1),
                nn.GELU(),
                nn.Conv2d(128, 128, kernel_size=3, stride=2, padding=1),
                nn.GELU(),
                nn.AdaptiveAvgPool2d(1),
                nn.Flatten(),
                nn.Dropout(dropout),
                nn.Linear(128, embedding_dim),
                nn.LayerNorm(embedding_dim),
            )

        def forward(self, x: "torch.Tensor") -> "torch.Tensor":   # (B, 1, H, W) -> (B, d)
            return self.net(x)

    return _ByteEncoder()
