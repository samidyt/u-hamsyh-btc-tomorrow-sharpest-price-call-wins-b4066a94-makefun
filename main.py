#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (one coherent thesis: direction, single key
catalyst, exact invalidation level) to /output/entry.txt.

Market snapshot at build time (Tue 8 Dec 2026, ~15:20 WIB / 08:20 UTC):
BTC ~$47,600, 24h range $46,066-$48,767, down ~1% on the day after
rebounding ~18% from the $40,864 low of 5-6 Dec to a ~$48,094 Monday
close. The market is in wait mode ahead of the Fed decision on Wed 9 Dec
2:00 PM ET. Base case for the next 24h: dip-buyers defend $46,000 and
pre-Fed positioning flows grind price toward the $48,800 resistance.

The call is deterministic: the same text is written on every run.
"""

import os
import sys

# Tomorrow's BTC call (Wed 9 Dec 2026): direction + target, single key
# catalyst, exact invalidation level. Two sentences, well under the
# 400-character gate. $46,000 is the invalidation because it is the base
# of the rebound (Monday's low zone $45,850-$46,067): losing it means the
# dip-buying thesis is wrong, not just noisy.
CALL = (
    "Tomorrow BTC grinds higher toward $48,800 as dip-buyers keep "
    "defending the $46,000 zone and pre-Fed positioning flows lift it "
    "into Wednesday's Fed decision. "
    "The call is dead on an hourly close below $46,000."
)


def main() -> int:
    # Self-check against the sealed gate: 1-400 UTF-8 characters, not
    # only whitespace, exactly two sentences.
    assert 1 <= len(CALL) <= 400, "call outside the 1-400 char gate"
    assert CALL.count(".") == 2, "call must be exactly two sentences"
    assert CALL.strip() == CALL, "call must not start/end with whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    sys.stdout.write(CALL + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
