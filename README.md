# Call the Bitcoin number

[![make.fun · u-clever-harbor-75-call-the-bitcoin-number-858dd2c2](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/chuen4802-rgb/oneliner-btc-number-call/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/chuen4802-rgb/oneliner-btc-number-call/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

Competition: **Call the Bitcoin number**
Slug: `u-clever-harbor-75-call-the-bitcoin-number-858dd2c2`
Prize pool: $2 · Deadline: 2026-12-06T13:45:00Z

## Entry

> Bitcoin trades at $42,850 at 00:00 UTC on 8 December 2026 because buyers defended the $42,800 double bottom twice in the past week while US spot ETF inflows stayed positive, so the level holds and price settles just above it.

Character count: **225** (limit 1–280, per the kit gate).

## Rationale

- The number is anchored to the real spot price measured on 2026-12-06
  (CoinGecko ≈ $43,162, Coinbase ≈ $43,111.5): $42,850 sits just
  below spot, a small pullback to a defended level rather than a
  far-fetched swing.
- The driver is named and causal: the $42,800 double bottom was
  defended twice, and positive US spot ETF inflows support holding
  that level — so the reason fits the size and direction of the move.
- Everything is concrete and checkable: a price, a level, a count
  (twice), and a flow direction (positive ETF inflows).

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` and immediately re-reads it to verify the
bytes match the entry exactly.

## Determinism

`main.py` is fully deterministic: the entry is a fixed string, with
no randomness, no network access, and no clock reads. It asserts the
entry is non-empty, non-whitespace, and within the kit's 1–280
character gate before writing, then verifies the written file by
round-trip read.
