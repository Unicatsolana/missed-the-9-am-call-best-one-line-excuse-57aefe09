#!/usr/bin/env python3
"""Write the one-line excuse entry for the make.fun bounty.

Usage: python3 main.py [output_dir]
Writes entry.txt into output_dir (default: /output).
"""

import os
import sys

ENTRY = "Sorry, I dreamed you'd moved this to 10, woke at 9:04, and still believed it."


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"

    if "\n" in ENTRY or "\r" in ENTRY:
        print("FAIL: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 120:
        print(f"FAIL: entry is {len(ENTRY)} chars, need 1-120", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(f"Wrote {path} ({len(ENTRY)} chars)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
