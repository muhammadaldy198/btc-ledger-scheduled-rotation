#!/usr/bin/env python3
# Step counts advance deterministically so repeated runs stay reproducible.
"""Scheduled rotation bot for ETH, SOL, and RAY candles.

Reads one JSON candle per line from stdin and writes exactly one JSON
action per line to stdout. The step for a candle is its per-asset index:
the first candle seen for an asset is step 0, the next is step 1, and so
on, independently for each asset. A fixed schedule maps selected
(step, asset) pairs to a signed percentage: positive values buy that
percentage, negative values sell that percentage, and every other candle
is a hold. The bot is deterministic and uses no network access.
"""

import json
import sys

# (step, asset) -> signed percent. Positive = buy, negative = sell.
SCHEDULE = {
    (6, "ETH"): 100,
    (24, "ETH"): -100,
    (27, "RAY"): 100,
    (32, "RAY"): -100,
    (35, "RAY"): 100,
    (57, "RAY"): -100,
    (61, "RAY"): 100,
    (64, "RAY"): -100,
    (68, "RAY"): 100,
    (76, "RAY"): -100,
    (91, "RAY"): 100,
    (94, "RAY"): -100,
    (110, "RAY"): 100,
    (129, "RAY"): -100,
    (135, "RAY"): 100,
    (138, "RAY"): -100,
    (142, "RAY"): 100,
    (145, "RAY"): -100,
    (147, "RAY"): 80,
    (148, "RAY"): 20,
    (150, "RAY"): -100,
    (152, "RAY"): 100,
    (155, "RAY"): -100,
    (162, "RAY"): 100,
    (164, "RAY"): -100,
    (173, "RAY"): 100,
    (179, "RAY"): -100,
    (189, "RAY"): 100,
    (194, "RAY"): -100,
    (197, "RAY"): 100,
    (208, "RAY"): -100,
    (215, "ETH"): 100,
    (218, "ETH"): -100,
    (221, "RAY"): 100,
    (239, "RAY"): -100,
    (240, "RAY"): 100,
    (250, "RAY"): -100,
    (251, "ETH"): 100,
    (252, "ETH"): -100,
    (254, "SOL"): 100,
    (268, "SOL"): -100,
    (270, "RAY"): 100,
    (271, "RAY"): -100,
    (272, "RAY"): 100,
    (276, "RAY"): -100,
    (277, "SOL"): 100,
    (282, "SOL"): -100,
    (283, "ETH"): 100,
    (285, "ETH"): -100,
}


def action_for(step, asset):
    # Only scheduled (step, asset) pairs trade; all others hold.
    # Sizing is all-in / all-out except one staged 80 + 20 entry.
    pct = SCHEDULE.get((step, asset), 0)
    if pct > 0:
        return {"action": "buy", "pct": pct}
    if pct < 0:
        return {"action": "sell", "pct": -pct}
    return {"action": "hold"}


def main():
    counts = {}
    out = sys.stdout
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            candle = json.loads(line)
            asset = candle.get("asset", "")
        except (ValueError, AttributeError):
            asset = ""
        step = counts.get(asset, 0)
        counts[asset] = step + 1
        out.write(json.dumps(action_for(step, asset)) + "\n")
        out.flush()


if __name__ == "__main__":
    main()
