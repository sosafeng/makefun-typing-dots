#!/usr/bin/env python3
"""Typing Dots, Then Nothing: The One-Liner Contest entry.

Prints exactly one line (<=140 characters): the funniest thought while
watching someone type and then stop, with one believable personal detail.
"""

LINE = (
    "Three dots for 90 seconds, then nothing - I ate both fortune cookies "
    "I'd saved for us; I got closure, dessert, and a fortune saying 'wait.'"
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    print(LINE)


if __name__ == "__main__":
    main()
