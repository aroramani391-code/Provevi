from __future__ import annotations

import pytest

pytest.importorskip("torch")

import torch

from provevi.models.subjective_logic import discount, opinion


def test_opinion_sums_to_one():
    evidence = torch.tensor([[3.0, 1.0]])
    belief, u, S = opinion(evidence)
    assert torch.allclose(belief.sum(dim=-1) + u, torch.ones(1))


def test_discount_reduces_belief_and_floors_vacuity():
    evidence = torch.tensor([[3.0, 1.0]])
    belief, u, _ = opinion(evidence)
    rho = torch.tensor([0.5])
    b_rho, u_rho = discount(belief, u, rho, u_min=0.3)
    assert torch.all(b_rho <= belief)
    assert torch.all(u_rho >= 0.3)
