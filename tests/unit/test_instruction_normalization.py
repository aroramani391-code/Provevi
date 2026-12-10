from __future__ import annotations

from provevi.recovery.normalize_instructions import NormConfig, normalize


def test_register_class_tokens():
    assert normalize("mov", ["eax", "ebx"]) == "mov REG32 REG32"
    assert normalize("mov", ["rax", "rbx"]) == "mov REG64 REG64"


def test_immediate_bucketing():
    assert "IMM_ZERO" in normalize("mov", ["eax", "0"])
    assert "IMM_SMALL" in normalize("mov", ["eax", "0x42"])
    assert "IMM_LARGE" in normalize("mov", ["eax", "0x1000"])


def test_branch_targets_are_region_relative():
    cfg = NormConfig(region_start_offset=0x1000)
    tok = normalize("jmp", ["0x1030"], cfg)
    assert "REL" in tok and "+48" in tok


def test_memory_token():
    assert "MEM" in normalize("mov", ["eax", "[ebx+4]"])
