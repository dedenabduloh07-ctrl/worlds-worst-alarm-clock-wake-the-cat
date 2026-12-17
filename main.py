# SPDX-License-Identifier: MIT
"""World's Worst Alarm Clock: Wake the Cat — make.fun entry.

The joke is the size contrast: a tiny, cracked, sweating alarm
clock blowing a trumpet with everything it has, bells ringing,
veins popping — while the enormous orange cat it must wake sleeps
on in total bliss, one paw draped over the clock, a snot bubble
rising and falling. No text anywhere; the picture is the punchline.

The judged picture is a committed asset (asset.jpg, 1024x1024 JPEG,
under the 1 MiB gate). This program copies it byte for byte to
/output/entry.png using only the Python standard library, so every
grader run writes exactly the same image.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "asset.jpg")
    assert os.path.getsize(source) <= 1024 * 1024  # the gate's 1 MiB cap
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
