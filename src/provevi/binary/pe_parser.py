"""Safe static PE metadata extraction.

Wraps :mod:`pefile` so the rest of the pipeline can treat sections and
offsets uniformly. Nothing in this module executes code; it only reads
headers and section tables.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class SectionEntry:
    name: str
    virtual_address: int
    virtual_size: int
    raw_offset: int        # PointerToRawData
    raw_size: int          # SizeOfRawData
    characteristics: int


@dataclass
class ImportEntry:
    dll: str
    name: str
    thunk_offset: int


@dataclass
class RelocationEntry:
    file_offset: int
    rva: int
    type_code: int


@dataclass
class PEInfo:
    path: Path
    file_size: int
    machine: int
    sections: list[SectionEntry] = field(default_factory=list)
    imports: list[ImportEntry] = field(default_factory=list)
    relocations: list[RelocationEntry] = field(default_factory=list)
    is_pe32plus: bool = False


def parse(path: str | Path) -> PEInfo:
    """Parse a PE file and return a :class:`PEInfo` snapshot."""
    import pefile  # lazy import; keeps import-only tests fast

    p = Path(path)
    data = p.read_bytes()
    pe = pefile.PE(data=data, fast_load=False)
    sections = [
        SectionEntry(
            name=s.Name.rstrip(b"\x00").decode("latin1", errors="replace"),
            virtual_address=int(s.VirtualAddress),
            virtual_size=int(s.Misc_VirtualSize),
            raw_offset=int(s.PointerToRawData),
            raw_size=int(s.SizeOfRawData),
            characteristics=int(s.Characteristics),
        )
        for s in pe.sections
    ]
    imports: list[ImportEntry] = []
    for entry in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []) or []:
        dll = (entry.dll or b"").decode("latin1", errors="replace")
        for imp in entry.imports or []:
            imports.append(ImportEntry(
                dll=dll,
                name=(imp.name or b"").decode("latin1", errors="replace"),
                thunk_offset=int(imp.struct_iat.get_file_offset()) if imp.struct_iat else -1,
            ))
    relocations: list[RelocationEntry] = []
    for block in getattr(pe, "DIRECTORY_ENTRY_BASERELOC", []) or []:
        for r in block.entries:
            relocations.append(RelocationEntry(
                file_offset=int(r.struct.get_file_offset()),
                rva=int(block.struct.VirtualAddress + r.rva - block.struct.VirtualAddress),
                type_code=int(r.type),
            ))
    return PEInfo(
        path=p,
        file_size=len(data),
        machine=int(pe.FILE_HEADER.Machine),
        sections=sections,
        imports=imports,
        relocations=relocations,
        is_pe32plus=bool(pe.PE_TYPE == pefile.OPTIONAL_HEADER_MAGIC_PE_PLUS),
    )
