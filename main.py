#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. -- make.fun entry.

Validates the bundled entry.png (whole PNG or JPEG, <= 1 MiB,
<= 1024x1024 pixels) and copies it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output).

Standard library only. No network, no secrets, no other files read.
"""

import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIM = 1024

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def png_dimensions(data):
    """Return (width, height) if data is a whole PNG, else None."""
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    # The file must end with a proper IEND chunk.
    if not data.rstrip(b"\x00").endswith(b"IEND\xaeB`\x82"):
        return None
    return width, height


def jpeg_dimensions(data):
    """Return (width, height) if data is a whole JPEG, else None."""
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    if data[-2:] != b"\xff\xd9":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        if i + 4 > len(data):
            return None
        seg_len = struct.unpack(">H", data[i + 2:i + 4])[0]
        if seg_len < 2 or i + 2 + seg_len > len(data):
            return None
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        i += 2 + seg_len
    return None


def main():
    if not os.path.isfile(SRC):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1

    with open(SRC, "rb") as fh:
        data = fh.read()

    if len(data) > MAX_BYTES:
        print(f"error: entry.png is {len(data)} bytes, over {MAX_BYTES}",
              file=sys.stderr)
        return 1

    dims = png_dimensions(data) or jpeg_dimensions(data)
    if dims is None:
        print("error: entry.png is not a whole PNG or JPEG",
              file=sys.stderr)
        return 1

    width, height = dims
    if width > MAX_DIM or height > MAX_DIM:
        print(f"error: entry.png is {width}x{height}, over {MAX_DIM}x{MAX_DIM}",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(data)

    print(f"wrote {out_path} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
