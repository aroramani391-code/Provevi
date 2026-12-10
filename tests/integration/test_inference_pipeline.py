from __future__ import annotations

import json
from pathlib import Path

import pytest


@pytest.mark.integration
def test_predictions_file_schema(tmp_path: Path):
    preds = tmp_path / "predictions.jsonl"
    rows = [
        {"sample_id": "a", "y_true": 1, "y_prob": 0.92, "u_file": 0.08},
        {"sample_id": "b", "y_true": 0, "y_prob": 0.11, "u_file": 0.15},
    ]
    with preds.open("w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    # minimal structural check
    for line in preds.read_text().splitlines():
        obj = json.loads(line)
        assert {"sample_id", "y_true", "y_prob", "u_file"} <= obj.keys()
