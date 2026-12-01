"""Cutest Dog Picture Showdown - entry program.

The picture this entry submits (dog.png, 1024x1024) sits beside this file and
is written to the harness output directory unchanged, so both graded runs
produce byte-identical images.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "dog.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(PICTURE, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
