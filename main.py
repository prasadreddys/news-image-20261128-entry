"""Copy the bundled front-page image to the output location.

Standard library only. Verifies entry.png is a whole PNG inside the
limits (<=1,048,576 bytes, <=1024x1024, PNG magic, IHDR, IEND), then
copies its exact bytes to /output/entry.png, or to
$MAKEFUN_OUTPUT_DIR/entry.png when that variable is set.
Two runs write identical bytes.
"""
import os
import struct
import sys
import zlib

MAX_BYTES = 1048576
MAX_DIM = 1024


def check_png(data):
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png exceeds 1048576 bytes")
    if len(data) < 8 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if not data.endswith(b"IEND\xaeB`\x82"):
        raise ValueError("PNG missing IEND chunk")
    pos = 8
    width = height = None
    seen_iend = False
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            raise ValueError("truncated PNG chunk: " + ctype.decode("latin-1"))
        chunk = data[pos + 8:pos + 8 + length]
        crc = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])[0]
        if zlib.crc32(ctype + chunk) & 0xFFFFFFFF != crc:
            raise ValueError("bad CRC in chunk: " + ctype.decode("latin-1"))
        if ctype == b"IHDR":
            width, height = struct.unpack(">II", chunk[:8])
            if width > MAX_DIM or height > MAX_DIM or width == 0 or height == 0:
                raise ValueError("PNG dimensions out of range")
        if ctype == b"IEND":
            seen_iend = True
            if end != len(data):
                raise ValueError("trailing bytes after IEND")
            break
        pos = end
    if width is None:
        raise ValueError("PNG missing IHDR")
    if not seen_iend:
        raise ValueError("PNG missing IEND")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    width, height = check_png(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    with open(out, "wb") as f:
        f.write(data)
    with open(out, "rb") as f:
        if f.read() != data:
            raise ValueError("output bytes differ from entry.png")
    print("wrote %s (%dx%d, %d bytes)" % (out, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
