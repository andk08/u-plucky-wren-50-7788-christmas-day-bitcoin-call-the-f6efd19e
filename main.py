#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes one short English Bitcoin outlook (1-800 UTF-8 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, standard library only, no
network: the grader sandbox has no network, so the forecast text is
authored at build time from market data as of 7 December 2026 and baked
into this file as a constant.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, up ~7% on the day after "
    "sliding to $40,953 at the weekend \u2014 its lowest since January 2024 "
    "and down ~37% in a month. The sell-off is driven by fear that AI "
    "advances threaten the encryption Bitcoin rests on, amplified by thin "
    "year-end liquidity. That fear looks overdone: no working break of "
    "SHA-256 exists, and the same scare has faded before. The washout has "
    "flushed leverage while long-term holders are not selling. Call: "
    "$44,000 on Christmas Day, range $38,000\u2013$52,000, confidence 55%. "
    "Wrong if BTC closes below $41,000 or a credible quantum/AI-break "
    "headline lands. Right if it holds $45,000 into the holiday lull."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
