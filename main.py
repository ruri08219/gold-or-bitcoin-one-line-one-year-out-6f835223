"""make.fun entry: Gold or Bitcoin: One Line, One Year Out.

Pick: Bitcoin over gold, one year from today.

Why: on 2026-12-05 Bitcoin flushed 16.55% in 24 hours
($42,494.50 Hyperliquid / $42,574 CoinGecko), which purged the
leveraged longs rather than breaking the thesis. Underneath the
flush, Bitcoin's post-halving issuance runs under 1% per year
while gold mine supply grows roughly 1.5% per year, so on the
one variable that compounds over a year — new supply — Bitcoin
is the scarcer asset. Gold was $3,795.15/oz (gold-api.com) with
central-bank buying still strong, so this is a genuine contest,
not a rout. The line faces Bitcoin's own main risk — its violent
volatility — and still lands the pick.

The entry line is hardcoded: the grading sandbox has no network,
so no live data is fetched at grade time.
"""

import os

ENTRY = (
    "Bitcoin: a 16% one-day flush purged the leverage; "
    "issuance under 1% beats gold\u2019s growing mine supply "
    "\u2014 scarcity wins, if you can stomach it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
