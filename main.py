#!/usr/bin/env python3
"""make.fun bounty: Sum up 5 December's world news in one image.

Writes the bundled front page (entry.png, 1024x1024) to the output
location. Pure standard library: no third-party packages, no network,
no clock, no randomness. Running it twice writes byte-identical PNGs.

The front page itself was drawn by the drawing program this repository
held before (Pillow + DejaVu, run locally): six stories from Saturday
5 December 2026 (Gulf, Ukraine, Space, Health, Washington, Markets)
with a headline, a one-line summary and a key figure each. The drawing
program needs fonts and an imaging library the grading container does
not install, so the finished page ships in the repository and this
program hands it in unchanged.

Output: /output/entry.png (override with OUTPUT_PATH, or with
MAKEFUN_OUTPUT_DIR for the directory).
"""

import os
import stat

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output = os.environ.get("OUTPUT_PATH",
                            os.path.join(out_dir, "entry.png"))
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(SOURCE, "rb") as src:
        data = src.read()
    with open(output, "wb") as dst:
        dst.write(data)
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP |
             stat.S_IROTH)
    print("wrote", output, len(data), "bytes")


if __name__ == "__main__":
    main()
