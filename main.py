#!/usr/bin/env python3
"""Turn $25 into more in 7 days: one line.

Builds the entry line from named parts so the $12 + $13 = $25 split
is explicit in the code, validates it against the judge gate
(UTF-8, 1-240 chars, not whitespace-only, no trailing newline),
writes it to /output/entry.txt, then reads it back and verifies
the written bytes match the intended line exactly.
Stdlib only, deterministic, no network, no CLI arguments.
"""

import os
import stat

# --- Budget (explicit: 12 + 13 = 25) ---
SUPPLIES_COST = 12
FLYERS_COST = 13
STARTING_BUDGET = 25

SUPPLIES = "$12 car-wash soap, sponge and bucket"
FLYERS = "$13 for 50 flyers"
PRICE = "$15 each"
TARGET = "5 washes = $75 by Sunday"
PLAN = "start today with a free demo wash"
FALLBACK = "if nobody books by Tuesday, cut to $10 and offer buy-one-get-one-free"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def build_line() -> str:
    if SUPPLIES_COST + FLYERS_COST != STARTING_BUDGET:
        raise SystemExit(
            f"budget split does not add up: "
            f"{SUPPLIES_COST} + {FLYERS_COST} != {STARTING_BUDGET}"
        )
    intro = f"Split ${STARTING_BUDGET}: {SUPPLIES}, {FLYERS};"
    offer = f"wash neighbors' cars at {PRICE}, {TARGET};"
    action = f"{PLAN}, and {FALLBACK}."
    return " ".join((intro, offer, action))


def validate(line: str) -> bytes:
    if not line or not line.strip():
        raise SystemExit("entry line must not be empty or whitespace-only")
    if line.endswith("\n") or line.endswith("\r"):
        raise SystemExit("entry line must not end with a newline")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )
    try:
        return line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"entry line is not valid UTF-8: {exc}") from exc


def main() -> None:
    line = build_line()
    data = validate(line)

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and verify: exact bytes, length, and permissions.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("verification failed: written bytes differ from entry line")
    if len(written) != len(line.encode("utf-8")):
        raise SystemExit("verification failed: written byte length mismatch")
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        raise SystemExit(f"verification failed: mode is {oct(mode)}, expected 0o644")


if __name__ == "__main__":
    main()
