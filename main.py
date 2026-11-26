#!/usr/bin/env python3
"""Texts From Your Future Self — one funny text from your future self.

Deterministic, no network, no input. Writes a single text message
(under 200 characters) to /output/entry.txt, or to the path in the
ENTRY_OUTPUT environment variable when set (used for local checks).
"""

import os

MESSAGE = (
    "It's you from 2040. The sourdough starter you named Gerald outlives "
    "your gym membership, your houseplant, and one marriage. Feed Gerald. "
    "Of everything you start this year, he's the only one that sticks."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    main()
