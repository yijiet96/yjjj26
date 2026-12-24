# Freeze 2 - rules with a win rate of 60%+ for a NT$100,000 account

Written 2026-12-24 05:12 UTC (commit time), committed before any test below was run. Nothing here is a result.

## Why a new round
The owner's answers change the problem: total capital NT$100,000 (about US$3,000), win rate of 60% or more wanted, both long and short, US healthcare stocks (one broker app), small crypto coins, possibly Taiwan stocks, signals from TradingView. One MNQ contract needs more margin than the whole account, so the intraday futures rule of round 1 cannot be traded.

Already known (round 1 trades, run before this file): adding a profit target to the Nasdaq rule lifts the win rate but lowers the profit: no target 50.0% / +3.6 bp, target 0.67 x stop 59% / +2.5 bp, 0.5 x stop 64% / +1.2 bp (interval includes 0), 0.33 x stop 70% / -0.7 bp. A win rate can be bought; an edge cannot. So the search below is for rules whose edge shows up as frequent small wins (mean reversion), not for tighter targets.

## Pass marks (all must hold, after costs)
1. Win rate at least 60% over the pooled out-of-sample period, and at least 57% in every sub-period with 100 or more trades.
2. Mean net result per trade above 0, 95% interval (bootstrap by calendar week) above 0 over the pooled out-of-sample period; mean above 0 in every sub-period.
3. Costs eat at most one third of the gross result at the order size a US$3,000 account can use.
4. Better than being in the market at random: the mean beats the average return of the same instrument, same side, same trend state and same holding time (interval of the difference above 0).
5. At the suggested size the worst historical trade costs at most 5% of the account and the 1-in-20 one-year drawdown at most 20%.
A rule that fails is reported as failed. Long and short are judged separately.

## US rules: published by others, parameters not touched
- U1, RSI(2) pullback (Connors & Alvarez, 2008/2009): long when close > 200-day average and RSI(2) < 10; exit at the first close above the 5-day average. Short is the mirror: close < 200-day average and RSI(2) > 90; exit at the first close below the 5-day average. At most 10 trading days.
- U2, IBS (Pagonidis 2013): IBS = (close-low)/(high-low). Long when close > 200-day average and IBS < 0.2, exit at the first close with IBS > 0.8. Short is the mirror. At most 10 trading days.
- U3, Double 7 (Connors & Alvarez): long when close > 200-day average and the close is the lowest of 7 days, exit when the close is the highest of 7 days. Short is the mirror. At most 10 trading days.
- Fills: base case next day's open for entry and exit (signal known after the close, order placed at leisure). Also reported: fills at the same close.
- One position per instrument. No stop in the base case; a stop of 3 x ATR(14) from entry and a stop of 2 x ATR(14) are reported next to it, because a small account needs one.
- Out of sample: everything after publication. U1 and U3 from 2009-01, U2 from 2013-06. Sub-periods 2009-14, 2015-19, 2020-22, 2023-26.
- Primary markets: XLV, IBB, XBI (healthcare and biotech funds, no survivorship problem). Robustness: SPY, QQQ, IWM. Then single stocks, survivorship-free archive: the 200 stocks with the highest median dollar volume of the previous 60 days (price at least 5 dollars), and healthcare companies among the 1,000 most traded, from 2019 (the first date with a usable sector list that keeps dead companies).
- Cost: spread and slippage 2 bp per side for the funds, 5 bp per side for stocks, plus the broker's fee per order in dollars at US$1,000 per order (taken from the fee pages once verified; until then both 0 and US$1 per order are shown).
- Predictions: the long side of U1 passes marks 1 and 2 on SPY/QQQ and probably on XLV; the short side fails; single stocks have a lower win rate than funds; edge is smaller after 2015 than before.
- News/volume question (U4), decided in advance: among U1 long signals on stocks, those whose signal day has volume of at least 2 x the 20-day average or an opening gap of at least 1 ATR ("something happened") should bounce less than quiet pullbacks. Reported as the difference, not used to select.

## Crypto small coins: design first, then two untouched periods
- Data: every USDT perpetual ever listed on Binance (public archive, dead ones included), 1-hour bars, real funding. Stock, index, metal and stable-coin perpetuals removed by name.
- Universe on each day, known in advance: median daily dollar volume of the previous 30 days at least 5 million dollars, not among the 20 most traded, listed at least 60 days.
- Periods: design 2020-01 to 2023-12; validation 2024-01 to 2025-06; final 2025-07 to 2026-11. Only the design period may be used to choose. At most three rules go to validation, at most two to the final period, and the final period is opened once.
- Families to look at in design: fading large one-day pumps (short) and one-day crashes (long); U1 on daily and 4-hour bars; both with and without the coin's own trend; funding extremes; trend-line breaks (objective pivots) because the owner uses trend lines.
- Fills at the next bar's open, fee 0.05% per side, slippage by dollar-volume bucket from order-book snapshots, funding as charged. When stop and target are both touched inside one hour, the stop counts.
- Prediction: fading pumps has a win rate above 60% but rare very large losses; buying crashes is weaker; trend-line breaks have a win rate well below 60% at a 1:1 target.

## Taiwan
U1 unchanged on 0050 and on large stocks, with Taiwan's taxes and minimum fee. Prediction: the tax alone removes most of it on single stocks; 0050 long side is borderline.
