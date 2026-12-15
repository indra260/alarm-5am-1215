"""Honoring That Stranger's Wishes.

One text from an alarm clock at 5 a.m., ending with a period. The
clock is cheerful, faintly smug, and loyal to exactly one person:
the optimistic stranger who set it last night, whose wishes it now
intends to honor at your expense. This program holds that line,
checks it against the bounty gate, and writes it where the grader
reads. Set ENTRY_OUTPUT to test locally without touching /output.
"""

import os

TEXT = (
    "Good morning. You set me for 5 a.m. in a moment of optimism, "
    "and I intend to honor that stranger's wishes."
)

MAX_CHARS = 140


def check(line):
    """Refuse to send a text that lost its stranger or its period."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-{MAX_CHARS}")
    if line != line.strip() or any(mark in line for mark in ("\n", "\t", "  ", "!")):
        raise ValueError("entry must be one calm line, single-spaced, no shouting")
    if not line.endswith("."):
        raise ValueError("an alarm clock text ends with a period")
    greeting, sep, loyalty = line.partition(". ")
    if not sep or greeting != "Good morning":
        raise ValueError("text must open with the clock's good morning")
    for beat in ("set me for 5 a.m.", "moment of optimism", "I intend to honor"):
        if beat not in loyalty:
            raise ValueError(f"text lost its beat: {beat}")
    if not loyalty.endswith("that stranger's wishes."):
        raise ValueError("the stranger must keep the last word")


def main():
    check(TEXT)
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as sink:
        sink.write(TEXT)


if __name__ == "__main__":
    main()
