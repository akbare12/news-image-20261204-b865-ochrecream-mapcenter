#!/usr/bin/env python3
"""Copy the pre-rendered entry.png into the grader output directory (stdlib only)."""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # entry.png is rendered at build time by gen.py; the grader only copies it.
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()
