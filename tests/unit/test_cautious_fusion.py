from __future__ import annotations

import pytest

pytest.importorskip("torch")

import torch

from provevi.models.cautious_fusion import cautious_two_class, dempster_two_class


def test_cautious_is_idempotent_on_identical_opinions():
    b = torch.tensor([[0.6, 0.3]])
    u = torch.tensor([0.1])
    out_b, out_u, _ = cautious_two_class(b, b, u, u)
    assert torch.allclose(out_b, b, atol=1e-6)
    assert torch.allclose(out_u, u, atol=1e-6)


def test_dempster_is_not_idempotent():
    b = torch.tensor([[0.6, 0.3]])
    u = torch.tensor([0.1])
    out_b, out_u, conflict = dempster_two_class(b, b, u, u)
    assert conflict.item() > 0
    # Repeated identical evidence should drive the mass away from the uniform.
    assert out_b[0, 0] > b[0, 0]
