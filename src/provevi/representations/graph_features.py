"""11-dimensional MAGIC-style statistical features per basic block."""

from __future__ import annotations

import numpy as np

from provevi.recovery.base import BasicBlock


_ARITHMETIC = {"add", "sub", "imul", "idiv", "mul", "div", "inc", "dec", "neg"}
_LOGIC = {"and", "or", "xor", "not", "shl", "shr", "sar", "rol", "ror", "test"}
_CONTROL = {"jmp", "je", "jne", "jz", "jnz", "ja", "jae", "jb", "jbe",
            "jg", "jge", "jl", "jle", "js", "jns", "jp", "jnp",
            "jo", "jno", "ret", "retn"}
_MEMORY = {"mov", "lea", "push", "pop", "xchg", "stos", "lods", "scas"}


def extract(block: BasicBlock, *, degree_in: int, degree_out: int,
            n_string_refs: int = 0, n_numeric_consts: int = 0) -> np.ndarray:
    """Return an 11-dimensional feature vector as described in MAGIC [6]."""
    n_instr = len(block.instructions)
    n_arith = sum(1 for i in block.instructions if i.get("mnemonic") in _ARITHMETIC)
    n_logic = sum(1 for i in block.instructions if i.get("mnemonic") in _LOGIC)
    n_ctrl  = sum(1 for i in block.instructions if i.get("mnemonic") in _CONTROL)
    n_mem   = sum(1 for i in block.instructions if i.get("mnemonic") in _MEMORY)
    n_call  = sum(1 for i in block.instructions if i.get("mnemonic") == "call")
    block_size = block.end_offset - block.start_offset
    return np.array([
        n_instr,
        n_arith,
        n_logic,
        n_ctrl,
        n_mem,
        n_call,
        n_string_refs,
        n_numeric_consts,
        degree_in,
        degree_out,
        block_size,
    ], dtype=np.float32)
