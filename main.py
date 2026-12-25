#!/usr/bin/env python3
"""The 2 AM Fridge Excuse — a make.fun bounty entry.

Writes one line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output)
and prints the same line to stdout. Stdlib only.
"""

import os

# 14 words, well under the 100-char / 15-word gate.
ENTRY = "Sorry, the 2 AM light made that cheesecake look like it owed me money."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
