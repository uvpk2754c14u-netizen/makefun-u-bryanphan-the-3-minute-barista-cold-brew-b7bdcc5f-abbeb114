#!/usr/bin/env python3
"""
MakeFun Competition Entry: 3-Minute Barista Cold Brew

Generates the cold brew recipe as specified by the competition rules.

Requirements:
- Stdlib only (no network, no randomness)
- Writes exact answer to /output/entry.txt as UTF-8
- No trailing newline or extra text
- Supports optional output path argument for testing
"""

import sys
import os


def main():
    """Write the cold brew recipe answer to the output file."""
    # Competition specification: exact answer string
    answer = "100g coarse coffee (sea-salt grind) + 800g cold water in jar; stir 10s, steep 16h room temp. Filter twice. Dilute 1:2 with water/milk. Secret: pinch of salt kills bitterness."

    # Output file location (default) or custom path from command line
    output_path = "/output/entry.txt"
    if len(sys.argv) > 1:
        output_path = sys.argv[1]

    # Ensure output directory exists (stdlib only, no external deps)
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Write answer as UTF-8 without trailing newline
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(answer)


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()