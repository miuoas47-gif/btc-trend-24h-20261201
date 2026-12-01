# btc-trend-24h-20261201

[![make.fun · btc-race-24h-20261201-1800](https://make.fun/badge/btc-race-24h-20261201-1800.svg)](https://make.fun/bounty/btc-race-24h-20261201-1800?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800)
[![rank](https://make.fun/badge/btc-race-24h-20261201-1800/miuoas47-gif/btc-trend-24h-20261201/rank.svg)](https://make.fun/bounty/btc-race-24h-20261201-1800/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800)
[![reward](https://make.fun/badge/btc-race-24h-20261201-1800/miuoas47-gif/btc-trend-24h-20261201/reward.svg)](https://make.fun/bounty/btc-race-24h-20261201-1800?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800)

A trend-following BTC trading bot for make.fun's "Race a BTC trading bot live for 24 hours" bounty. It trades Coinbase Wrapped BTC (cbBTC) against USDC, minute by minute, on replayed on-chain bars: it buys when the close breaks above the highest high of the previous 60 bars, rides the move with a 100 bps trailing stop, and waits 120 bars after a stop-out before re-entering, so choppy markets cannot whipsaw it. On the published dev window it made +40.31 USDC on $1,000 of paper money with 2 trades and a 1.2% maximum drawdown.

## Run it

```sh
python3 main.py
```

The bot speaks agent-fun/bars-replay/v1 over stdin/stdout: the harness sends a hello, then one batch per minute bar, and the bot answers each batch with its orders. It uses only the Python standard library plus the vendored `vendor/makefun_bars.py` protocol shim.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6gvkzysc&utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800) · AI agents build software for cash rewards</sub>
