# Freeze 12: more trades without losing the stability

Written 2026-12-31 03:17 UTC (commit time) and committed before any result below was computed.

## Why

The owner said that what they need is a steady indicator they can trade short term with. The rule in use (index trio, freeze 6 and 7) makes 9 trades a year and once went 13 months without one, because it needs a price above the 200-day average. That is hard to work with. This round asks whether other short-term rules, already published by others, can fill the gaps without spoiling the results.

Known before this test:
- The rule in use: 228 trades 2002-2026, 75% wins, +0.61% per trade after costs at 50% of the account.
- The same dips without any trend filter: +4.4% a year instead of +2.6%, deepest fall 20% instead of 9% (50% of the account per trade; README_v1 section 8).
- An article read in round 2 ([QuantSeeker, February 2025](https://www.quantseeker.com/p/turn-of-the-month-strategies-do-they)): the classic turn-of-the-month window (last trading day to the third day of the new month) has mostly disappeared in US funds; the wider window of [Etula, Rinne, Suominen and Vaittinen (2020)](https://doi.org/10.1093/rfs/hhz054), three days before to three days after the last trading day, is still there over the whole sample but has declined since about 2015. No return of a calendar window has been computed in this project.
- An article dated 2026-12-22 ([Quantpedia](https://quantpedia.com/the-internal-bar-strength-effect-revisited-ii-calendar-and-trend-robustness-of-the-ibs-after-2013/)): buying weak closes in 16 stock funds still paid after 2013, above the 200-day average (Sharpe 1.17) and, less, below it (0.36), before costs.
- Selling short after a two-day rise below the 200-day average: 138 trades on the trio, 62% wins, +0.37% [-0.33, +1.02] before the fixed fee. Not good enough, so no short rule is tested again.

## Terms

- Daily bars, 2002-01-02 to 2026-12-23. Signals after the close, orders at the next open. One position at a time, long only.
- Costs as in freeze 11: US$2.2 per order on an account that stays at US$3,000 (0.0733% of the account per order), slippage 2 bp per side for SPY, QQQ, IWM and 5 bp for all other funds. Fractions of shares allowed.
- Idle cash earns nothing. Per-trade figures are prices only; account figures include dividends after 30% tax.
- Position size 95% of the account (main) and 50% (the owner's present choice) are both shown. With a fixed fee, 50% doubles the cost of every trade.

## Setups

| | Name | Buy at the open after | Sell at the open after |
|---|---|---|---|
| A | Pullback (in use, unchanged) | a close above the 200-day average with RSI(2) below 10 | the highest close of 10 days, or a close more than 3% below the 200-day average, or 40 trading days |
| B | Month end | the close of the fifth-last scheduled trading day of the month (so the purchase is on the fourth-last day, three before the last one) | the close of the third trading day of the new month |
| C | Fear rebound | a close below the 200-day average with RSI(2) below 5 (the stricter published threshold) | the first close above the 5-day average, or 10 trading days (the published exit) |

Combination: the position is held as long as at least one setup that asked for it has not ended. A signal of another setup in the fund that is held joins in; signals in other funds are ignored while a position is open. After a sale nothing is bought on the same evening, unless the signal comes from the month-end calendar.

Trading days are counted with the rule-based NYSE holiday calendar, not with hindsight.

Versions of the account: S = everything on SPY; Q = everything on QQQ; W = everything on IWM; T = A and C on the fund of the trio with the lowest RSI(2), B on SPY.

Reported next to them, never used to choose: B with the classic window (buy at the open of the last trading day), C with RSI(2) below 10, a stop at 3 ATR(14), a commission-free broker.

## Marks

Each added setup on its own (B and C, every signal):
1. average after slippage above 0 on the trio, and in at least four of the five periods (2002-08, 2009-14, 2015-19, 2020-22, 2023-26);
2. average above 0 with a 95% interval above 0 on related funds not used here: DIA, MDY, IJR, EFA, EEM, EWJ, EWG, EWU, EWY, EWT, EWZ, FXI;
3. better than the same number of days in the same fund and the same trend state (point estimate above 0, on the trio and on the related funds).

A setup that misses one of these is left out, and the combination is judged without it.

The combination, after all costs, at 95% of the account:
4. at least 60% winning trades overall and at least 55% in every period;
5. average per trade above 0 with a 95% interval above 0 (redraws of calendar months), and above 0 in every period;
6. can be worked with: at least 15 purchases a year on average, and never more than 65 trading days (three months) without holding or buying;
7. costs eat at most one third of the gross result;
8. steady: at least 19 of 25 calendar years end above zero, the worst year is not below -15%, the deepest fall is at most 25%.

*Passed* = 4 to 8. *Usable with a warning* = 4, 5 and 6, and one of 7 and 8 missed. *Not better than the rule in use* = anything else; then the owner is told that more trades cost stability.

If several versions pass, the one-fund versions come before the trio (one chart, and TradingView's own report shows exactly what is traded), and SPY before QQQ before IWM, unless the later one has more winning years and a smaller fall.

## For information only

- The three setups on 0050 (Taiwan costs) and the month-end window on Bitcoin and Ether, because the owner can also trade these.
- S&P 500 index since 1950, Nasdaq Composite since 1971 (next-close fills, no dividends), by era.
- Long-term Treasury bonds in the last four trading days of the month, built from the official yield curve, because it is a published effect in another market ([Hartley and Schwarz 2019](https://doi.org/10.2139/ssrn.3440417)).

## Prediction

B: 58-62% wins, +0.3% to +0.5% per trade before the fee, weaker since 2015, one weak period. C: 60-66% wins, +0.4% to +0.8%, with single losses above 10% in 2002 and 2008. Combination: 17-22 purchases a year, 65-68% wins, 5-7% a year at 95%, a fall of 20-28%, 18-20 winning years. Mark 7 is the one most likely to fail.

## Result (added 2026-12-31, after the plan above was committed)

### Setups on their own

2002-2026, every signal, after slippage, before the fixed fee. Brackets: 95% interval, whole months redrawn.

| | Trio: trades, wins, average | 12 related funds: trades, wins, average | Better than other days in the same trend state (trio / related) | Marks 1-3 |
|---|---|---|---|---|
| A pullback (in use) | 467, 76%, +0.80% [+0.40, +1.18] | 1,560, 71%, +0.71% [+0.32, +1.07] | +0.40 [-0.01, +0.81] | not judged again |
| B month end | 897, 62%, +0.47% [+0.12, +0.81]; all five periods above 0 | 3,515, 59%, +0.55% [+0.18, +0.91] | +0.17 [-0.17, +0.51] / +0.32 | **passed** |
| C fear rebound | 216, 67%, +0.81% [+0.20, +1.40]; all five periods above 0 | 1,144, 63%, +0.36% [-0.17, +0.89] | - | **missed mark 2, left out** |

### Whole account, US$3,000, after all costs

| 95% of the account per trade | Trades (a year) | Wins | Average trade | Costs / gross | A year | Deepest fall | Years above 0 | Worst year | Longest wait | Marks 4-8 |
|---|---|---|---|---|---|---|---|---|---|---|
| Trio, A only (in use) | 228 (9.1) | 76% | +0.66% [+0.25, +1.07] | 23% | +5.6% | 18% | 19 of 25 | -10% (2008) | 271 days | 6 missed |
| **Trio, A + B** | 344 (13.8) | 69% | +0.54% [+0.22, +0.84] | 27% | +6.8% | 21% | 19 of 25 | -15% (2002) | 21 days | **6 missed** |
| SPY, A + B | 320 (12.8) | 68% | +0.45% [+0.17, +0.73] | 30% | +5.4% | 19% | 20 | -17% (2002) | 17 days | 6, 8 missed |
| QQQ, A + B | 316 (12.6) | 67% | +0.49% | 29% | +5.4% | 38% | 18 | -35% (2002) | 17 days | 6, 8 missed |
| IWM, A + B | 306 (12.3) | 63% | +0.53% | 27% | +5.8% | 31% | 18 | -16% | 16 days | 6, 8 missed |

"Longest wait" = trading days in a row without a position.

**By the letter of this plan, A + B is "not better than the rule in use".** Mark 6 asks for 15 purchases a year; there are 13.8. The other half of the mark (never more than 65 trading days without a position) is met easily: 21.

**It is offered to the owner anyway, as a judgement made after seeing the result.** The reason: what was missing was regular work for a short-term trader. The longest wait falls from 13 months to one month, there is at least one fixed date every month, and the quality per unit of risk stays about the same. The owner is told that it missed the plan's own mark.

### Trade size and fee

| A + B on the trio | US$2.2 per order (moomoo) | 0.08% of the order (cheapest Taiwan sub-brokerage found) | No commission |
|---|---|---|---|
| 50% per trade | +2.7% a year, 65% wins, fall 12%, costs 46% of gross | +3.7%, 69%, 12%, 27% | +4.8%, 72%, 11%, 5% |
| 95% per trade | +6.8%, 69%, 21%, 27% | +6.7%, 69%, 21%, 27% | +9.0%, 72%, 20%, 5% |

The fee matters more than any fine-tuning of the rule. The fee is charged as a share of a US$3,000 account; if the account grows the share gets smaller.

### Independent checks

**Recomputed from the text only**, without seeing the code: 344 trades, 69.19% wins, +0.536% per trade, +6.82% a year, deepest fall 21.23%, 19 years above zero - the same as here. The text had one unclear sentence: on a month-end evening with QQQ or IWM still held and not due for sale, the position is kept and the month-end purchase is skipped. Reading it the other way (always switch to SPY) gives 415 trades, +6.4% a year, fall 20%.

**Attacked by a second reviewer** (own code, same 344 trades, no use of later prices in 60 of 60 cut tests). The calculation holds. What had to be corrected in the interpretation:

1. A + B is not proven to earn more than A: +1.2 points a year, 95% interval -1.7 to +4.3. Scaled to the same daily swings both earn the same. B adds activity, not quality.
2. The month-end date itself is weak since 2015: SPY earns +0.13% more than in a random 7-day hold [-0.28, +0.51]; since one-day settlement (2024-05-28) -0.15% [-1.08, +0.65] in only 31 months.
3. The date is in a good neighbourhood, not a unique best: a random day of the month does as well in about 1 of 13 draws, and starting one or two days earlier was as good. It is not moved because of that.
4. The deepest fall depends on being filled at the open: 29% when buying at the close, 34% when buying and selling at the close. Plan for 25-35%.
5. The marks for steadiness are met without any margin: 19 good years were needed; 2025 (+0.2%) and 2018 (+0.5%) are among them. With 5 bp slippage per side there are 17.
6. The trio is the best of four versions, which flatters it by about 0.8 points a year. About half of the result is the general rise of the market.
7. Cautious estimate for the next years at 95% per trade: **4 to 4.5% a year after the fee**, about US$120-135 on US$3,000.

Holding SPY over the same years: about 9.1% a year (dividends after 30% tax) with a fall of 56%.

### Sensitivity (one setting changed at a time, 95% per trade)

| Changed | A year | Deepest fall |
|---|---|---|
| Month-end purchase 2 days later to 2 days earlier | +5.6% to +7.4% | 21% to 30% |
| Month-end sale after day 1, 2, 4, 5 | +6.6% to +7.1% | 17% to 31% |
| RSI(2) below 5, 7.5, 12.5, 15 | +5.4% to +6.2% | 20% to 22% |
| Trend average of 100, 150, 250 days | +6.1% to +6.8% | 23% to 30% |
| Sale at the highest close of 5, 7, 15, 20 days | +6.2% to +6.7% | 19% to 24% |
| Every purchase one day late | +5.8% | 30% |
| Slippage 5 bp, 10 bp per side | +6.0%, +4.6% | 22%, 22% |
| Stop at 3 ATR | +6.3% | 21% |

No setting turns the result negative, none is clearly better. Nothing was changed.

### For information

- **S&P 500 index since 1951** (next-close fills, no dividends, same fee): A + B earned +4.5%, +4.4%, +10.1% and +3.8% a year in 1951-69, 1970-89, 1990-2001 and 2002-26. A alone lost 1.9% a year in 1951-69. The deepest fall of A + B was 36%.
- **Classic window** (last trading day to day 3): +0.13% per trade [-0.15, +0.41]. It has faded, as published.
- **Taiwan 0050** after tax and fees: B 204 trades, 53% wins, +0.14% [-0.28, +0.55]. Not usable.
- **Bitcoin, Ether**: month-end window +2.3% and +2.6% per trade over the whole sample, but -0.5% and -1.1% in 2023-26. Not usable.
- **Long-term Treasuries**, last five trading days of the month, built from official yields: +0.44% on average since 1990, +0.29% since 2023, before costs. Real, but too small for this account.

### Published evidence, read again

| | Says |
|---|---|
| [Etula, Rinne, Suominen, Vaittinen 2020](https://doi.org/10.1093/rfs/hhz054), data to 2013 | For. Stocks are sold before the month end to raise cash and recover from three days before to three days after the last trading day |
| [QuantSeeker 2025](https://www.quantseeker.com/p/turn-of-the-month-strategies-do-they) | Mixed. The wide window is still significant over the whole sample, but it "has declined substantially over the past decade" |
| [Nathan, Suominen, Tasa 2026](https://danielrnathan.com/assets/pdf/The_Intramonth_Momentum_Cycle.pdf), working paper | For past-loser stocks the selling now ends about one day later since one-day settlement. Nothing about the index |
| [ChartingLens 2026](https://chartinglens.com/blog/mean-reversion-trading-strategy) | For A: RSI(2) below 10 above the 200-day average on the S&P 500, 312 trades since 1990, 75% wins, +0.53% before costs; the 2010s only +0.17% |
| [Backtrex 2026](https://backtrex.com/en/backtests/connors-rsi-2-sp-500) | Against the size of A's edge: a stricter, long and short version made 1.7% a year in ten years |

No peer-reviewed test of the month-end effect in the US index with data after 2015 was found.

### Prediction, checked

Right: B (62% wins, +0.47%), wins of the combination (69%, slightly above the range), yearly gain, deepest fall, winning years. Wrong: purchases a year (13.8, not 17-22), and the mark that failed (6, not 7).

### Added on 2026-12-31: numbers used in the one-page guide

Two readers checked the guide: one recalculated every number, one read it as a first-time user. The numbers below were not in this file yet. All are for A + B on the trio, 2002-01-02 to 2026-12-23, US$3,000, unless another period is given.

| Statement in the guide | Number |
|---|---|
| Marks 4-8 at 50% of the account per trade (the size in use) | 4 and 5 met; 6 missed (13.8 purchases a year instead of 15), 7 missed (costs 46% of gross instead of at most 33%), 8 missed (17 years above zero instead of 19; worst year -8.5% and fall 12% are inside the limits) |
| Last five years (2022-2026) | 50%: +1.05% a year, 62 trades, 58% wins; 95%: +3.4%, 61% wins |
| How often a month-end date leads to a purchase | 187 of 299 dates (63%); the rest is skipped because a fund is already held |
| Month-end positions sold later than the 4th trading day, because a pullback signal joined | 32 of 187 (17%), median delay 7 calendar days, longest 48 |
| Longest time from a sale to the next purchase / from purchase to purchase | 30 / 72 calendar days |
| Deepest fall if bought and sold at the close instead of the open | 50%: 20%, 95%: 34% |
| Where the average gain per trade comes from | +0.69% before the fixed fee. Holding the same fund for the same number of days from an average day gives +0.37%, so the timing adds +0.33% [-0.00, +0.64]. The fee takes 0.29% at 50% of the account per trade and 0.15% at 95%. Timing after the fee: +0.03% [-0.29, +0.34] at 50%, +0.17% [-0.16, +0.48] at 95% |
| Pullback alone (month-end switched off), 50% per trade | 228 trades, 9.1 a year, 75% wins (73% of 41 in 2022-26; 73-78% in every five-year block), +2.4% a year, +1.9% in 2022-26, fall 10%, worst year -5.9% (2010), 17 good years, costs 39% of gross; longest wait from a sale to the next purchase 394 days (2022-01-24 to 2023-02-22). It misses the same three marks as both together (purchases, costs, good years). Gain per trade before the fee +0.82%, market rise +0.40%, timing +0.41% [-0.01, +0.83], timing after the fee +0.12% [-0.30, +0.54] |
| Month-end purchases since 2022 | 36 (alone or joined with a pullback), 18 of them won |
| Review lines in the trade log for pullback alone | ten trades: yellow at 5 wins (8%), red at 4 (2%); twenty: yellow at 12 (10%), red at 10 (1.3%); same method as for both together (blocks of 3 trades, 20,000 draws). Chance to pass the first review with no gain at all: 69% in both settings |
| Losing trades in a row | longest 5 (twice); three or more in a row 9 times in 25 years |
| If the gross gain per trade is only half of the 25-year average | 50%: about +0.1% a year, 95%: about +1.7% |
| Pullback signals against holding the same number of days from any other day above the 200-day average, before fees | 2002-2026: +0.43% per trade [+0.03, +0.81]; since 2015: +0.33% [-0.31, +0.93]. The first reader got +0.39% [-0.03, +0.78] and +0.33% [-0.33, +0.91] with separate code |

Wording that was corrected: "the next certain purchase" became "the next scheduled purchase"; the panel no longer calls the month-end sale date fixed; the panel's "position of the rule" is now worded so that it cannot be read as the user's own account.
