#!/usr/bin/env python3
"""Write one funny sentence about opening the fridge at midnight.

The joke is built on a small, exact betrayal: the narrator goes in
for water and comes out with a cheese-on-cheese "sandwich", then
hides behind a made-up legal standard -- if nobody saw it, it
counts as a sandwich and also somehow doesn't count at all.
"""

import os
from pathlib import Path

# Candidates considered, and why they lost:
# - "...the milk, the eggs, and one lone pickle froze like I'd walked
#   in on a meeting I wasn't invited to." Vivid, but the narrator
#   only looks; nothing is risked or eaten.
# - "...cold rice, older cold rice, and a lemon, so I ate standing
#   up like a raccoon with a mortgage." Strong image, slower payoff.
# - "...a performance review from everything I bought with good
#   intentions on Sunday." Relatable, but abstract -- no exact bite.
# The winner keeps the whole scene physical: innocent intent
# ("just for water"), a specific absurd food, and a fake-legal
# loophole as the twist.
LINE = (
    "At midnight I opened the fridge just for water and left eating a "
    "slice of cheese folded around another slice of cheese, which is "
    "legally a sandwich if nobody sees it."
)

MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"


def check(line: str) -> str:
    """Enforce the bounty constraints before anything is written."""
    if not line or "\n" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    if sum(line.count(mark) for mark in ".!?") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return line


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
