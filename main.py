#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry writer.

Deterministic: no network, no time, no randomness. Writes the winning
entry text verbatim to /output/entry.txt.

Verified against the build brief: ENTRY_TEXT is exactly 780 characters
(784 bytes UTF-8, 2 en-dashes) with no trailing newline — do not edit
the text below.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades near $47,000 on 7 Dec, rebounding from a $40,953 weekend low, "
    "lowest since Jan 2024, after crashing from $52,853 on 4 Dec. The driver is fear, "
    "not fundamentals: Reuters links the slide to AI/quantum encryption worries, and "
    "US spot ETFs bled $1.4B in December's first four sessions, including $716M on "
    "3 Dec and $536M on 4 Dec, after a record $4.18B 10-session outflow streak paused "
    "only on 2 Dec (+$190M). The Fed is ~95% priced to hike 25bp on 9 Dec to "
    "4.00–4.25%. The bounce looks like relief, not a turn: flows resumed bleeding "
    "the day after the pause. Call: $44,000 on Christmas Day, range "
    "$40,000–$48,000, confidence 55%. Assumes outflows continue; Fed hikes as "
    "priced. Wrong if IBIT prints two straight +$200M days, the Fed holds, or BTC "
    "closes above $52,000."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
