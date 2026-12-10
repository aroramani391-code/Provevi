"""Instruction-token normalisation (manuscript Section 4.3 / Appendix B).

Preserves the mnemonic; maps registers to width classes (REG8/16/32/64,
XMM); buckets immediates into {0, 1, <0x100, >=0x100}; replaces absolute
addresses with MEM; replaces call/jump targets with region-relative offsets.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

_REG_WIDTHS = {
    # x86-64 register families → canonical class token
    "al": "REG8", "bl": "REG8", "cl": "REG8", "dl": "REG8",
    "ah": "REG8", "bh": "REG8", "ch": "REG8", "dh": "REG8",
    "ax": "REG16", "bx": "REG16", "cx": "REG16", "dx": "REG16",
    "si": "REG16", "di": "REG16", "bp": "REG16", "sp": "REG16",
    "eax": "REG32", "ebx": "REG32", "ecx": "REG32", "edx": "REG32",
    "esi": "REG32", "edi": "REG32", "ebp": "REG32", "esp": "REG32",
    "rax": "REG64", "rbx": "REG64", "rcx": "REG64", "rdx": "REG64",
    "rsi": "REG64", "rdi": "REG64", "rbp": "REG64", "rsp": "REG64",
}
for _i in range(8, 16):
    _REG_WIDTHS[f"r{_i}"] = "REG64"
    _REG_WIDTHS[f"r{_i}d"] = "REG32"
    _REG_WIDTHS[f"r{_i}w"] = "REG16"
    _REG_WIDTHS[f"r{_i}b"] = "REG8"
for _i in range(0, 32):
    _REG_WIDTHS[f"xmm{_i}"] = "XMM"
    _REG_WIDTHS[f"ymm{_i}"] = "XMM"
    _REG_WIDTHS[f"zmm{_i}"] = "XMM"

_HEX = re.compile(r"\b0x([0-9a-fA-F]+)\b")
_DEC = re.compile(r"\b(\d+)\b")
_MEM = re.compile(r"\[[^\]]+\]")


@dataclass
class NormConfig:
    region_start_offset: int = 0
    branch_mnemonics: tuple[str, ...] = (
        "jmp", "je", "jne", "jz", "jnz", "ja", "jae", "jb", "jbe",
        "jg", "jge", "jl", "jle", "js", "jns", "jp", "jnp", "jo", "jno",
    )
    call_mnemonics: tuple[str, ...] = ("call",)


def _bucket_immediate(value: int) -> str:
    if value == 0:
        return "IMM_ZERO"
    if value == 1:
        return "IMM_ONE"
    if value < 0x100:
        return "IMM_SMALL"
    return "IMM_LARGE"


def _replace_immediates(operand: str) -> str:
    def repl_hex(m: re.Match[str]) -> str:
        return _bucket_immediate(int(m.group(1), 16))

    def repl_dec(m: re.Match[str]) -> str:
        return _bucket_immediate(int(m.group(1)))

    operand = _HEX.sub(repl_hex, operand)
    operand = _DEC.sub(repl_dec, operand)
    return operand


def normalize(mnemonic: str, operands: list[str], cfg: NormConfig | None = None) -> str:
    """Return the canonical token string for one instruction."""
    cfg = cfg or NormConfig()
    mnemonic = mnemonic.lower()
    out: list[str] = [mnemonic]
    for op in operands:
        op = op.strip().lower()
        # memory operands -> MEM
        if _MEM.search(op):
            out.append("MEM")
            continue
        # register class tokens
        if op in _REG_WIDTHS:
            out.append(_REG_WIDTHS[op])
            continue
        # call/branch targets -> region-relative offset
        if mnemonic in cfg.branch_mnemonics + cfg.call_mnemonics and _HEX.match(op):
            target = int(op, 16)
            rel = target - cfg.region_start_offset
            out.append(f"REL{rel:+d}")
            continue
        # fallthrough: bucket immediates, leave anything else as-is
        out.append(_replace_immediates(op))
    return " ".join(out)
