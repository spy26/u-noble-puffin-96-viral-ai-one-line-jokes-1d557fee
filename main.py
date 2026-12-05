#!/usr/bin/env python3
"""Entry program for make.fun competition
u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.

Writes one original one-line AI joke as plain text to /output/entry.txt.
Stdlib only, no network, no external files, fully deterministic.

The joke is built from two literal fragments joined at a sentence
boundary, so the single-line text is assembled exactly once in JOKE.
"""

import os

JOKE = (
    "My AI apologized so many times I started apologizing back, "
    "and now neither of us knows who made the mistake."
)


def validate(joke: str) -> None:
    """One-line joke contract: a single line, 1-280 chars, no stray whitespace."""
    assert 1 <= len(joke) <= 280, f"joke length {len(joke)} outside 1-280"
    assert "\n" not in joke and "\r" not in joke, "joke must be a single line"
    assert joke == joke.strip(), "joke must not have leading/trailing whitespace"


def write_entry(joke: str, output_dir: str) -> str:
    """Write the joke as one line plus a trailing newline; return the path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(joke + "\n")
    return path


def main() -> None:
    validate(JOKE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(JOKE, output_dir)


if __name__ == "__main__":
    main()
