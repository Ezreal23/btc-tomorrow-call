#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence of at most 160 characters to /output/entry.txt: an exact
BTC/USD closing price for tomorrow and the one macro catalyst behind it.

The call: Bitcoin closes tomorrow at $46,800 as the Fed's hawkish 2027 rate
signal overwhelms two days of spot ETF inflows and the $47,000 level gives
way. The price is grounded in the market on 10 December 2026: BTC traded
near $47,300, down about 6% after the Fed raised its rate to 4.00-4.25%
and signalled more hikes in 2027, while spot ETFs had just taken in $418.2M
on 8 December and $214.0M on 7 December. One catalyst (the hawkish Fed
signal), one direction (down through $47,000), no hedge.
"""

import os

CALL = (
    "Bitcoin closes tomorrow at $46,800 as the Fed's hawkish 2027 rate "
    "signal overwhelms two days of spot ETF inflows and the $47,000 level "
    "gives way."
)


def main() -> None:
    # Gate check, run before writing: 1-160 characters, one sentence, not
    # only whitespace, UTF-8, and an exact price level present. The call is
    # 148 characters, so it fits with room.
    assert 1 <= len(CALL) <= 160, "call outside the 1-160 character gate"
    assert CALL.count(".") == 1 and CALL.endswith("."), (
        "call must be a single sentence"
    )
    assert "$46,800" in CALL, "call must name an exact price level"
    assert "\n" not in CALL and CALL.strip(), "call must be one line"
    CALL.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
