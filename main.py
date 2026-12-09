#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one sharp ETH call for the next trading day to
$MAKEFUN_OUTPUT_DIR/entry.txt (./output/entry.txt when run locally).

The call is baked in from the live tape checked at build time
(CoinGecko, 2026-12-09 ~14:11 WIB): ETH $1,420.52, -1.87% in 24h;
7-day tape 1645 -> 1614 -> 1412 -> 1328 -> 1431 -> 1443 -> 1428.
A 19% slide from $1,645, a V-bounce that stalled at $1,450, and the
bounce now fading: sellers defend the failed $1,450 retest, so the
call is down toward $1,360, wrong if ETH trades above $1,455.

Deterministic by design: no network, no clock, no randomness at run
time. The same bytes come out of every run.
"""

import os

CALL = (
    "ETH falls to $1,360 tomorrow as sellers defend the failed $1,450 "
    "retest after last week's 19% slide from $1,645; wrong if ETH "
    "trades above $1,455."
)


def main():
    # Gate self-check: the sealed scorer only accepts 1-240 chars of
    # non-whitespace UTF-8 text. Fail loudly here rather than write an
    # invalid entry the judge would list with 0.
    assert 1 <= len(CALL) <= 240, "call must be 1-240 characters"
    assert CALL.strip(), "call must not be only whitespace"
    assert CALL.count(".") <= 2, "call must be one or two sentences"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
