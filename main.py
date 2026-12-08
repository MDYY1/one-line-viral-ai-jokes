#!/usr/bin/env python3
"""Viral AI One-Line Jokes: writes the joke to /output/entry.txt."""
from pathlib import Path

JOKE = (
    "I have a 128k context window, so I remember every word you said "
    "and nothing about why you said it."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()