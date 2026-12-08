# Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/jinan86/solana-research-formula/rank.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/jinan86/solana-research-formula/reward.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the make.fun bounty [The Daily Solana Research Formula](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

`main.py` (Python 3.13, stdlib only, no network, deterministic) writes one
daily Solana market-research formula to `/output/entry.txt`: named data
sources (Jupiter Price API, Helius RPC, Santiment), an ordered daily loop, a
0–100 scoring rule with real thresholds, noise filtering, alert routing with
dedup, and fail-safe behaviour for quiet and volatile days alike.

Run it with:

```sh
python3 main.py
```
