"""Structured logging helpers.

Writes one-line JSON or human-readable logs depending on the ``json`` flag
in the loaded Settings. Every record carries a UTC timestamp, logger name,
level and message so downstream tooling (jq, Grafana) can parse the stream.
"""

from __future__ import annotations

import json
import logging
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


class _JSONFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "ts": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
            "level": record.levelname,
            "logger": record.name,
            "msg": record.getMessage(),
            "pid": os.getpid(),
        }
        if record.exc_info:
            payload["exc"] = self.formatException(record.exc_info)
        return json.dumps(payload, ensure_ascii=False)


def configure(level: str | int = "INFO", *, json_output: bool = True, log_dir: str | None = None) -> None:
    root = logging.getLogger()
    root.handlers.clear()
    root.setLevel(level if isinstance(level, int) else getattr(logging, level, logging.INFO))

    h = logging.StreamHandler(sys.stderr)
    h.setFormatter(_JSONFormatter() if json_output else logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s %(message)s"
    ))
    root.addHandler(h)

    if log_dir:
        Path(log_dir).mkdir(parents=True, exist_ok=True)
        f = logging.FileHandler(Path(log_dir) / "run.log", encoding="utf-8")
        f.setFormatter(_JSONFormatter())
        root.addHandler(f)


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)
