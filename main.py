#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes one 237-character plan line to /output/entry.txt (UTF-8,
no trailing newline).
"""

import os

LINE = (
    "Split $25: $12 car-wash soap, sponge and bucket, $13 for 50 flyers; "
    "wash neighbors' cars at $15 each, 5 washes = $75 by Sunday; start "
    "today with a free demo wash, and if nobody books by Tuesday, cut to "
    "$10 and offer buy-one-get-one-free."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
