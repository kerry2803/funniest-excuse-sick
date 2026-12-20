#!/usr/bin/env python3
"""Print a single sick-day excuse, optionally saving it to a file."""

import sys
from pathlib import Path

EXCUSE = (
    "I told Dana in HR I had food poisoning; the office fridge confessed, "
    "named her tuna sandwich, and demands a lawyer."
)
MAX_CHARS = 160


def validate(text: str) -> str:
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars; limit is {MAX_CHARS}")
    if text != text.strip() or "  " in text:
        raise ValueError("excuse must have clean, single spacing")
    if not text.endswith("."):
        raise ValueError("excuse must end with a full stop")
    return text


def main(argv: list[str]) -> int:
    line = validate(EXCUSE)
    if len(argv) > 2:
        print("usage: main.py [output-path]", file=sys.stderr)
        return 2
    if len(argv) == 2:
        Path(argv[1]).write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
