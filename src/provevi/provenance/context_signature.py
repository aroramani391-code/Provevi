"""Bounded context signature c(r) (Definition 3)."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any


@dataclass
class BoundedContext:
    section_entry: dict[str, Any]
    optional_header: dict[str, Any]
    relocations: list[dict[str, Any]] = field(default_factory=list)
    import_thunks: list[dict[str, Any]] = field(default_factory=list)
    incident_edges: list[dict[str, Any]] = field(default_factory=list)
    raster_phase: int = 0
    boundary_row_bytes: list[int] = field(default_factory=list)

    def signature(self) -> str:
        """Stable SHA-256 of the canonical context representation."""
        payload = json.dumps({
            "section_entry": self.section_entry,
            "optional_header": self.optional_header,
            "relocations": self.relocations,
            "import_thunks": self.import_thunks,
            "incident_edges": self.incident_edges,
            "raster_phase": self.raster_phase,
            "boundary_row_bytes": self.boundary_row_bytes,
        }, sort_keys=True).encode("utf-8")
        return hashlib.sha256(payload).hexdigest()


def raster_phase(start_offset: int, raster_width: int = 512) -> int:
    """φ(r) = s_r mod W."""
    return start_offset % raster_width
