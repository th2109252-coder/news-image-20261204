#!/usr/bin/env python3
"""Deliver the 4 December 2026 front page for the make.fun bounty.

The picture judged by the bounty ships inside this repository as
entry.png (46 sourced stories from Friday 4 December 2026). Running
this program places a byte-identical copy at the output location the
grader reads, then reports whether the copy respects the bounty's
picture limits: at most 1024 pixels on either edge and at most
1 MiB on disk.

Local trial run:

    MAKEFUN_OUTPUT_DIR=out python3 main.py

Only the Python standard library is used.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PICTURE = ROOT / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DEST = OUT_DIR / "entry.png"

MAX_EDGE = 1024
MAX_BYTES = 1024 * 1024


def png_dimensions(blob):
    """Return (width, height) when blob starts with a PNG IHDR chunk."""
    if len(blob) < 24 or blob[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if blob[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def jpeg_dimensions(blob):
    """Walk JPEG segments until a start-of-frame marker gives the size."""
    if len(blob) < 4 or blob[0] != 0xFF or blob[1] != 0xD8:
        return None
    pos = 2
    while pos + 9 <= len(blob) and blob[pos] == 0xFF:
        marker = blob[pos + 1]
        if marker == 0xFF:  # padding byte before a real marker
            pos += 1
            continue
        if marker == 0x01 or 0xD0 <= marker <= 0xD8:
            pos += 2
            continue
        if marker in (0xD9, 0xDA):  # end of image / start of scan
            return None
        seg_len = struct.unpack(">H", blob[pos + 2:pos + 4])[0]
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = struct.unpack(">H", blob[pos + 5:pos + 7])[0]
            width = struct.unpack(">H", blob[pos + 7:pos + 9])[0]
            return width, height
        pos += 2 + seg_len
    return None


def inspect(path):
    """Collect the facts the gate cares about for one picture file."""
    blob = path.read_bytes()[: 4 * 1024 * 1024]
    size = png_dimensions(blob) or jpeg_dimensions(blob)
    return {
        "bytes": path.stat().st_size,
        "size": size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def problems(info):
    """Human-readable list of gate limits this picture breaks."""
    found = []
    if info["bytes"] > MAX_BYTES:
        found.append(f"{info['bytes']} bytes exceeds the {MAX_BYTES}-byte cap")
    if info["size"] is None:
        found.append("no readable PNG or JPEG frame header")
    else:
        width, height = info["size"]
        if width > MAX_EDGE or height > MAX_EDGE:
            found.append(f"{width}x{height} exceeds {MAX_EDGE}x{MAX_EDGE}")
    return found


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PICTURE, DEST)
    info = inspect(DEST)
    dims = f"{info['size'][0]}x{info['size'][1]}" if info["size"] else "unknown size"
    print(f"entry.png -> {DEST} ({info['bytes']} bytes, {dims})", file=sys.stderr)
    print(f"sha256 {info['sha256']}", file=sys.stderr)
    issues = problems(info)
    for issue in issues:
        print(f"gate warning: {issue}", file=sys.stderr)
    if not issues:
        print("gate check: picture is inside every limit", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
