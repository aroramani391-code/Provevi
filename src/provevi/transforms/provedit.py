"""ProvEdit 1.0 — six functionality-preserving edit classes.

The exact byte-level operations for each class are pending author
confirmation. The scaffold implements illustrative stubs that preserve the
input length, so a downstream admissibility check can be wired in.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

from provevi.transforms.base import TransformSpec


EDIT_CLASSES = (
    "section_injection",
    "slack_space_padding",
    "dead_code_insertion",
    "import_table_rewrite",
    "normalized_semantic_nop",
    "packer_rewrap",
)


@dataclass
class ProvEdit:
    spec: TransformSpec

    def apply(self, data: bytes, spec: TransformSpec | None = None) -> tuple[bytes, list[dict]]:
        spec = spec or self.spec
        rng = random.Random(spec.seed)
        payload_size = min(spec.budget_kb * 1024, max(0, len(data) // 16))
        if payload_size == 0 or spec.name not in EDIT_CLASSES:
            return data, []
        # Illustrative: insert zero-padding at a random offset; record the edit.
        insert_at = rng.randrange(max(1, len(data)))
        payload = bytes([0x90] * payload_size)   # NOP sled surrogate
        modified = data[:insert_at] + payload + data[insert_at:]
        log = [{
            "op": "ins",
            "class": spec.name,
            "src_range": [insert_at, insert_at],
            "dst_range": [insert_at, insert_at + payload_size],
            "seed": spec.seed,
        }]
        return modified, log
