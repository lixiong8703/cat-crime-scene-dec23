#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy.

Stdlib-only deterministic renderer: writes /output/entry.png (1024x1024).
A proud, half-lidded cat sits chin-high on its clean rug and presents
the evidence with one extended paw -- overturned flowerpot, spilled
soil, knocked coffee cup -- behind wordless striped barrier tape and
blank evidence cones. No caption, no lettering, no speech bubbles.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from canvas import Canvas, C
from scene import draw


def main():
    cv = Canvas(C("#f6e7c8"))
    draw(cv)
    out = "/output/entry.png"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cv.save_png(out)


if __name__ == "__main__":
    main()
