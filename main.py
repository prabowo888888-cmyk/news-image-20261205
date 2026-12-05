#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261205 bounty.

This program does exactly one thing: it copies the pre-rendered front-page
image ``entry.png`` that sits next to this script into the output directory
named by the ``MAKEFUN_OUTPUT_DIR`` environment variable.

The grading harness runs the repository read-only, so this script never
creates, modifies, or deletes any file beside itself. Everything it needs is
already in the repository; it performs no network access, uses no randomness,
and always produces the same output bytes, using only the Python standard
library.
"""

import os
import shutil
import sys


def main() -> int:
    """Copy entry.png to the output directory and return an exit code."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if not os.path.isfile(source):
        print(f"entry.png not found next to this script: {source}", file=sys.stderr)
        return 1
    destination = os.path.join(output_dir, "entry.png")

    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
