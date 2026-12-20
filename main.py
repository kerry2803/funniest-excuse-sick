#!/usr/bin/env python3
"""One line, at most 160 characters: funniest excuse for calling in sick."""
import sys

ENTRY = (
    "I told Dana in HR I had food poisoning; the office fridge confessed, "
    "named her tuna sandwich, and demands a lawyer."
)


def main() -> None:
    # Guard: brief cap is 160 characters, entry must stay one line.
    assert len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    out = sys.argv[1] if len(sys.argv) > 1 else None
    if out:
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
