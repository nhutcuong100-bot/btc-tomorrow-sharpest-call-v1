#!/usr/bin/env python3
"""BTC Tomorrow: sharpest price call.

Derives the call's price levels from the crash leg with Fibonacci
retracements, then writes the single two-sentence call to
/output/entry.txt.
"""

import math
import os

# The crash leg: swing high down to swing low.
SWING_HIGH = 59_640
SWING_LOW = 40_833

# Retracement fractions used by the call.
BREAKOUT_FIB = 0.382   # first resistance the call says BTC breaks
TARGET_FIB = 0.50      # where the run ends
INVALIDATION_FIB = 0.236  # level whose loss kills the call

# The catalyst: the Fed's December decision, already priced in.
CATALYST = "the Fed's 19:00 UTC December 9 decision with the 25bp hike already priced in"


def round_half_up(value):
    """Round to the nearest whole dollar, halves away from zero."""
    return int(math.floor(value + 0.5))


def retracement_level(fib):
    """Price at `fib` of the way back up the crash leg."""
    leg = SWING_HIGH - SWING_LOW
    return SWING_LOW + fib * leg


def fmt(price):
    """Dollar price with a thousands separator, no decimals."""
    return f"${price:,}"


def build_call():
    leg = SWING_HIGH - SWING_LOW
    breakout = round_half_up(retracement_level(BREAKOUT_FIB))
    target = round_half_up(retracement_level(TARGET_FIB))
    invalidation = round_half_up(retracement_level(INVALIDATION_FIB))

    first = (
        f"Tomorrow BTC breaks {fmt(breakout)}, the 38.2% retracement of the "
        f"{fmt(SWING_HIGH)}-to-{fmt(SWING_LOW)} crash leg "
        f"({fmt(SWING_LOW)} + 0.382 \u00d7 {fmt(leg)}), and runs to {fmt(target)} (50%) "
        f"as shorts cover into {CATALYST}."
    )
    second = (
        f"Dead on an hourly close below {fmt(invalidation)}, "
        f"the 23.6% retracement."
    )
    return first + " " + second


def main():
    call = build_call()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(call)


if __name__ == "__main__":
    main()
