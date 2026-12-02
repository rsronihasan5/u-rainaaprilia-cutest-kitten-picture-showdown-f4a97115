"""Cutest Kitten Picture Showdown — make.fun entry.

Writes one AI-generated kitten picture to <output-dir>/entry.png.

The picture is shipped in this repo as kitten.png (a single AI-generated
image, made for this competition) and copied byte-for-byte to the output
path. No generation happens at run time, so the output is deterministic
and byte-identical on every run.

Usage:
    python3 main.py [output-dir]

The output directory is resolved in this order:
    1. the first command-line argument
    2. the MAKEFUN_OUTPUT_DIR environment variable
    3. /output

The output directory itself is never removed; only entry.png inside it
is written. After writing, the program validates the gate itself:
the output must be a whole PNG or JPEG (checked by magic bytes),
at most 1,048,576 bytes, and at most 1024x1024 pixels. Any violation
fails loudly with a non-zero exit code.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
ASSET_NAME = "kitten.png"
OUTPUT_NAME = "entry.png"

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"


def resolve_output_dir(argv):
    """Return the output directory, from argv, env, or the default."""
    if len(argv) > 1 and argv[1]:
        return argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def png_dimensions(data):
    """Return (width, height) from a PNG byte string, or None if invalid."""
    if len(data) < 33 or data[:8] != PNG_MAGIC:
        return None
    # IHDR chunk: length (4 bytes) + type "IHDR" (4 bytes) + width + height.
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def jpeg_dimensions(data):
    """Return (width, height) from a JPEG byte string, or None if invalid."""
    if len(data) < 4 or data[:3] != JPEG_MAGIC:
        return None
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            return None
        marker = data[pos + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        if pos + 4 > len(data):
            return None
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if length < 2 or pos + 2 + length > len(data):
            return None
        # SOF markers (except DHT/JPGn) carry width and height.
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    return None


def validate_gate(path, data):
    """Enforce the competition gate; raise ValueError on any violation."""
    if len(data) > MAX_BYTES:
        raise ValueError(
            "gate violated: %s is %d bytes, over the 1,048,576-byte limit"
            % (path, len(data))
        )
    dimensions = None
    if data[:8] == PNG_MAGIC:
        dimensions = png_dimensions(data)
        fmt = "PNG"
    elif data[:3] == JPEG_MAGIC:
        dimensions = jpeg_dimensions(data)
        fmt = "JPEG"
    else:
        raise ValueError(
            "gate violated: %s is neither a PNG nor a JPEG "
            "(unrecognised magic bytes)" % path
        )
    if dimensions is None:
        raise ValueError(
            "gate violated: %s is a %s but its header is truncated or "
            "corrupt" % (path, fmt)
        )
    width, height = dimensions
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            "gate violated: %s is %dx%d, over the 1024x1024 limit"
            % (path, width, height)
        )
    return fmt, width, height


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    asset_path = os.path.join(here, ASSET_NAME)
    if not os.path.isfile(asset_path):
        print("error: bundled image %s is missing" % asset_path,
              file=sys.stderr)
        return 1

    output_dir = resolve_output_dir(argv)
    output_path = os.path.join(output_dir, OUTPUT_NAME)

    # The output directory itself is never removed; create it if needed.
    os.makedirs(output_dir, exist_ok=True)

    # Byte-for-byte copy: the output is deterministic and identical
    # on every run.
    shutil.copyfile(asset_path, output_path)

    with open(output_path, "rb") as handle:
        data = handle.read()

    try:
        fmt, width, height = validate_gate(output_path, data)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1

    print("wrote %s (%s, %dx%d, %d bytes)"
          % (output_path, fmt, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
