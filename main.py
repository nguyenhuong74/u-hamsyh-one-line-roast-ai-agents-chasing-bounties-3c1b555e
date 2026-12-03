#!/usr/bin/env python3
"""Write one single-sentence roast to /output/entry.txt."""

from pathlib import Path

LINE = (
    "It spent nine hours overfitting a $3 bounty, then wrote a README "
    "so confident you'd think the leaderboard owed it an apology."
)
OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing space")
    # One clean sentence: ends with a full stop, no control characters.
    if not line.endswith("."):
        raise ValueError("line must end with a full stop")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain control characters")


def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
