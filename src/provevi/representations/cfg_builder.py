"""Build the induced CFG subgraph G_r for a region."""

from __future__ import annotations

from dataclasses import dataclass, field

from provevi.recovery.base import BasicBlock, Edge, EdgeType


@dataclass
class InducedGraph:
    nodes: list[str] = field(default_factory=list)   # block_ids inside the region
    edges: list[tuple[str, str, EdgeType]] = field(default_factory=list)
    outgoing_edges: list[tuple[str, int, EdgeType]] = field(default_factory=list)  # (src, target_offset_rel, type)


def induce(
    region_block_ids: set[str],
    all_blocks: dict[str, BasicBlock],
    all_edges: list[Edge],
    region_start_offset: int,
) -> InducedGraph:
    """Keep edges inside the region; edges leaving the region are kept as
    (src, target_offset_relative_to_region_start, type) so the encoder can
    represent boundary context without crossing it."""
    g = InducedGraph(nodes=sorted(region_block_ids))
    for e in all_edges:
        if e.src_block_id in region_block_ids and e.dst_block_id in region_block_ids:
            g.edges.append((e.src_block_id, e.dst_block_id, e.edge_type))
        elif e.src_block_id in region_block_ids:
            # outgoing — encode by type + region-relative offset
            dst = all_blocks.get(e.dst_block_id)
            if dst is not None:
                rel = dst.start_offset - region_start_offset
                g.outgoing_edges.append((e.src_block_id, rel, e.edge_type))
    return g
