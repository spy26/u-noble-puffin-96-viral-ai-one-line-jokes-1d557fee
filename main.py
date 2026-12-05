#!/usr/bin/env python3
"""Entry program for make.fun competition
u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.

Writes one original one-line AI joke as plain text to /output/entry.txt.
Stdlib only, no network, no external files, fully deterministic.
"""

import os

JOKE = (
    "My AI apologized so many times I started apologizing back, "
    "and now neither of us knows who made the mistake."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
