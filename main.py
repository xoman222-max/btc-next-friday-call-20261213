#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Final call, revised at the 2026-12-16 pre-submission recheck
(spot about $45,300, Dec 15 low about $43,666). The original
$50,850 call from 2026-12-13 is falsified: spot broke below
$46,000, Dec 18 aggregate max pain moved $52,000 -> $50,000
($2.56B notional across venues; $51,000 / $1.53B Deribit-only,
put/call about 0.79), and US spot ETFs lost $293M on Dec 14,
a third straight outflow day ($527M over Dec 10/11/14).
BoE and ECB on Dec 17 and BoJ on Dec 18 are all expected to
hike 25bp, so a full magnet move to the pin is not credible;
option-implied 68% range for Friday tops out near $47,930.

Versions sparred at revision:
1. Bearish chase (set aside): $44,180 on ETF outflows plus the
   triple hike. Momentum-only after an oversold flush to
   $43,666 and a bounce back over $45,000; hikes are priced in.
2. Partial pin (chosen): dealer delta-hedging toward the
   $50,000 max pain lifts spot, but the $293M ETF outflow caps
   it well short of the pin. Hence $46,720, not $50,000.

One exact number, one mechanism, no range, no hedge, no advice.
Deterministic: the grader sandbox has no network, so the program
always writes the same bytes to entry.txt.
"""

import os

CALL = (
    "BTC $46,720 next Friday: Dec 18's $2.56B options expiry pins "
    "max pain at $50,000, but Dec 14's $293M ETF outflow caps the "
    "dealer-hedging rebound."
)


def main() -> None:
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars, gate is 1-160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    print(CALL)
    print(f"({len(CALL)} chars, written to {path})")


if __name__ == "__main__":
    main()
