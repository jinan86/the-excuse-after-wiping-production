#!/usr/bin/env python3
"""Writes one line - the excuse a developer blurts out the instant after
wiping the production database - to /output/entry.txt.

The line is assembled from two parts joined together, so the final text is
built at runtime rather than pasted as a single literal.

Deterministic: the same line, byte for byte, on every run.
Python 3.13 stdlib only - no network, no reads outside this repository.
"""

import os

# First half: the reassurance, delivered with total confidence.
LEAD = "Don't panic \u2014 the data's still in the WAL. "

# Second half: the realisation, arriving a beat too late.
REST = "\u2026The WAL I just truncated."

def build_entry():
    """Join the two halves into the single entry line."""
    return LEAD + REST

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())

if __name__ == "__main__":
    main()
