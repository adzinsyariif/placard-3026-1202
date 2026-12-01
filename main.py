#!/usr/bin/env python3
"""Placard from 3026: write one museum wall card sentence to /output/entry.txt."""

import os

ENTRY = (
    "Domestic Wi-Fi router (2026), a small blinking plastic box that households "
    "unplugged for ten seconds whenever the internet stopped working, in the "
    "belief that the waiting, rather than the unplugging, fixed it."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback, exist_ok=True)
        with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
