# Freeze 10 - do Dow theory, candles and volume improve the rule the owner uses now?

Written 2026-12-29 01:59 UTC and committed before any number asked for below was computed.

## Why
On day one the owner asked for bare price action (candles), Dow theory and volume, and today asked why they are not visible in the strategy. The honest state: the rule contains only Dow's first idea (trade with the main trend, buy the reaction). Swing structure, candle shape and volume were tested, but on other rules: a breakout rule on Taiwan index futures, Nasdaq futures and coins, and volume also on this pullback entry for single stocks with a different exit. They were never tested on the rule and the funds the owner uses now. This file closes that gap.

## Base rule (unchanged, v1.1)
Buy at the next open when the close is above its 200-day average and RSI(2) is below 10. Sell at the next open after the first close that is the highest close of the last 10 days (today included), or is more than 3% below the 200-day average, or after 40 trading days. Long only.

## Data
- Pool E: the 52 US-listed stock funds of freeze 6 (14 + 12 + 26), whole history to 2026-12-23, every signal, one position per fund, 5 bp per side, no broker fee. Check: the part published before (the 14 funds to 2008-12, the other 38 in full) must again give 5,189 trades and +0.68%.
- Pool S: the 200 most traded US stocks of each day, dead ones included, 2004 to 2026-03, same rule, 5 bp per side. Volume means dollar volume here, because of splits.
- Index trio SPY QQQ IWM and healthcare trio XLV IBB XBI: parts of pool E, shown separately.
- Account: US$3,000, 50% per trade, index trio, one position at a time, nothing bought on the evening of a sale, real fees, 2002-2026 (base: +2.6% a year, drawdown 9%).
- Price files are the ones stored on 2026-12-24. Nothing new is downloaded from that source.

## Definitions
Measured at the close of the signal day t, using bars up to t only. Daily bars unless stated.
- Swing high: a bar whose high is strictly above the highs of the 5 bars before it and of the 5 bars after it. Swing low: the mirror with lows. It is known from the close of the 5th bar after it. This is the definition used in freezes 3 and 8, not a new choice.

| Code | Belief | True when |
|---|---|---|
| D1 | Dow: higher highs and higher lows | the newest known swing high is above the one before it, and the newest known swing low is above the one before it |
| D2 | Dow: the last low holds | the close is above the newest known swing low |
| D3 | Dow: the averages must confirm each other | DIA (industrials) and IYT (transports) both close above their own 200-day average; only from the first day IYT has one |
| D4 | Dow: main trend by structure | D1 on weekly bars (calendar weeks, only weeks before the week of t) |
| T1 | averages in order | 50-day average above the 200-day average |
| T2 | the rising trend line holds | among signals whose newest two swing lows are rising: the close is on or above the line through them, extended to t |
| V1 | a healthy pullback is quiet | volume of t below the mean volume of the 20 days before t |
| V2 | panic volume marks the low | volume of t at least 2 times that mean |
| V3 | volume goes with the trend | over the last 50 days including t, total volume of days that closed higher is above that of days that closed lower |
| K1 | the candle recovers | the close is in the upper half of the day's range |
| K2 | hammer | lower shadow at least 2 times the body and at least half of the range |
| K3 | up candle | close above open |
| C1 | full Dow | D1 and D2 |
| C2 | textbook set-up | D1, D2, V1 and K1 all together |

Changes to the rule itself:
- N1, wait for the turn: after a signal do not buy yet. Buy at the next open after the first close, within the next 5 trading days, that is above the previous day's high. Each new signal day restarts the 5 days. The signal is dropped when a close more than 3% below the 200-day average, or a close that is the highest of the last 10 days, comes first or on the same day. Exits unchanged, 40 days counted from the purchase.
- X1, structure stop: the exits as now, and also sell at the next open after a close below the newest swing low known on the signal day. When the signal close is already below it, the low of the signal day is used instead.
- X2, Dow exit instead of the 10-day high and the 40 days: sell at the next open after a close below a level that starts as in X1 and is raised to each newly known swing low that is higher, or after a close more than 3% below the 200-day average.
- S1, Dow alone on SPY, QQQ, IWM: when flat, the newest known swing low is above the one before it, and the close is above the newest known swing high, buy at the next open. Sell at the next open after a close below the newest known swing low. No other condition.

## Statistics
Difference = mean net result with the condition minus mean without it. Intervals by resampling calendar weeks of the purchase. Two intervals: plain 95%, and one that corrects for the 14 looks (99.64%). Periods: to 2008, 2009-14, 2015-19, 2020-22, 2023-26.

## When something is adopted
A condition becomes part of the buy rule only if all of these hold:
1. pool E: the corrected interval of the difference is above 0;
2. the difference is positive in at least 4 of the 5 periods of pool E;
3. it is positive in the index trio and in pool S;
4. account: yearly growth not lower than the base although signals are skipped, or drawdown at least a quarter smaller with at least 85% of the growth.

*Worth watching* (shown as a plus, changes nothing): 2 and 3 hold and the plain 95% interval of pool E is above 0.
N1, X1 and X2 replace the current version only if on pool E the mean is higher overall and in at least 4 of 5 periods, the win rate stays at 60% or more, and the account grows faster.
S1 is information: it shows what a strategy built on Dow structure alone would look like next to the owner's wish for 60% wins.

Whatever comes out, the TradingView script will show swing structure, the last swing low, volume and the candle for the funds, because the owner wants to see them. They change buying or selling only if they pass.

## Predictions
D1, D4, T1, V3 about 0 to slightly positive; D3 slightly positive; D2 and T2 about 0 or slightly negative (deep dips bounce more); V1 slightly negative and V2 slightly positive (heavy selling tends to be reversed); K1, K2, K3 negative (a close near the low bounces more); C1 about 0; C2 negative. N1 earns less in total. X1 lowers both the win rate and the mean. X2 and S1 win less than 50% of the time and win bigger.
There are thousands of trades but only several hundred different weeks, so differences below roughly 0.4 to 0.5 points per trade cannot be told from luck. "Not passed" will mean "no visible help", not "proven useless".

## Addition: a complete textbook set-up (written 2026-12-29 02:07 UTC)
Written after the results of the conditions, N1, X1, X2 and S1 were known, and before this one was run. Reason: S1 buys breakouts. The owner may just as well think of the other textbook way, buying the reaction inside a Dow uptrend when a candle turns, with a stop under the low and the old high as the target. It does not use RSI or the 200-day average at all.
- S2, buy at the next open when at the close of day t all of these hold: D1; D2; the close of the day before t was the lowest close of the 5 days ending there (price came down into yesterday); day t is an up candle (close above open) that closes above the high of the day before, or a hammer (K2); volume of t is above the volume of the day before; the close is below the newest known swing high.
- Sell at the next open after a close at or above that swing high (the target, fixed at purchase), after a close below the lowest low of the 5 days ending with t (the stop, fixed at purchase), or after 40 trading days.
- Same data, costs and periods as above. Shown for pool E, the index trio and the account next to the rule in use. Information only, like S1.
- Prediction: 45% to 55% wins, about +0.1% to +0.3% per trade on pool E, clearly less than the rule in use.
