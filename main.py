#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. Deterministic: every run writes byte-identical output.
Standard library only, no network.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "In 2027, Bitcoin passes $250,000 the week the first AI agent pays "
    "a human in BTC for real work, code hiring people with no bank in between."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
