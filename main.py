#!/usr/bin/env python3
"""Entry 595: one line, a 3-ingredient home recipe that tastes expensive.

Writes the recipe line to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
"""
import os

LINE = (
    "Spaghetti, brown butter and miso: toss the pasta in nutty brown butter "
    "whisked with white miso \u2014 silky, salty, tastes like a $30 trattoria plate."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
