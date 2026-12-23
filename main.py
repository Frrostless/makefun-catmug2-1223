#!/usr/bin/env python3
"""A ginger cat, a blue mug, and coffee paw prints that prove nothing."""

import os
import sys
from pathlib import Path

TITLE = "Coffee Paw Prints Lead Straight to the Ginger Cat"
ARTWORK = "ginger cat, blue mug, coffee paw-print trail"
SOURCE = Path(__file__).resolve().parent / "cat.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    data = SOURCE.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("cat.png is not a PNG")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"cat.png must be 1024x1024, got {width}x{height}")
    if len(data) > 1_048_576:
        raise ValueError(f"cat.png over 1 MiB: {len(data)} bytes")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.png"
    target.write_bytes(data)
    print(f"wrote entry.png ({ARTWORK}, {width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
