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
so no live data is fetched at grade time. Before writing, the
line is validated against the competition gate (one line,
1-140 characters, valid UTF-8, not only whitespace); an invalid
line aborts with a clear error instead of writing a bad entry.
"""

import os
import sys

ENTRY = (
    "Bitcoin: a 16% one-day flush purged the leverage; "
    "issuance under 1% beats gold’s growing mine supply "
    "— scarcity wins, if you can stomach it."
)

MAX_CHARS = 140


def validate_entry(text: str) -> None:
    """Validate the entry against the competition gate.

    Raises SystemExit with a clear message if the line is invalid,
    so a bad entry is never written.
    """
    if not isinstance(text, str):
        sys.exit("entry invalid: not a string")
    if not text.strip():
        sys.exit("entry invalid: only whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(
            f"entry invalid: {len(text)} chars, exceeds {MAX_CHARS}"
        )
    if len(text) < 1:
        sys.exit("entry invalid: empty")
    if "\n" in text or "\r" in text:
        sys.exit("entry invalid: must be exactly one line")
    # Valid UTF-8 round-trip check (str is already decoded, but the
    # encode step proves it can be written as UTF-8 bytes).
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        sys.exit(f"entry invalid: not valid UTF-8: {exc}")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    # Verify the round-trip: the bytes on disk must equal the entry that
    # passed validation, so a partial or corrupted write is never silent.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            sys.exit("entry invalid: written file does not match validated entry")


if __name__ == "__main__":
    main()
