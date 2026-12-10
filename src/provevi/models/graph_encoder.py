"""Structural-view GIN encoder f_G.

Four GIN layers with hidden dim 128 and a concat(mean, max) readout, emitting
a 128-D region vector. Edge types are embedded and added to node messages.
"""

from __future__ import annotations


def GraphEncoder(
    in_node_dim: int,
    hidden_dim: int = 128,
    embedding_dim: int = 128,
    n_layers: int = 4,
    n_edge_types: int = 4,
    edge_embedding_dim: int = 16,
    dropout: float = 0.1,
):
    import torch
    import torch.nn as nn
    from torch_geometric.nn import GINEConv

    class _GIN(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.edge_emb = nn.Embedding(n_edge_types, edge_embedding_dim)
            self.input_proj = nn.Linear(in_node_dim, hidden_dim)
            self.convs = nn.ModuleList()
            for _ in range(n_layers):
                mlp = nn.Sequential(
                    nn.Linear(hidden_dim, hidden_dim * 2),
                    nn.GELU(),
                    nn.Linear(hidden_dim * 2, hidden_dim),
                )
                self.convs.append(GINEConv(mlp, edge_dim=edge_embedding_dim))
            self.readout_proj = nn.Sequential(
                nn.Linear(2 * hidden_dim, embedding_dim),
                nn.LayerNorm(embedding_dim),
                nn.Dropout(dropout),
            )

        def forward(self, x, edge_index, edge_type, batch):
            h = self.input_proj(x)
            e = self.edge_emb(edge_type)
            for conv in self.convs:
                h = conv(h, edge_index, e)
            # concat(mean, max) over nodes in each graph in batch
            from torch_geometric.utils import scatter

            mean = scatter(h, batch, dim=0, reduce="mean")
            mx   = scatter(h, batch, dim=0, reduce="max")
            return self.readout_proj(torch.cat([mean, mx], dim=-1))

    return _GIN()
