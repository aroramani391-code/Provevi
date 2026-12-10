#!/usr/bin/env python
"""Pre-flight check: Python, PyTorch, CUDA, PyG, Ghidra, Radare2, DIE, disk space."""
from __future__ import annotations

import argparse
import json
import shutil
import sys


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--min-free-gb", type=int, default=200, help="minimum free disk GiB on data root")
    ap.add_argument("--data-root", default="data/")
    args = ap.parse_args()

    report = {
        "python": sys.version.split()[0],
        "ghidra": shutil.which("analyzeHeadless") or shutil.which("ghidra") or "MISSING",
        "radare2": shutil.which("radare2") or shutil.which("r2") or "MISSING",
        "die":     shutil.which("die") or "MISSING",
    }
    try:
        import torch
        report["torch"] = torch.__version__
        report["cuda"] = torch.version.cuda or "cpu-only"
        report["cuda_available"] = torch.cuda.is_available()
    except Exception as e:
        report["torch_error"] = str(e)

    total, used, free = shutil.disk_usage(args.data_root)
    report["data_disk_free_gib"] = free // (1024 ** 3)
    print(json.dumps(report, indent=2))
    return 0 if report["data_disk_free_gib"] >= args.min_free_gb else 1


if __name__ == "__main__":
    raise SystemExit(main())
