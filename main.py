"""Cutest Dog Picture Showdown - entry program.

The picture this entry submits (dog.png, a 1024x1024 AI-generated portrait of a
golden retriever puppy) sits beside this file. The program writes it to the
harness output directory unchanged as entry.png, so both graded runs emit
byte-identical images.

The harness runs `python3 main.py` with no arguments; the output directory is
$MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "dog.png")
EXPECTED_BYTES = 791035


def main():
    if not os.path.isfile(PICTURE):
        sys.exit("dog.png is missing beside main.py (%s)" % PICTURE)
    if os.path.getsize(PICTURE) != EXPECTED_BYTES:
        sys.exit("dog.png changed size; expected %d bytes" % EXPECTED_BYTES)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(PICTURE, out_path)

    print("wrote %s (%d bytes)" % (out_path, os.path.getsize(out_path)))


if __name__ == "__main__":
    main()
