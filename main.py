#!/usr/bin/env python3
"""Write the Daily Solana Research Formula entry to /output/entry.txt.

Deterministic, no network, stdlib only. The formula itself is the entry
text below: an ordered daily research loop with named sources, real
thresholds, alert routing/dedup, and fail-safe behaviour.
"""

import os

ENTRY = """DAILY SOLANA RESEARCH LOOP — 00:00 UTC.
1. INGEST: Jupiter Price API (SOL+top-20); Helius RPC: wallets, tx count, whales >$1M; Santiment: sentiment z-score.
2. SCORE 0-100 = 40% momentum + 30% on-chain + 30% sentiment. Flag if >=70 AND return >=+8% OR whales >=3/day.
3. NOISE: drop if vol <$500k, holders <1k, or move <2x 30d vol; need 2 of 3 signals.
4. ALERT: PagerDuty sev-2 if >=85; Telegram if >=70; dedup asset+signal, 6h cooldown, digest.
5. FAIL-SAFE: stale >15min skip+warn; retry 3x; cost cap $5/day; quiet days x1.5; SOL \u00b110% day re-run hourly; step fails twice -> PIPELINE DOWN."""


def main() -> None:
    text = ENTRY
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(encoded)


if __name__ == "__main__":
    main()
