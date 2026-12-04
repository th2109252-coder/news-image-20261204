"""Entry program for the make.fun news-image bounty (4 December 2026).

Python 3.13, standard library only. The judged picture is the
entry.png stored next to this file; the program copies it byte for
byte to /output/entry.png. For a local run outside the grader,
point MAKEFUN_OUTPUT_DIR at a scratch folder:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The copy always happens. Afterwards the program re-reads the copy
and warns on stderr about any gate limit it breaks (over 1 MiB, or
wider/taller than 1024 pixels, or not a readable PNG/JPEG), so a
local run shows gate problems before submission.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(TARGET_DIR, "entry.png")

BYTE_LIMIT = 1048576
EDGE_LIMIT = 1024


def picture_size(path):
    """(width, height) read from PNG IHDR or a JPEG frame header.

    Reads up to the first 4 MiB, the same span the gate reads, so a
    JPEG whose frame header sits behind large metadata segments is
    still measured instead of reported unreadable.
    """
    with open(path, "rb") as handle:
        head = handle.read(4 * 1024 * 1024)
    if len(head) >= 24 and head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        return struct.unpack(">II", head[16:24])
    if len(head) >= 3 and head[0] == 0xFF and head[1] == 0xD8:
        pos = 2
        while pos + 9 <= len(head) and head[pos] == 0xFF:
            marker = head[pos + 1]
            if marker == 0xFF:
                pos += 1
            elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
                pos += 2
            elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height = struct.unpack(">H", head[pos + 5:pos + 7])[0]
                width = struct.unpack(">H", head[pos + 7:pos + 9])[0]
                return width, height
            elif marker in (0xD9, 0xDA):
                return None
            else:
                pos += 2 + struct.unpack(">H", head[pos + 2:pos + 4])[0]
    return None


def gate_warnings(path):
    """One line per gate limit the picture breaks (empty if clean)."""
    warnings = []
    nbytes = os.path.getsize(path)
    if nbytes > BYTE_LIMIT:
        warnings.append(f"entry.png is {nbytes} bytes (limit {BYTE_LIMIT})")
    size = picture_size(path)
    if size is None:
        warnings.append("entry.png is not a PNG or JPEG whose size can be read")
    elif size[0] > EDGE_LIMIT or size[1] > EDGE_LIMIT:
        warnings.append(
            f"entry.png is {size[0]}x{size[1]} pixels (limit {EDGE_LIMIT}x{EDGE_LIMIT})"
        )
    return warnings


def main():
    os.makedirs(TARGET_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"copied entry.png ({os.path.getsize(TARGET)} bytes) to {TARGET}",
          file=sys.stderr)
    for warning in gate_warnings(TARGET):
        print(f"main.py: gate warning: {warning}", file=sys.stderr)


if __name__ == "__main__":
    main()
