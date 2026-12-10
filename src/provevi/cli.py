"""Command-line entry point.

Illustrative subcommands:

* ``provevi doctor`` – verify Python/PyTorch/CUDA/PyG/Ghidra/radare2 versions
  without touching any user data.
* ``provevi version`` – print the package version.
* ``provevi show-config`` – load a YAML config and dump the resolved tree.

All heavy lifting (training, evaluation, attacks) lives behind the numbered
scripts under ``scripts/``; the CLI deliberately refuses to launch a run,
so that a mis-typed command cannot overwrite experiment outputs.
"""

from __future__ import annotations

import argparse
import importlib
import json
import shutil
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from provevi.logging_utils import configure, get_logger
from provevi.settings import load_settings

log = get_logger("provevi.cli")


def _py_version() -> str:
    return f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"


def _module_version(mod: str) -> str:
    try:
        m = importlib.import_module(mod)
        return getattr(m, "__version__", "unknown")
    except Exception as e:  # pragma: no cover
        return f"NOT INSTALLED ({e.__class__.__name__})"


def cmd_version(_: argparse.Namespace) -> int:
    try:
        v = version("provevi")
    except PackageNotFoundError:
        v = "0.1.0-illustrative (editable)"
    print(v)
    return 0


def cmd_doctor(_: argparse.Namespace) -> int:
    report = {
        "python": _py_version(),
        "numpy": _module_version("numpy"),
        "pandas": _module_version("pandas"),
        "torch": _module_version("torch"),
        "torch_geometric": _module_version("torch_geometric"),
        "sklearn": _module_version("sklearn"),
        "networkx": _module_version("networkx"),
        "pefile": _module_version("pefile"),
        "ghidra_bin": shutil.which("ghidra") or shutil.which("analyzeHeadless") or "not on PATH",
        "radare2_bin": shutil.which("radare2") or shutil.which("r2") or "not on PATH",
        "die_bin": shutil.which("die") or "not on PATH",
    }
    try:
        import torch

        report["cuda_available"] = torch.cuda.is_available()
        if torch.cuda.is_available():
            report["cuda_version"] = torch.version.cuda
            report["device_count"] = torch.cuda.device_count()
            report["device_names"] = [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())]
    except Exception as e:  # pragma: no cover
        report["cuda_available"] = f"error: {e}"
    print(json.dumps(report, indent=2, default=str))
    return 0


def cmd_show_config(args: argparse.Namespace) -> int:
    cfg = load_settings(args.config)
    print(json.dumps(cfg.to_dict(), indent=2, default=str))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="provevi", description="ProvEvi (illustrative scaffold)")
    sub = p.add_subparsers(dest="command", required=True)

    sp = sub.add_parser("version", help="print package version")
    sp.set_defaults(fn=cmd_version)

    sp = sub.add_parser("doctor", help="check Python, PyTorch, CUDA, PyG and disassembler availability")
    sp.set_defaults(fn=cmd_doctor)

    sp = sub.add_parser("show-config", help="load a YAML config and dump resolved tree")
    sp.add_argument("--config", required=True, type=Path)
    sp.set_defaults(fn=cmd_show_config)

    return p


def main(argv: list[str] | None = None) -> int:
    configure(level="INFO", json_output=False)
    args = build_parser().parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
