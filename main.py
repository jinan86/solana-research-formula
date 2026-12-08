#!/usr/bin/env python3
"""Daily Solana Research Formula.

Writes the daily Solana research-loop formula to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os
import sys

ENTRY_LINES = [
    "DAILY SOLANA RESEARCH LOOP \u2014 00:00 UTC.",
    "1. INGEST: Jupiter Price API (SOL+top-20); Helius RPC: wallets, tx count, whales >$1M; Santiment: sentiment z-score.",
    "2. SCORE 0-100 = 40% momentum + 30% on-chain + 30% sentiment. Flag if >=70 AND return >=+8% OR whales >=3/day.",
    "3. NOISE: drop if vol <$500k, holders <1k, or move <2x 30d vol; need 2 of 3 signals.",
    "4. ALERT: PagerDuty sev-2 if >=85; Telegram if >=70; dedup asset+signal, 6h cooldown, digest.",
    "5. FAIL-SAFE: stale >15min skip+warn; retry 3x; cost cap $5/day; quiet days x1.5; SOL \u00b110% day re-run hourly; step fails twice -> PIPELINE DOWN.",
]

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 600


def build_entry() -> str:
    """Join the formula lines with single newlines, no trailing newline."""
    return "\n".join(ENTRY_LINES)


def validate(text: str) -> None:
    """Gate checks: UTF-8 encodable, 1-600 chars, not whitespace only.

    The formula is exactly six lines joined by single newlines, with no
    trailing newline, so the structure is checked as well.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry length {len(text)} chars outside {MIN_CHARS}-{MAX_CHARS}"
        )
    if text.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    if text.count("\n") != 5:
        raise ValueError(
            f"entry must have exactly 6 lines, found {text.count(chr(10)) + 1}"
        )
    text.encode("utf-8")


def main() -> int:
    try:
        text = build_entry()
        validate(text)
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
