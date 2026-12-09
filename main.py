#!/usr/bin/env python3
"""Astral Age Sprint entrypoint (Python 3.13, stdlib only).

The video was made before entry by make_video.py on the author's own
machine. This program hands in the sheet of its stills: it copies
keyframes.jpg (made from video.mp4 with the competition's exact
commands) to $MAKEFUN_OUTPUT_DIR/entry.png and prints that path.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                   "entry.png")

shutil.copyfile(os.path.join(HERE, "keyframes.jpg"), OUT)
print(OUT)
