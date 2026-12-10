"""SHA-256 manifest I/O and integrity verification."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ManifestEntry:
    sha256: str
    relpath: str


def read_manifest(path: str | Path) -> list[ManifestEntry]:
    """Read a sha256sum-formatted manifest."""
    entries: list[ManifestEntry] = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(maxsplit=1)
        if len(parts) != 2:
            raise ValueError(f"bad manifest line: {line!r}")
        entries.append(ManifestEntry(sha256=parts[0], relpath=parts[1].lstrip("*")))
    return entries


def sha256_of_file(path: str | Path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for buf in iter(lambda: f.read(chunk), b""):
            h.update(buf)
    return h.hexdigest()


def verify(root: str | Path, manifest: list[ManifestEntry]) -> list[tuple[str, str]]:
    """Return a list of ``(relpath, failure_reason)`` for any mismatch."""
    root = Path(root)
    failures: list[tuple[str, str]] = []
    for e in manifest:
        p = root / e.relpath
        if not p.is_file():
            failures.append((e.relpath, "missing"))
            continue
        if sha256_of_file(p).lower() != e.sha256.lower():
            failures.append((e.relpath, "sha256_mismatch"))
    return failures
