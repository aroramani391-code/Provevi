"""Sandbox policy.

Static pipeline must never execute binaries. Admissibility checks that
require execution go through the CAPE sandbox over a dedicated socket.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SandboxPolicy:
    allow_execution: bool = False
    sandbox_backend: str = "cape"
    sandbox_socket: str = "unix:/run/cape.sock"
    network_allowed: bool = False
    max_wall_seconds: int = 60
    api_trace_timeout_s: int = 60
    reject_on_tick_probes: tuple[str, ...] = (
        "GetTickCount", "QueryPerformanceCounter", "time",
    )


DEFAULT_POLICY = SandboxPolicy()


def ensure_static(policy: SandboxPolicy = DEFAULT_POLICY) -> None:
    """Raise if the current policy would allow execution outside the sandbox."""
    if policy.allow_execution and policy.sandbox_backend == "none":
        raise RuntimeError(
            "sandbox policy forbids execution outside an approved sandbox"
        )
