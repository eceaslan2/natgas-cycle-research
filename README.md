# NatGas Cycle Research

**Ece Aslan · Independent quantitative research · In progress**

Can a cycle filter improve the timing of natural gas CFD trades once the bid–ask spread is included?

I started with a TradingView indicator and a practical problem. A swing high looks obvious in hindsight. At what point could a trader actually have identified it? I translated that question into a Python simulation that separates pivot time, decision time and execution time.

## A result worth challenging

In one historical comparison, the cycle filter reduced the trade count from 89 to 52. The filtered model gained 5.09R more in total, but it actually earned less in 2022, the strongest year for both models.

![Annual results on the same calendar axis, including years with no trades](annual.png)

| Dukascopy CFD · 2016–2026 | Trend and cost filters | With cycle confirmation |
|---|---:|---:|
| Trades | 89 | 52 |
| Total simulated R | 28.92 | 34.01 |
| Total excluding 2022 | 3.37 | 15.47 |
| Maximum closed-trade drawdown, R | 6.99 | 2.58 |
| Years with trades | 8 | 5 |

One R denotes planned entry-to-stop risk. The results are additive risk units. They do not measure percentage returns. I compared 60 configurations on previously explored data. **This is an exploratory result with substantial selection risk.** Only 11 trades entered the separate annual selection exercise.

[Read the research note](method.md) · [Inspect annual results](annual.csv)

## Run in under a minute

Python 3.11 or later. No dependencies, network access, credentials or market data subscription required. From the repository root run

```bash
python research.py
python -m unittest discover -s . -v
python verify.py
```

- [research.py](research.py) generates a deterministic synthetic price path and replays a simplified peak-to-peak timing rule at executable quotes. Try changing the spread or the confirmation delay.
- [tests](test_research.py) checks that appending future data leaves earlier decisions unchanged. It also checks fill direction, overlap handling and crossed markets.
- [verify.py](verify.py) reconstructs the totals and the 2022 exclusion from published annual aggregates.

The public demo illustrates timing and costs. It cannot regenerate the historical trades. The historical engine, provider data and account integrations stay private.

## Next experiment

Freeze one rule before collecting new observations. Log every eligible signal, including rejected entries. Compare the frozen model with the same execution engine without a cycle gate. Report all results, including inactive periods.
