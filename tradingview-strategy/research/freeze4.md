# Freeze 4 - the one look at the final small-coin period

Written 2026-12-24 05:27 UTC (commit time) and committed before any coin data after 2025-06-30 was looked at.

## What happened in validation (2024-01..2025-06), rules exactly as in freeze3.md
| Rule | Trades (5 slots) | Win rate | Net per trade | Verdict |
|---|---|---|---|---|
| V1 long after a -10% day | 365 | 47.7% | -1.93% [-3.36, -0.47] | failed |
| V2 short after a +15% day | 150 | 54.7% | -0.65% [-3.24, +1.37] | failed |
| V3 trend-line break with BTC's trend | 571 | 53.4% | -0.90% [-2.14, +0.38] | failed |

None met the bar (57% and a mean above 0), so none of them goes on. What went wrong: in 2024-25 BTC was above its 200-day average while small coins as a group were falling, so BTC pointed the wrong way for them.

## One change, made with data up to 2025-06-30 only
The direction is now decided by the small coins themselves: a basket of the 30 most traded coins of the universe (30-day median dollar volume, not in the overall top 20, listed at least 200 days), re-chosen every 1 January and 1 July from data before that date. Group trend = average over the basket of (close / own 200-day average - 1, capped at -0.9 and +3). Above 0: only long; below 0: only short. This can be computed inside a TradingView script. Everything else of V3 is unchanged (swings of 5 bars, 90 days, first close through the line, entry next open, target 1.0 ATR(14), stop 1.5 ATR(14), 120 hours, 5 slots, most traded first).

Design numbers 2020-07..2025-06 (flattering: about 90 more settings were looked at to get here):
- all coins of the universe: 1,432 trades, 60.1% wins, +0.93% per trade [+0.20, +1.67]; long +0.62%, short +1.20%
- only the 30 basket coins (what one person can follow): 680 trades, 56.5% wins, +0.56% [-0.42, +1.54]; long -0.32%, short +1.09%
- neighbouring settings are positive but smaller (swing 3-10 bars: +0.1% to +0.9%); a random day for the same coins and sides gives about 54% wins and -0.3% to -0.5%

## Final test, run once
- **F1**: all coins of the universe, group trend from the basket.
- **F2**: only the 30 basket coins, same group trend.
Reported for both sides together and for long and short separately, with 5 slots; the all-signals number and the random-day control are shown next to it.

Verdict from the final period alone:
- *Passed*: win rate at least 60%, 95% interval of the net mean above 0, costs at most one third of the gross result, better than a random day.
- *Paper trading only*: win rate at least 57% and mean above 0, but not all of the above.
- *Failed*: anything else.

Prediction: the short side stays positive, the long side does not; F1 around 57-59% and +0.5%, F2 around 55% and close to zero. The interval will most likely include zero, so "passed" is unlikely whatever the truth is.
