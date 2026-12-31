# Freeze 12: more trades without losing the stability

Written 2026-12-31 03:17 UTC (commit time) and committed before any result below was computed.

## Why

The owner said that what they need is a steady indicator they can trade short term with. The rule in use (index trio, freeze 6 and 7) makes 9 trades a year and once went 13 months without one, because it needs a price above the 200-day average. That is hard to work with. This round asks whether other short-term rules, already published by others, can fill the gaps without spoiling the results.

Known before this test:
- The rule in use: 228 trades 2002-2026, 75% wins, +0.61% per trade after costs at 50% of the account.
- The same dips without any trend filter: +4.4% a year instead of +2.6%, deepest fall 20% instead of 9% (50% of the account per trade; README section 8).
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
