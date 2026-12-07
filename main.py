"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes one short English Bitcoin outlook ending in a Christmas Day 2026
price call to <output dir>/entry.txt (1-800 characters, UTF-8). The output
directory comes from MAKEFUN_OUTPUT_DIR and defaults to /output.

Deterministic: the text is fixed in this file; no network, no randomness,
no clock reads. Run: python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin into Christmas Day 2026: the post-halving supply squeeze is the anchor. "
    "The April 2024 halving cut new issuance to 3.125 BTC per block, and by late 2026 "
    "miners will have sold through most of that reduced flow while US spot ETFs, live "
    "since January 2024, keep absorbing coins on every dip. Exchange balances have "
    "trended down through the cycle, so rallies face thin sell-side supply. "
    "The counterweight is macro: if the Fed holds rates higher into year-end, risk "
    "appetite fades and BTC tracks equities lower; a hot CPI print or a week of ETF "
    "outflows would break the bid. "
    "Call: $148,000 on Christmas Day 2026, range $118,000-$172,000, confidence 55%. "
    "Wrong if: spot ETFs see two straight weeks of net outflows, or BTC closes a week "
    "below $100,000 before December."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
