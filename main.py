#!/usr/bin/env python3
"""THE SUNDAY WORLD — front page for Sunday 6 December 2026 (UTC).

Copies the rendered broadsheet asset shipped in this repository to
/output/entry.png. Standard library only; no network.
"""
import os
import sys


def check_png(data):
    """Gate self-checks: PNG signature, <=1024x1024, <=1 MiB."""
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    assert len(data) <= 1048576, "over 1 MiB gate"
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert 0 < width <= 1024 and 0 < height <= 1024, "over size gate"
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    asset = os.path.join(here, "entry_asset.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(asset, "rb") as src:
        data = src.read()
    check_png(data)
    with open(dest, "wb") as dst:
        dst.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
