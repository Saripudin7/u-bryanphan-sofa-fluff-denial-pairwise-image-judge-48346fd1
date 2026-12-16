# SPDX-License-Identifier: MIT
"""Entry point: write the pre-rendered entry.png to /output/entry.png.

The grader runtime has no Pillow, so the picture is rendered ahead of
time by render.py and shipped in this repository as entry.png. This
program only copies those exact bytes to the output path, using the
standard library alone, so every run produces a byte-identical file.
"""

import os
import shutil
import sys


def source_path():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "entry.png")


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "output", "entry.png")


def copy_bytes(src, dst):
    try:
        shutil.copyfile(src, dst)
    except OSError:
        with open(src, "rb") as fin, open(dst, "wb") as fout:
            while True:
                chunk = fin.read(65536)
                if not chunk:
                    break
                fout.write(chunk)


def main():
    src = source_path()
    dst = output_path()
    try:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        copy_bytes(src, dst)
    except OSError:
        # /output unavailable (local run): fall back beside the cwd.
        dst = os.path.join(os.getcwd(), "output", "entry.png")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        copy_bytes(src, dst)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
