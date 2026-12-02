#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Writes the shipped kitten picture to the output directory as entry.png.

The picture is bundled with this repository (entry.png, next to this file).
This program only copies it into the output directory; it makes no network
calls and needs nothing beyond the Python standard library, so its output
is byte-identical on every run.
"""

import os
import shutil
import struct
import sys

# The output directory comes from MAKEFUN_OUTPUT_DIR when set, else /output.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_NAME = "entry.png"
MAX_BYTES = 1_048_576  # 1 MiB
EXPECTED_SIZE = (1024, 1024)


def check_png_1024(path: str) -> None:
    """Fail loudly unless path is a 1024x1024 PNG within the size limit."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"error: {path} is {size} bytes, over the 1 MiB limit")
    with open(path, "rb") as fh:
        header = fh.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"error: {path} is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise SystemExit(
            f"error: {path} is {width}x{height}, expected 1024x1024"
        )


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, OUTPUT_NAME)

    if not os.path.isfile(source):
        print(f"error: shipped image not found: {source}", file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    destination = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    shutil.copyfile(source, destination)
    check_png_1024(destination)
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
