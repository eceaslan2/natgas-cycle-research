"""Small, offline experiment on synthetic two-sided gas-like prices."""
from dataclasses import dataclass
from math import cos, pi
from random import Random


@dataclass(frozen=True)
class Quote:
    bid: float
    ask: float

    def __post_init__(self):
        if not 0 < self.bid <= self.ask < float("inf"):
            raise ValueError("Invalid bid/ask pair")

    @property
    def mid(self):
        return (self.bid + self.ask) / 2


def sample(n=1200, seed=7):
    """A deliberate periodic component makes timing logic easy to inspect."""
    rng = Random(seed)
    for i in range(n):
        mid = 3 + .14 * cos(2 * pi * i / 39) + rng.gauss(0, .025)
        half = rng.uniform(.002, .008)
        yield Quote(mid - half, mid + half)


def signals(quotes, delay=3):
    """Emit (decision index, direction) after a peak is observable."""
    if delay < 1:
        raise ValueError("Confirmation needs at least one observation")
    prices, peaks = [], []
    for t, quote in enumerate(quotes):
        prices.append(quote.mid)
        if t < 2 * delay:
            continue
        window = prices[-2 * delay - 1:]
        if window[delay] == max(window) and window.count(max(window)) == 1:
            peaks.append(t - delay)
        if len(peaks) < 2:
            continue
        period = peaks[-1] - peaks[-2]
        age = t - peaks[-1]
        if period > 2 * delay:
            if age == (period + 1) // 2:
                yield t, 1
            elif age == period:
                yield t, -1


def replay(quotes, decisions, hold=4):
    """One unit at next quote. Output gross midpoint move and net fill P&L."""
    if hold < 1:
        raise ValueError("Holding time must be positive")
    last_exit = -1
    for t, side in decisions:
        if t < 0 or side not in (-1, 1):
            raise ValueError("Invalid decision")
        start, end = t + 1, t + 1 + hold
        if start <= last_exit or end >= len(quotes):
            continue
        a, b = quotes[start], quotes[end]
        gross = side * (b.mid - a.mid)
        net = b.bid - a.ask if side == 1 else a.bid - b.ask
        yield start, end, gross, net
        last_exit = end


if __name__ == "__main__":
    quotes = list(sample())
    trades = list(replay(quotes, signals(quotes)))
    print("Synthetic demonstration | one unit | price differences")
    print(f"Trades {len(trades)}   Midpoint {sum(t[2] for t in trades):+.4f}"
          f"   Bid/ask {sum(t[3] for t in trades):+.4f}")
