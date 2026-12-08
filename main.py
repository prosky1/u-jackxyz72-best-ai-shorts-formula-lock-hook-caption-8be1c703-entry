#!/usr/bin/env python3
"""Best AI Shorts Formula entry.

Writes the 279-character repeatable Shorts formula to /output/entry.txt.
The formula covers the hook lock (first 2 seconds), the caption system,
the second-by-second retention beat map, the tool chain, and how the
three locks carry across a series -- applied beat by beat to the example
Short "I Let My AI Farm a Testnet While I Slept".
"""

import os

ENTRY = (
    "HOOK 0-2s: alarm 06:00 'Slept. My AI traded.' "
    "Loop 'Did it win?' "
    "CAP: word-by-word Anton, white/yellow $#, low 3rd. "
    "BEATS: 0-2 alarm, 3-9 02:00/03:30/05:00, 10-15 FAIL re-hook, "
    "16-22 balance, 23-30 'Withdraw/double?' "
    "TOOLS: GPT4o+11Labs+CapCut 1080p. "
    "SERIES: same locks, new loop"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY == ENTRY.strip(), "entry must not start/end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
