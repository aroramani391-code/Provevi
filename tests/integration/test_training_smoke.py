from __future__ import annotations

import pytest

pytest.importorskip("torch")
pytest.importorskip("torch_geometric")


@pytest.mark.integration
def test_model_forward_runs_on_cpu():
    import torch
    from torch_geometric.data import Data, Batch

    from provevi.models.provevi import ProvEvi

    model = ProvEvi(n_graph_node_dim=11, embedding_dim=32, graph_depth=2)
    # byte patch: (B, 1, H, W) — tiny
    byte_patch = torch.randn(2, 1, 8, 8)
    g0 = Data(
        x=torch.randn(4, 11),
        edge_index=torch.tensor([[0, 1, 2], [1, 2, 3]], dtype=torch.long),
        edge_type=torch.tensor([0, 1, 2]),
    )
    g1 = Data(
        x=torch.randn(3, 11),
        edge_index=torch.tensor([[0, 1], [1, 2]], dtype=torch.long),
        edge_type=torch.tensor([0, 0]),
    )
    graph = Batch.from_data_list([g0, g1])
    out = model(byte_patch, graph)
    assert out["region_belief"].shape[-1] == 2
    assert out["region_conflict_kappa"].shape[0] == 2
