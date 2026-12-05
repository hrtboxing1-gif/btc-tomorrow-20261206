#!/usr/bin/env python3
"""Bitcoin Price Tomorrow entry: BTC/USD $44,000 at the Dec 6 daily close.

The call targets the Binance BTC/USDT daily close at 00:00 UTC on
7 December 2026 (the day after the entry deadline). Priced 5 Dec ~19:05
UTC, when BTC traded near $43,391 (CoinGecko): it had bounced about 6%
off the $40,800 flash-crash low after a $3.8B liquidation cascade, and
the Dec 4 close was $45,500. The call is a mild grind back toward that
Dec 4 close, stopping just short at $44,000 -- the midpoint of the
crash low and the Dec 4 close, rounded to the nearest thousand.

Standard library only, no network calls, deterministic output.
"""
import os
from pathlib import Path

ENTRY = "Bitcoin closes at $44,000. It bounced off the $40,800 flash-crash low and is holding $43,400; the panic sellers are done and the grind back toward the $45,500 Dec 4 close stops just short at $44,000."

PRICE = "$44,000"
MAX_CHARS = 280


def validate(text: str) -> str:
    """Check the entry against the bounty gate before writing it."""
    clean = text.strip()
    assert 1 <= len(clean) <= MAX_CHARS, "entry must be 1-280 characters"
    assert PRICE in clean, "entry must name the price"
    # One definite call, up front: the entry opens with the price, not a
    # range or a hedge buried in the reasoning.
    assert clean.startswith(f"Bitcoin closes at {PRICE}"), \
        "entry must open with the price call"
    # The reasoning must be concrete: it names the crash low it bounced
    # off and the Dec 4 close it grinds back toward.
    assert "$40,800" in clean and "$45,500" in clean, \
        "entry must name its levels"
    # Exactly one call: the price appears once as the call, never twice.
    assert clean.count(f"Bitcoin closes at {PRICE}") == 1, \
        "entry must make exactly one call"
    return clean


def output_path() -> Path:
    """Resolve the output file from the environment, default /output."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> int:
    text = validate(ENTRY)
    out_path = output_path()
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
