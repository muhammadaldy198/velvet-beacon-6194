"""Write the entry picture to /output/entry.png.

The picture is a JPEG stored beside this program; the gate accepts a
whole PNG or JPEG at that path, so the bytes are copied unchanged.
"""

import os
import shutil
import sys

OUTPUT_PATH = "/output/entry.png"


def source_picture():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.jpg")


def looks_like_jpeg(path):
    with open(path, "rb") as handle:
        head = handle.read(3)
    return head[:2] == b"\xff\xd8" and os.path.getsize(path) <= 1048576


def main():
    picture = source_picture()
    if not os.path.isfile(picture):
        print("missing entry.jpg beside main.py", file=sys.stderr)
        return 1
    if not looks_like_jpeg(picture):
        print("entry.jpg is not a JPEG within the 1 MiB gate", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    shutil.copyfile(picture, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
