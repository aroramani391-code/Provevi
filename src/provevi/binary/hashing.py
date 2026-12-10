"""SHA-256 helpers and duplicate-block detection."""

from __future__ import annotations

import hashlib
from pathlib import Path


def sha256_bytes(data: bytes | memoryview) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: str | Path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for buf in iter(lambda: f.read(chunk), b""):
            h.update(buf)
    return h.hexdigest()


def block_hash(block_bytes: bytes) -> str:
    """Return a 16-char fingerprint for a basic block (truncated SHA-256).

    Short fingerprints are enough to flag duplicate basic blocks within and
    across files. Collisions are rare at this length and false positives
    only lead to extra contrastive down-weighting.
    """
    return sha256_bytes(block_bytes)[:16]
