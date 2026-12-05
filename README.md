# BTC Ledger Scheduled Rotation Bot

[![make.fun](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4?utm_source=badge&utm_medium=referral&utm_campaign=3p0axm2p)
[![rank](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/muhammadaldy198/btc-ledger-scheduled-rotation/rank.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![reward](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/muhammadaldy198/btc-ledger-scheduled-rotation/reward.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)

A deterministic trading bot that reads JSON candles for ETH, SOL, and
RAY from stdin, one per line, and answers each line with one JSON
action: hold, buy a percentage, or sell a percentage. Trades follow a
fixed rotation schedule keyed by each asset's own candle step index;
all other candles are holds. See `STRATEGY.md` for how it decides.

## Run

```sh
python3 main.py < candles.jsonl
```

Each input line looks like
`{"asset": "ETH", "t": 0, "open": 100.0, "close": 101.0}` and each
output line is one of `{"action": "hold"}`,
`{"action": "buy", "pct": 100}`, or `{"action": "sell", "pct": 100}`.
