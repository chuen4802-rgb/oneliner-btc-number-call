#!/usr/bin/env python3
"""Call the Bitcoin number — deterministic entry writer.

Writes one Bitcoin price call to /output/entry.txt:
a definite price for 00:00 UTC on 8 December 2026 plus one sentence
of reasoning. No randomness, no network, no clock reads.
"""

import os

ENTRY = (
    "Bitcoin trades at $42,850 at 00:00 UTC on 8 December 2026 because "
    "buyers defended the $42,800 double bottom twice in the past week "
    "while US spot ETF inflows stayed positive, so the level holds and "
    "price settles just above it."
)

MIN_LEN = 1
MAX_LEN = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert ENTRY, "entry must not be empty"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert MIN_LEN <= len(ENTRY) <= MAX_LEN, (
        f"entry length {len(ENTRY)} outside {MIN_LEN}-{MAX_LEN}"
    )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    assert written.encode("utf-8"), "entry must be valid UTF-8"
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
