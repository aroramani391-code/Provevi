"""Static file validation (header magic, size limits, malformed PE detection)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

MZ_MAGIC = b"MZ"
PE_MAGIC = b"PE\x00\x00"
MAX_FILE_SIZE_BYTES = 128 * 1024 * 1024  # 128 MiB soft ceiling


@dataclass
class ValidationResult:
    ok: bool
    reason: str = ""


def validate_pe(path: str | Path) -> ValidationResult:
    p = Path(path)
    if not p.exists():
        return ValidationResult(False, "missing")
    size = p.stat().st_size
    if size > MAX_FILE_SIZE_BYTES:
        return ValidationResult(False, f"too_large:{size}")
    with p.open("rb") as f:
        head = f.read(64)
    if not head.startswith(MZ_MAGIC):
        return ValidationResult(False, "no_mz")
    try:
        pe_header_offset = int.from_bytes(head[60:64], "little")
    except Exception:
        return ValidationResult(False, "bad_mz_header")
    if pe_header_offset <= 0 or pe_header_offset + 4 > size:
        return ValidationResult(False, "bad_pe_offset")
    with p.open("rb") as f:
        f.seek(pe_header_offset)
        if f.read(4) != PE_MAGIC:
            return ValidationResult(False, "no_pe")
    return ValidationResult(True, "")
