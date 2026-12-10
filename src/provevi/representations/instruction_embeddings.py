"""Instruction-level embeddings.

The exact pretrained model (PalmTree / jTrans / in-house) is pending author
confirmation. The scaffold provides a hashing-based fallback so the pipeline
can be exercised end-to-end without downloading a large model.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass

import numpy as np


@dataclass
class EmbeddingConfig:
    model: str = "hash_fallback"      # | "palmtree" | "jtrans" — TODO
    dim: int = 128
    max_tokens: int = 64
    checkpoint_sha256: str = ""


def hash_fallback(tokens: list[str], dim: int) -> np.ndarray:
    """Deterministic feature hashing of tokens; used only when no checkpoint is set."""
    vec = np.zeros(dim, dtype=np.float32)
    for t in tokens:
        h = int.from_bytes(hashlib.blake2s(t.encode("utf-8"), digest_size=4).digest(), "little")
        vec[h % dim] += 1.0
    norm = np.linalg.norm(vec)
    return vec / norm if norm > 0 else vec


def embed(tokens: list[str], cfg: EmbeddingConfig | None = None) -> np.ndarray:
    cfg = cfg or EmbeddingConfig()
    if cfg.model == "hash_fallback":
        return hash_fallback(tokens[: cfg.max_tokens], cfg.dim)
    raise NotImplementedError(f"embedding model {cfg.model!r} not wired in scaffold")
