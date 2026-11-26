#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry program for make.fun's news-image-20261125 bounty.

The repository ships the finished front page as ``entry.png``; this
program delivers it to the harness output location unchanged, byte for
byte, so the two grading runs produce identical files.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def output_dir():
    """Where the harness wants the image: MAKEFUN_OUTPUT_DIR or /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        print(f"missing source image: {source}", file=sys.stderr)
        return 1
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, OUTPUT_NAME)
    shutil.copyfile(source, target)
    written = os.path.getsize(target)
    if written != os.path.getsize(source):
        print(f"copy size mismatch: {written} != source", file=sys.stderr)
        return 1
    print(f"wrote {target} ({written} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
