#!/usr/bin/env python3
"""Copy the committed court-docket image to the output directory.

Standard library only. Reads entry.png next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png (default ./output). Never writes into the
repository directory, so it runs cleanly with a read-only /bot.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    tmp = os.path.join(out_dir, ".entry.png.tmp")
    with open(SRC, "rb") as fsrc, open(tmp, "wb") as fdst:
        shutil.copyfileobj(fsrc, fdst)
    os.chmod(tmp, 0o644)
    os.replace(tmp, dst)
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
