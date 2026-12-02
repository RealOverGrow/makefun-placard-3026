#!/usr/bin/env python3
"""Placard from 3026: one sentence of museum copy for a 2026 household
object, written to /output/entry.txt for the make.fun grader."""

import os

LINE = (
    "Recovered from a 2026 kitchen, this countertop air fryer -- a small, "
    "fan-driven oven that crisped food with superheated air -- marks the "
    "brief era when households cooked with hot wind instead of fire, "
    "before the convection hearth replaced it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print("Wrote", path)


if __name__ == "__main__":
    main()
