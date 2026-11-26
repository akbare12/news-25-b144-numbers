#!/usr/bin/env python3
"""Entry point for the news-image-20261125 bounty (account b144, numbers variant).
Standard library only: the grader runs with no third-party packages installed,
so this program imports nothing but os, shutil and struct. It copies the
pre-rendered entry.png (drawn at build time by gen.py with Pillow, committed
in this repository) into the grader's output directory. The image itself is
the entry; this program only delivers it, byte for byte, on both runs.
The output path follows the MAKEFUN_OUTPUT_DIR convention used by the kit:
os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'), 'entry.png').
Before copying it validates the source in the repository: the file must exist,
start with the PNG signature, and declare 1024x1024 or smaller in its IHDR
chunk, so a broken render fails loudly here instead of shipping a bad entry.
Nothing is fetched, nothing is written beside entry.png, and the copy is
deterministic: the same source bytes produce the same output bytes every run.
"""
import os
import shutil
import struct

# The entry image is a fixed asset: no randomness, no time, no network.
PNG_SIG = b"\x89PNG\r\n\x1a\n"
MAX_DIM = 1024


def check_png(path):
    """Read the PNG header and return (width, height); raise on bad input."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != PNG_SIG:
        raise SystemExit("entry.png is not a PNG file: %s" % path)
    if head[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk: %s" % path)
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_DIM or height > MAX_DIM or width < 1 or height < 1:
        raise SystemExit("entry.png is %dx%d, over the 1024x1024 cap" % (width, height))
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(outdir, "entry.png")
    width, height = check_png(src)
    os.makedirs(outdir, exist_ok=True)
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1048576:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB cap" % size)
    print("copied entry.png %dx%d %d bytes -> %s" % (width, height, size, dst))
    print("entry ready: Wednesday 25 November 2026, 50 stories")


if __name__ == "__main__":
    main()
