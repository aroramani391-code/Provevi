"""Settings loader.

Thin wrapper around PyYAML with variable substitution (``${a.b.c}``) and
support for ``defaults`` composition. Deliberately dependency-light so the
package can be exercised without installing a config framework.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

_VAR = re.compile(r"\$\{([^}]+)\}")


def _deep_merge(dst: dict[str, Any], src: dict[str, Any]) -> dict[str, Any]:
    """Recursive merge of ``src`` into ``dst`` (src wins)."""
    for k, v in src.items():
        if isinstance(v, dict) and isinstance(dst.get(k), dict):
            _deep_merge(dst[k], v)
        else:
            dst[k] = v
    return dst


def _get(cfg: dict[str, Any], dotted: str) -> Any:
    cur: Any = cfg
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def _substitute(cfg: dict[str, Any], root: dict[str, Any] | None = None) -> dict[str, Any]:
    root = cfg if root is None else root

    def _resolve_str(s: str) -> Any:
        def repl(m: re.Match[str]) -> str:
            value = _get(root, m.group(1))
            return "" if value is None else str(value)

        return _VAR.sub(repl, s)

    for k, v in list(cfg.items()):
        if isinstance(v, dict):
            cfg[k] = _substitute(v, root)
        elif isinstance(v, list):
            cfg[k] = [_substitute(x, root) if isinstance(x, dict) else _resolve_str(x) if isinstance(x, str) else x for x in v]
        elif isinstance(v, str):
            cfg[k] = _resolve_str(v)
    return cfg


@dataclass
class Settings:
    """Top-level settings object."""

    raw: dict[str, Any] = field(default_factory=dict)
    source: Path | None = None

    def get(self, dotted: str, default: Any = None) -> Any:
        v = _get(self.raw, dotted)
        return default if v is None else v

    def update_from(self, overrides: dict[str, Any]) -> None:
        _deep_merge(self.raw, overrides)
        self.raw = _substitute(self.raw)

    def to_dict(self) -> dict[str, Any]:
        return self.raw


def load_settings(path: str | os.PathLike[str]) -> Settings:
    """Load a YAML config, resolving ``${a.b.c}`` references."""

    p = Path(path)
    with p.open("r", encoding="utf-8") as f:
        raw = yaml.safe_load(f) or {}
    raw = _substitute(raw)
    return Settings(raw=raw, source=p)
