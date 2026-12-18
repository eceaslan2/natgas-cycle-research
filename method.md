# From visual cycles to a falsifiable timing rule

## A failed first attempt

I first treated the distance between two highs as a clock for the next low. In an exploratory set of 580 forecasts, placing the low halfway through the interval reduced the average timing error from 8.01 to 5.87 four-hour bars. Yet only 43.6% fell within four bars of the observed minimum. A uniform random time in each evaluation interval achieved an expected 44.5%. I shifted the research question from precision forecasting to entry selection.

## Controlled comparison

I used 320,177 paired 15-minute bid and ask records for the Dukascopy natural gas CFD from January 2016 through 16 December 2026. Data are UTC. This is a broker-specific series. Results may differ on exchange-traded Henry Hub futures. The midpoint OHLC estimates average corresponding quote fields, whose extremes may occur at different times.

1. Form candidate entries from EMA crossings and regression-channel reactions on completed bars. Screen for rising hourly ADX, prior-day volatility regime, spread relative to ATR and New York trading hours.
2. Compare the same baseline with a gate that accepts agreement from any of three cycle models. These use confirmed peaks, lower regression-band turns and adaptive high windows. A pivot becomes available only after its confirmation delay.
3. Enter at the next contiguous opening quote. Long trades buy at ask and sell at bid. Shorts reverse the sides. Only one position can be open. The filtered run can therefore take signals that were blocked in the baseline.
4. Use a structural stop, trailing protection and a time limit. Stop wins in ambiguous bars. Spread is included. Financing, commissions, latency, market impact and margin constraints are omitted.

## Why the comparison is uncertain

The filtered model took 28 of its 52 trades in 2022. It had no trades in six calendar years. Removing 2022 is a sensitivity check, not an independent test. Annual attribution uses entry year. The final year is partial.

A second exercise selected rules using earlier closed trades after removing the strongest training year. The rule could stay in cash. It took six trades in 2025 and five in 2026 for a combined +9.91R. Those trades came from different annual selections. The broader design had already used the historical sample, so this cannot establish live profitability.

Earlier work explored weekly storage balances and archived weather revisions. Limited overlapping history prevented a meaningful incremental test. Neither variable enters the comparison shown here.

## What would change my conclusion?

A predeclared forward comparison should account for all execution costs and preserve both accepted and rejected signals. If gains disappear under plausible costs or depend on one unusually active period, the cycle filter has little practical support.
