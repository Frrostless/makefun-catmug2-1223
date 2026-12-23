#!/usr/bin/env python3
"""A cream cat denies everything with one coffee-stained paw in plain sight."""

import os
import sys
from pathlib import Path

TITLE = "One Coffee Paw, One Clean Paw, Total Denial"
ARTWORK = "cream cat, coffee-stained paw, paw prints, striped mug"
SOURCE = Path(__file__).resolve().parent / "cat.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    data = SOURCE.read_bytes()
    if len(data) < 33 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("cat.png is not a PNG")
    if data[12:16] != b"IHDR":
        raise ValueError("cat.png first chunk is not IHDR")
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
