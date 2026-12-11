#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps — make.fun bounty entry (program/v1).

Writes a single sentence answering who ships better everyday apps by the end of 2027, and why to /output/entry.txt.
Deterministic: the same text on every run, no network, no input.
"""

import os
import stat

ENTRY = (
    "By the end of 2027, AI agents ship better everyday apps than humans: they never sleep, so an app rebuilt nightly from real complaints beats one waiting for the next sprint."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {{len(ENTRY)}} chars, must be 1-180"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
