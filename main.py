"""BTC trend bot for make.fun's btc-race-24h-20261201-1800 (bars-replay/v1).

Strategy, in plain terms: ride the trend, cut the loss.
  - Entry: the bar's close breaks above the highest high of the previous
    60 bars (a one-hour Donchian breakout). Buy with all available cash.
  - Exit: a trailing stop. While holding, remember the highest value the
    position has reached at a bar close; sell everything once its value
    falls 100 bps below that peak.
  - Cooldown: after a stop-out, wait 120 bars before the next entry, so a
    choppy market cannot whipsaw the bot in and out of the same range.

Everything is integer arithmetic on the bars the harness sends; there is
no clock, no network and no randomness, so two runs on the same window
emit the same orders. The bot answers every batch with exactly one reply.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))

import makefun_bars

SYMBOL = "CBBTC"

# Bars of history a breakout must clear (one hour of one-minute bars).
BREAKOUT_BARS = 60
# Trailing stop, in basis points below the position's peak close value.
TRAIL_BPS = 100
# Bars to wait after a stop-out before entering again.
COOLDOWN_BARS = 120
# Orders may fill up to this far from the latest close before the harness
# rejects them; the largest one-minute move on the dev window is ~52 bps.
MAX_SLIPPAGE_BPS = 300


class TrendBot:
    """Keeps the bar history and the trailing-stop state."""

    def __init__(self):
        self.highs = []          # high of every bar seen, in order
        self.peak_value = 0      # peak position value at a close, quote units
        self.last_exit_seq = -10 ** 9  # seq of the last stop-out decision

    def on_batch(self, state, batch):
        if state.warming_up:
            return []
        bar = state.latest.get(SYMBOL)
        if bar is None:
            return []
        self.highs.append(int(bar["h"]))

        holding = state.positions.get(SYMBOL)
        if holding is not None and holding.qty > 0:
            value = state.value(SYMBOL, holding.qty)
            if value > self.peak_value:
                self.peak_value = value
            if value * 10000 < self.peak_value * (10000 - TRAIL_BPS):
                # Trailing stop hit: sell the whole position.
                self.peak_value = 0
                self.last_exit_seq = state.seq
                return [{
                    "side": "sell",
                    "symbol": SYMBOL,
                    "qty": holding.qty,
                    "max_slippage_bps": MAX_SLIPPAGE_BPS,
                }]
            return []

        # Flat: look for a breakout above the previous 60 bars' highs.
        if len(self.highs) <= BREAKOUT_BARS:
            return []
        if state.seq - self.last_exit_seq < COOLDOWN_BARS:
            return []
        if state.cash < 1000000:
            # Below the harness minimum notional: a buy would be rejected.
            return []
        prev_high = max(self.highs[-BREAKOUT_BARS - 1:-1])
        close = state.close(SYMBOL)
        if close is not None and close >= prev_high:
            self.peak_value = 0
            return [{
                "side": "buy",
                "symbol": SYMBOL,
                "notional_quote_units": state.cash,
                "max_slippage_bps": MAX_SLIPPAGE_BPS,
            }]
        return []


def main():
    bot = TrendBot()
    makefun_bars.run(bot.on_batch)


if __name__ == "__main__":
    main()
