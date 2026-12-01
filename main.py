#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam — entry program.

Writes one square PNG picture (entry.png, 1024x1024, <= 1 MiB) to the
output directory. The picture is a fresh original illustration of a tiny
robot buddy holding a cup of coffee, made for this competition.

Usage:
    python3 main.py [--out-dir DIR] [--verify-only]

  --out-dir DIR   directory to write entry.png into (default: /output)
  --verify-only   only verify the bundled entry.png, write nothing

Verification performed on the bundled image before it is copied:
  * PNG signature is correct
  * IHDR is the first chunk and declares 1024x1024, 8-bit colour
  * IHDR chunk CRC-32 matches
  * IEND chunk CRC-32 matches and IEND is the last chunk (no trailing data)
  * file size is at most 1,048,576 bytes

Standard library only.
"""

import argparse
import hashlib
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: %s" % message, file=sys.stderr)
    return 1


def read_chunks(data):
    """Yield (type, payload, crc) for each chunk in a PNG byte string."""
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file (bad signature)")
    offset = 8
    while offset + 8 <= len(data):
        length = struct.unpack(">I", data[offset:offset + 4])[0]
        ctype = data[offset + 4:offset + 8]
        end = offset + 8 + length + 4
        if end > len(data):
            raise ValueError("truncated chunk %r" % ctype)
        payload = data[offset + 8:offset + 8 + length]
        crc = struct.unpack(">I", data[offset + 8 + length:end])[0]
        yield ctype, payload, crc
        offset = end
    if offset != len(data):
        raise ValueError("trailing bytes after the last chunk")


def verify_png(path):
    """Verify the bundled entry.png. Returns (ok, message)."""
    try:
        with open(path, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        return False, "cannot read %s: %s" % (path, exc)
    if len(data) > MAX_BYTES:
        return False, "entry.png is %d bytes, over the 1 MiB gate" % len(data)
    try:
        chunks = list(read_chunks(data))
    except ValueError as exc:
        return False, str(exc)
    if not chunks or chunks[0][0] != b"IHDR":
        return False, "IHDR is not the first chunk"
    if chunks[-1][0] != b"IEND":
        return False, "IEND is not the last chunk"
    ihdr_type, ihdr, ihdr_crc = chunks[0]
    if len(ihdr) != 13:
        return False, "IHDR payload is %d bytes, expected 13" % len(ihdr)
    if zlib.crc32(ihdr_type + ihdr) & 0xFFFFFFFF != ihdr_crc:
        return False, "IHDR chunk CRC does not match"
    width, height, bit_depth, colour_type = struct.unpack(">IIBB", ihdr[:10])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return False, "dimensions are %dx%d, expected 1024x1024" % (width, height)
    if bit_depth != 8:
        return False, "bit depth is %d, expected 8" % bit_depth
    if colour_type not in (2, 6):
        return False, "colour type %d is not RGB/RGBA" % colour_type
    if not any(ctype == b"IDAT" for ctype, _, _ in chunks):
        return False, "no IDAT chunk: the PNG carries no pixel data"
    iend_type, iend, iend_crc = chunks[-1]
    if len(iend) != 0:
        return False, "IEND payload is %d bytes, expected 0" % len(iend)
    if zlib.crc32(iend_type + iend) & 0xFFFFFFFF != iend_crc:
        return False, "IEND chunk CRC does not match"
    digest = hashlib.sha256(data).hexdigest()
    return True, ("entry.png OK: %dx%d, %d bytes, sha256 %s"
                  % (width, height, len(data), digest))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", default="/output",
                        help="directory to write entry.png into")
    parser.add_argument("--verify-only", action="store_true",
                        help="only verify the bundled entry.png")
    args = parser.parse_args(argv)

    ok, message = verify_png(SOURCE)
    print(message)
    if not ok:
        return fail(message)
    if args.verify_only:
        return 0

    os.makedirs(args.out_dir, exist_ok=True)
    destination = os.path.join(args.out_dir, "entry.png")
    with open(SOURCE, "rb") as src, open(destination, "wb") as dst:
        dst.write(src.read())
    ok, message = verify_png(destination)
    print("wrote %s: %s" % (destination, message))
    return 0 if ok else fail(message)


if __name__ == "__main__":
    sys.exit(main())
