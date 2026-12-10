"""End-to-end ProvEvi network.

Composes the byte CNN, the GIN, per-view evidential heads, the reliability
link, within-region cautious fusion, and hierarchical aggregation. The
forward signature intentionally mirrors the sample schema so loss/metric
code can be written once and reused across experiments.
"""

from __future__ import annotations


def ProvEvi(
    *,
    n_graph_node_dim: int,
    embedding_dim: int = 128,
    n_classes: int = 2,
    graph_depth: int = 4,
    u_min: float = 0.30,
    reliability_gamma_0: float = -4.18,
    reliability_gamma_1: float = 7.63,
):
    import torch
    import torch.nn as nn
    import torch.nn.functional as F

    from provevi.models.byte_encoder import ByteEncoder
    from provevi.models.cautious_fusion import cautious_two_class
    from provevi.models.evidential_head import EvidenceHead
    from provevi.models.graph_encoder import GraphEncoder
    from provevi.models.region_projector import RegionProjector
    from provevi.models.subjective_logic import discount, opinion

    class _ProvEvi(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.byte_enc  = ByteEncoder(input_channels=1, embedding_dim=embedding_dim)
            self.graph_enc = GraphEncoder(in_node_dim=n_graph_node_dim, embedding_dim=embedding_dim,
                                          n_layers=graph_depth)
            self.proj_B = RegionProjector(embedding_dim, embedding_dim)
            self.proj_G = RegionProjector(embedding_dim, embedding_dim)
            self.head_B = EvidenceHead(embedding_dim, n_classes)
            self.head_G = EvidenceHead(embedding_dim, n_classes)
            self.gamma_0 = nn.Parameter(torch.tensor(reliability_gamma_0), requires_grad=False)
            self.gamma_1 = nn.Parameter(torch.tensor(reliability_gamma_1), requires_grad=False)

        def _reliability(self, z_B, z_G):
            cos = F.cosine_similarity(z_B, z_G, dim=-1)
            return torch.sigmoid(self.gamma_0 + self.gamma_1 * cos)

        def forward(self, byte_patch, graph):
            z_B = self.proj_B(self.byte_enc(byte_patch))
            z_G = self.proj_G(self.graph_enc(graph.x, graph.edge_index, graph.edge_type, graph.batch))
            e_B = self.head_B(z_B); e_G = self.head_G(z_G)
            b_B, u_B, _ = opinion(e_B)
            b_G, u_G, _ = opinion(e_G)
            rho = self._reliability(z_B, z_G)
            b_B_rho, u_B_rho = discount(b_B, u_B, rho, u_min=u_min)
            b_G_rho, u_G_rho = discount(b_G, u_G, rho, u_min=u_min)
            belief, vacuity, kappa = cautious_two_class(b_B_rho, b_G_rho, u_B_rho, u_G_rho)
            return {
                "region_belief": belief,
                "region_vacuity": vacuity,
                "region_conflict_kappa": kappa,
                "reliability": rho,
                "byte_embedding": z_B,
                "graph_embedding": z_G,
            }

    return _ProvEvi()
