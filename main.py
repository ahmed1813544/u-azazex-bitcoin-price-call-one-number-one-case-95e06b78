#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single short BTC/USD forecast for 21:00 WIB (14:00 UTC) on
5 December 2026 to /output/entry.txt.

The forecast is a fixed, researched call: after the 3 December 2026
NSA-quantum panic flush, leverage is cleared and price is drifting
back toward the realized price. Pure standard library, deterministic,
no network access, no files read.
"""

import os

FORECAST = (
    "BTC $53,800 at 21:00 WIB Dec 5. Dec 3's NSA panic flushed BTC "
    "to $50,700, wiping $2.56B of positions in the biggest flush "
    "in five years. Leverage cleared, price "
    "bounced to $52,100; reclaiming $52,848 realized price pulls "
    "it to $53,800. Risk: new headlines break $50,700."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = FORECAST
    assert 1 <= len(text) <= 280, f"forecast is {len(text)} chars"
    assert text.strip() == text and text.strip(), "forecast must be clean text"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
