#!/usr/bin/env python3
"""Writes one line - the excuse a developer blurts out the instant after
wiping the production database - to /output/entry.txt.

Deterministic: the same line, byte for byte, on every run.
Python 3.13 stdlib only - no network, no reads outside this repository.
"""

import os

LINE = "Don't panic \u2014 the data's still in the WAL. \u2026The WAL I just truncated."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
