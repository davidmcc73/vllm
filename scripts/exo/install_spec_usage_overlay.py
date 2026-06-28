#!/usr/bin/env python3
"""Install the EXO spec-decode usage overlay into the vLLM OpenAI image."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import vllm  # type: ignore


PATCHED_FILES = (
    "vllm/entrypoints/openai/chat_completion/serving.py",
    "vllm/entrypoints/openai/engine/protocol.py",
    "vllm/outputs.py",
    "vllm/v1/core/sched/scheduler.py",
    "vllm/v1/engine/__init__.py",
    "vllm/v1/engine/output_processor.py",
    "vllm/v1/request.py",
)


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: install_spec_usage_overlay.py OVERLAY_ROOT", file=sys.stderr)
        return 2

    overlay_root = Path(sys.argv[1]).resolve()
    package_root = Path(vllm.__file__).resolve().parents[1]

    for relpath in PATCHED_FILES:
        src = overlay_root / relpath
        dst = package_root / relpath
        if not src.is_file():
            raise FileNotFoundError(src)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        print(f"installed {relpath}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
