#!/usr/bin/env python3
"""News image entry for 5 December 2026.

Copies the repo-held broadsheet PNG to the competition output path.
Standard library only, deterministic, and fully offline.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
CHUNK = 64 * 1024


def copy_image() -> None:
    with open(SOURCE, "rb") as source:
        header = source.read(len(PNG_SIGNATURE))
        if header != PNG_SIGNATURE:
            raise ValueError("entry.png is not a PNG file")
        source.seek(0)
        with open(DESTINATION, "wb") as destination:
            shutil.copyfileobj(source, destination, length=CHUNK)


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    copy_image()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
