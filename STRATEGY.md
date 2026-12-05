# Strategy

This bot rotates capital between ETH, SOL, and RAY on a fixed schedule
keyed by step index. Each asset has its own step counter: the first
candle received for an asset is step 0, the second is step 1, and so on,
regardless of how candles for the three assets are interleaved on stdin.

At a scheduled step for a given asset, the bot trades that asset:
a positive percentage buys that share of the available balance, and a
negative percentage sells that share of the current position. Most
trades are all-in or all-out at 100%, so the bot is either fully
committed to the asset it currently holds or fully out of it. One entry
is staged in two parts, 80% followed by the remaining 20% on the next
step, before the position is closed in full a few steps later.

The rotation spends most of its time in RAY, with shorter holding
periods in ETH near the start and again later in the sequence, and two
brief SOL holding periods toward the end. Between scheduled trades the
bot simply holds: every candle that is not a scheduled trade step for
its asset gets a hold response, so positions are left untouched until
their scheduled exit step arrives.

The decision rule depends only on the asset name and its step index.
Prices in the candle payload are not used to trigger trades, which
keeps behaviour identical on every run for the same input stream.
