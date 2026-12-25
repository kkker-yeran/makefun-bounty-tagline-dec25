#!/usr/bin/env python3
"""Entry for The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent."""

import argparse
import os

TEXT = (
    "I read the brief, "
    "ship winning code overnight, and collect the bounty "
    "-- you just take the credit."
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the one-line tagline entry.")
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Path to write the entry text to (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    assert TEXT.isascii(), "Entry must be ASCII only"
    assert "\n" not in TEXT and "\r" not in TEXT, "Entry must be a single line"
    assert len(TEXT) < 140, "Entry must be under 140 characters"

    output_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(output_dir, exist_ok=True)
    with open(args.output, "w", encoding="ascii", newline="\n") as f:
        f.write(TEXT + "\n")

    print(TEXT)


if __name__ == "__main__":
    main()
