"""Common schema and protocol for recovery adapters."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Protocol


class EdgeType(str, Enum):
    FALL_THROUGH = "ft"
    BRANCH = "br"
    CALL = "cl"
    CONTAINMENT = "ct"


@dataclass
class BasicBlock:
    block_id: str
    function_id: str
    start_offset: int   # file offset
    end_offset: int     # half-open
    instructions: list[dict] = field(default_factory=list)   # list of {mnemonic, operands, size}
    instruction_bytes_hash: str = ""


@dataclass
class Function:
    function_id: str
    name: str
    start_offset: int
    end_offset: int
    block_ids: list[str] = field(default_factory=list)


@dataclass
class Edge:
    src_block_id: str
    dst_block_id: str
    edge_type: EdgeType


@dataclass
class RecoveryResult:
    tool_name: str
    tool_version: str
    options_hash: str
    file_sha256: str
    functions: list[Function]
    blocks: list[BasicBlock]
    edges: list[Edge]
    stdout_path: Path | None = None
    duration_s: float = 0.0


class RecoveryAdapter(Protocol):
    """Protocol every disassembler adapter must satisfy."""

    name: str
    version: str

    def recover(self, pe_path: str | Path, out_dir: str | Path) -> RecoveryResult: ...
