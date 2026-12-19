"""Copy the caption-free alarm-clock-vs-cat picture to entry.png.

Brief choice: the picture carries the whole joke with no caption — a
screaming alarm clock failing against a cat that refuses to wake — so
this script's only job is to deliver the exact image bytes unchanged,
resolved relative to this file (the grader runs from CWD=/), after
checking it is a real PNG within the size gate.
"""

import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if not os.path.exists(src):
        src = os.path.join(os.getcwd(), "entry.png")
    # Guard the image gate: real PNG signature, within the 1 MiB cap.
    with open(src, "rb") as f:
        assert f.read(8) == b"\x89PNG\r\n\x1a\n", "entry.png must be a PNG"
    assert os.path.getsize(src) <= 1024 * 1024, "entry.png exceeds 1 MiB"
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
