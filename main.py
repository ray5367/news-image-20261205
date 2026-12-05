#!/usr/bin/env python3
"""Entry for make.fun news-image-20261205.

Writes the front-page image for Saturday 5 December 2026 to the
output directory. The image itself (entry.png) is drawn at build
time by gen_image.py and committed in this repository; this program
only copies those exact bytes, so the two grading runs produce
identical output.

Standard library only. No network access, no clock reads, no
randomness: the same input bytes always give the same output bytes.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = HERE / "entry.png"


def main():
    if not IMAGE.is_file():
        raise SystemExit("entry.png is missing from the repository")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # A verbatim copy keeps the committed bytes intact: no re-encode,
    # no metadata changes, so repeated runs stay byte-identical.
    shutil.copyfile(IMAGE, out_dir / "entry.png")


if __name__ == "__main__":
    main()
