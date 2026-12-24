# Note 8 - which funds, and one account detail (written AFTER seeing results)

2026-12-24. Unlike freeze 2 to 7 this is not a prediction. It records two decisions that were made after looking at results, so that nobody mistakes them for a test.
The rule itself (P1b, freeze 6 and 7) is unchanged: buy the next open when the close is above the 200-day average and RSI(2) < 10; sell the next open after a 10-day closing high, a close more than 3% below the average, or 40 trading days.

## 1. After a sale, wait for the next close before buying again

The first account figures let the account sell one fund and buy another at the same open. The guide tells the owner not to do that (one order per evening, and with 95% per trade the cash is not free before the sale is filled). An independent re-computation used the simpler reading and got a deeper drawdown. All published account figures now use the simpler reading. It was not chosen because it looks better: yearly growth is about the same and the drawdown is worse.

US$3,000, moomoo US fees, 2 bp slippage, whole shares, 2002-2026, 95% per trade, XLV IBB XBI:

| | same-open switch allowed | wait for the next close (published) |
|---|---|---|
| Trades | 212 | 212 |
| Yearly growth | 4.9% | 5.1% |
| Deepest drawdown | 26% | 29% |

With 98% per trade from 2009 my program and the independent one then agree: 162 trades, 73.5% wins, 8.06% a year, drawdown 29.3% to 29.6%.

## 2. SPY QQQ IWM instead of XLV IBB XBI as the recommended list

Healthcare came first because the owner trades healthcare. Results from 2009 on had been seen for both lists. The comparison below was made last.

| 95% per trade, one position at a time | SPY QQQ IWM | XLV IBB XBI |
|---|---|---|
| Trades, 2002-2026 | 228 | 212 |
| Win rate | 77.6% | 69.8% |
| Mean per trade after costs | +0.73% (+0.33 to +1.12) | +0.69% (+0.18 to +1.16) |
| 2002-2008 / 2009-14 / 2015-19 / 2020-22 / 2023-26 | +0.69 / +0.74 / +0.60 / +0.69 / +0.98 | -0.15 / +1.18 / -0.13 / +1.05 / +1.78 |
| Yearly growth | 6.0% | 5.1% |
| Deepest drawdown | 17% | 29% |
| Longest time without a new high | 2.5 years | 8.2 years |
| Two-year windows (24) that lose | 4 | 11 |

At 50% per trade: 2.6% a year, drawdown 9%, worst trade -6.0% of the account (index); 2.1%, 18%, -7.0% (healthcare).

Reasons for the change, besides these figures:
- The independent check found that the edge is the timing of broad dips, not the choice of fund: bought on the same dates, other funds above their average that had no signal earned the same (difference -0.02%, -0.14 to +0.10). Broad index funds are the direct way to hold that.
- The published evidence for this kind of rule is about index funds.
- 1999-2008 was not used to choose the rule. Every signal there: 137 trades, 74.5% wins, +0.89% (+0.20 to +1.57), and +0.75% (+0.05 to +1.44) better than a random uptrend day of the same fund.
- 32 neighbouring settings (average 100 to 250 days, RSI below 5 to 20, exit after a 5 to 20-day high): from 2009 all 32 make money (2.8% to 6.8% a year); in 2002-2008, 28 of 32 do (healthcare: 30 of 32 and 9 of 32).

What speaks against reading too much into it:
- The lists were compared after the fact; seven lists were looked at. In 2026 healthcare made 34% and the index list 3%.
- 400 random lists of three non-healthcare funds, same account from 2009: median 3.6% a year, 14.5% of them lose. The index list (6.2% with 98% per trade) is in the top quarter, healthcare (8.1%) above 96% of them. A cautious expectation is 3% to 4% a year with 95% per trade.
- Better than a random uptrend day of the same fund: +0.40% (+0.01 to +0.76) for 1999-2026, but only +0.34% (-0.06 to +0.71) from 2002 and +0.26% (-0.23 to +0.70) from 2009.

## 3. Older index history (signal at one close, filled at the next close, 5 bp per side)

| S&P 500 index | Trades | Win rate | Per trade | Worst |
|---|---|---|---|---|
| 1950-1969 | 114 | 66.7% | -0.19% (-0.75 to +0.26) | -9.7% |
| 1970-1989 | 117 | 77.8% | +0.79% (+0.02 to +1.42) | -29.5% (October 1987) |
| 1990-1999 | 87 | 82.8% | +1.27% (+0.81 to +1.70) | -6.8% |
| 2000-2008 | 43 | 79.1% | +0.84% (+0.19 to +1.46) | -6.7% |
| 2009-2026 | 117 | 74.4% | +0.50% (+0.01 to +0.93) | -9.1% |

The Nasdaq Composite lost in 1971-1989 (-0.24%) and the Russell 2000 was flat in 1990-1999 (-0.07%). The pattern is not a law, a win rate of 67% can still lose money, and a crash can cost almost 30% in one trade.

## 4. Simpler alternatives, 2002-2026, 95% per trade, same costs

| | Win rate | Yearly growth | Deepest drawdown | Trades a year |
|---|---|---|---|---|
| This rule on SPY QQQ IWM | 78% | 6.0% | 17% | 9 |
| SPY while above its 200-day average | 34% | 5.4% | 21% | 3 |
| QQQ while above its 200-day average | 28% | 9.0% | 24% | 3 |
| Holding SPY (price only, no costs) | - | 7.7% | 56% | 0 |

These alternatives were only run once and did not go through the checks the rule went through.

## Corrections

- 2026-12-24: two period labels in section 2 said 1993. The price files start in July 1998 (SPY), March 1999 (QQQ) and May 2000 (IWM), and the first signal is on 1999-04-30, so the figures cover 1999 onward. The figures themselves did not change; 117 of the 137 trades are in 2002-2008. The comparison from 2002 was added.
- 2026-12-24: the rule is P1b of freeze 6 and 7, not freeze 5 (which tests the older exit above the 5-day average).
- 2026-12-24: the comparison with a random uptrend day in section 2 counts every signal and deducts slippage only. With more redraws its lower end from 1999 is 0.00, not +0.01. For the live version after broker fees see freeze 9, section 4: +0.23% (-0.20 to +0.64), so mark 4 of freeze 2 is not met.
- 2026-12-24: 1999-2008 was not used to choose the buy and sell rules, but 2002-2008 was part of the comparison between the two lists, so it is not untouched evidence for the choice of list. After broker fees on a 50% order it is about +0.61% (-0.06 to +1.27).
