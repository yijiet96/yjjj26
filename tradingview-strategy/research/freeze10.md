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



## Result (written 2026-12-29 06:33 UTC; the remarks on the index trio per day held and on the lowest quarter of the range added after the last check, 06:41 UTC)
None of the 14 conditions passed, and none reached "worth watching". No change to the rule replaced the current version. The buy and sell rules stay as they are.

Difference per trade in percentage points, with minus without the condition. Pool E has 6,749 trades in 1,005 weeks (70.6% wins, +0.66%), pool S 17,916 trades (66.2%, +0.47%), the index trio 487 trades.

| Code | Share true | Pool E, plain 95% | Periods above 0 | Index trio | Pool S |
|---|---|---|---|---|---|
| D1 higher highs and lows | 54% | +0.12 [-0.14, +0.39] | 3 of 5 | +0.39 | +0.18 [-0.05, +0.43] |
| D2 last low holds | 84% | -0.04 [-0.46, +0.38] | 1 of 5 | -0.45 | -0.09 [-0.44, +0.27] |
| D3 averages confirm | 79% | +0.36 [-0.34, +1.14] | 3 of 5 | +0.75 | +0.29 [-0.33, +0.92] |
| D4 weekly structure | 51% | -0.30 [-0.56, -0.04] | 0 of 5 | -0.16 | -0.15 [-0.39, +0.08] |
| T1 50 over 200 days | 94% | -0.07 [-0.52, +0.41] | 4 of 5 | -0.81 | +0.14 [-0.23, +0.52] |
| T2 trend line holds | 42% | +0.07 [-0.22, +0.35] | 3 of 5 | -0.10 | +0.06 [-0.22, +0.33] |
| V1 quiet pullback | 39% | +0.01 [-0.28, +0.33] | 3 of 5 | -0.08 | +0.05 [-0.22, +0.34] |
| V2 volume 2 times | 12% | +0.30 [-0.17, +0.74] | 3 of 5 | -1.05 (38 trades) | -0.05 [-0.44, +0.37] |
| V3 volume goes with the trend | 66% | +0.20 [-0.08, +0.47] | 3 of 5 | +0.81 | +0.35 [+0.06, +0.64] |
| K1 close in the upper half | 15% | -0.25 [-0.64, +0.16] | 1 of 5 | +0.08 | -0.58 [-0.98, -0.18] |
| K2 hammer | 7% | -0.53 [-1.03, -0.05] | 1 of 5 | +1.22 (27 trades) | -0.56 [-1.01, -0.11] |
| K3 up candle | 10% | -0.10 [-0.59, +0.38] | 3 of 5 | -0.67 | -0.49 [-1.14, +0.07] |
| C1 D1 and D2 | 44% | +0.08 [-0.18, +0.35] | 3 of 5 | +0.09 | +0.16 [-0.06, +0.38] |
| C2 textbook set-up | 3% | -0.13 [-0.73, +0.43] | 2 of 5 | too few | -0.30 [-1.03, +0.36] |

| Version | Trades, pool E | Wins | Per trade | Account, index trio, 50%: yearly, largest fall |
|---|---|---|---|---|
| Rule in use | 6,749 | 70.6% | +0.66% | +2.59%, 9.3% |
| N1 wait for the turn | 5,824 | 71.7% | +0.36% | +1.3% to +1.6%, 9% |
| X1 structure stop | 8,265 | 54.7% | +0.31% | +1.20%, 12.4% |
| X2 Dow exit | 4,847 | 32.9% | +0.65% | +0.31%, 28.6% (healthcare trio +2.50%, 17.3%) |
| S1 Dow breakout only (SPY, QQQ, IWM) | 228 | 40.4% | +0.34% | +0.88%, 20.7% |
| S2 textbook Dow pullback | 2,375 | 46.9% | +0.11% | -1.05%, 33.0% |

- Closest to useful: V3 and D1. As an extra buy condition each leaves the index account where it was (+2.59% and +2.66% a year against +2.59%, with 175 and 164 trades instead of 228) and makes the healthcare account worse (+1.57% a year against +2.13%).
- D3: the whole difference comes from three purchase weeks, mainly the one of 2020-02-24. Without them it is -0.04.
- N1 keeps 46% of the summed profit of pool E and 64% of that of the index trio. The text left open how it ranks two funds that turn on the same evening, hence the range.
- S2: the text does not say which fund to buy when several signal on the same evening (7 evenings). The figures use the lowest RSI(2) first, like the rule in use; the other choices give -1.0% to -1.4% a year. Half to two thirds of the loss is broker fees.
- D4 leaves out 52 early signals without two known weekly swings.
- The predictions were about right. Off the mark: V3 and D3 came out higher than expected, though not proven, and D4 lower.

### Checks
- Rebuilt from the text above by separately written programs: all 6,749 trades, every yes/no label, the accounts and S2 agree trade by trade. No look-ahead found (later bars cut off or replaced by random ones change nothing before the cut).
- One error of mine was found and repaired before anything was published: in X2 the stop was raised at once to a swing low that was already known on the signal day (first figures 5,656 trades, 40.2%, +0.44%; not valid).

### Looked at afterwards (not part of the plan, nothing here is adopted)
- 139 other ways of measuring swings, volume and candles, tried by the second checker: none meets marks 1 to 3 either.
- The lean of V3 and D1 is trend strength. With distance to the 200-day average, 50-day and 200-day return held equal, V3 goes from +0.20 to -0.09 and D1 from +0.12 to -0.11.
- Signals that close in the lowest twentieth of their range earned +1.15% against +0.54% (pool E). Not since 2023 (+0.67% against +0.82%) and not clearly in the index trio (+0.85% against +0.73%). The label on the chart uses the lowest quarter instead: +0.81% against +0.45% in pool E, +0.94% against +0.48% in the index trio, +0.76% against +0.83% in pool E since 2023.
- Higher highs and higher lows instead of the 200-day average as the only trend filter, no sale at 3% below the average in either: 70.0% wins and +0.70% (5 bars), 69.4% and +0.63% (10 bars), 69.8% and +0.65% (20 bars), against 71.7% and +0.76%.
- No trend part at all (no entry filter, no sale at 3% below the average): index account +4.41% a year, largest fall 19.7%. The trend part makes the account fall less, it does not make it earn more.
- S1 with slower swings, index account at 50%: 20 days each side 28 trades, 61% wins, +3.00% a year, fall 22%; weekly bars with 2 weeks each side 41 trades, 49%, +3.09%, 20%; with 3 weeks 27 trades, 56%, +2.95%, 17%. Held 103 to 156 trading days on average. On all 52 funds the same three win only 43% to 46% and earn 1.6 to 2.3 hundredths of a percent per day held, no more than an average day (2.2 to 2.4), so what they earn is mostly the rise of the market itself. The index trio alone earns 3.3 to 3.7 against 2.7 to 2.8 for an average day over the whole history, but from 2002 on, the years of the account, it is 3.4 to 3.8 against 3.4. The separate check puts the gap well inside chance (95% intervals from about -1.8 to +3.8).
- S2 with swings of 2, 3, 4, 6, 7, 8, 9 or 10 bars instead of 5: 45% to 58% wins and -0.87% to +0.23% a year. 5 bars, fixed beforehand, is the worst width.
- Smallest difference pool E can show in 8 of 10 cases: about 0.4 points for D1, D4, C1, T2, V1 and V3, 0.6 to 0.7 for D2, K1, K2, K3, T1 and V2, 1.1 for D3. "Not passed" means no visible help as an extra filter on this rule, not that Dow theory or volume is useless.
