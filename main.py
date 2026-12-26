#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot — write the entry image to /output/entry.png.

The artwork (ramen.png, beside this file) is a focused octopus chef in a
hachimaki running a busy ramen kitchen, all eight arms on different tasks:
stirring the pot, lifting a swirling arc of noodles, seasoning, ladling
broth, flipping an egg, serving chashu, and ringing the service bell.

Pure standard library. Validates the PNG (signature, IHDR dimensions,
size cap) before copying, and falls back to ./output/entry.png when
/output is not writable.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024  # 1 MiB gate


def validate_png(path: str) -> None:
    """Raise ValueError unless path is a whole 1024x1024 PNG under 1 MiB."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"{path}: {size} bytes, outside 1..{MAX_BYTES}")
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path}: not a PNG (bad signature)")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path}: first chunk is not IHDR")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"{path}: {width}x{height}, expected 1024x1024")


def write_entry(source: str, here: str) -> str:
    """Copy source to /output/entry.png, else ./output/entry.png."""
    last_error = None
    for out_dir in ("/output", os.path.join(here, "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            dest = os.path.join(out_dir, "entry.png")
            shutil.copyfile(source, dest)
            if os.path.getsize(dest) != os.path.getsize(source):
                raise OSError(f"short copy to {dest}")
            return dest
        except OSError as exc:
            last_error = exc
            print(f"cannot write to {out_dir}: {exc}", file=sys.stderr)
    raise OSError(f"no writable output directory: {last_error}")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "ramen.png")
    if not os.path.isfile(source):
        print(f"missing image: {source}", file=sys.stderr)
        return 1
    try:
        validate_png(source)
        dest = write_entry(source, here)
        validate_png(dest)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {dest} (1024x1024 PNG, {os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
