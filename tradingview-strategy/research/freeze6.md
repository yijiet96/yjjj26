# Freeze 6 - same entry, later exit: rule P1

Written 2026-12-24 05:40 UTC and committed before any of the data sets A to D below was looked at with these exits.

## Why
With US$3,000 the broker's fee is a fixed US$4 per round trip, so the 5-day exit of U1 (+0.38% per trade after fees, 27% of the gross lost to costs) leaves little. The owner also said they like the "wait for the bigger move" style. On data already seen (2009-2026, XLV IBB XBI and SPY QQQ IWM XLK XLF XLE XLU XLP XLY XLI XLB) I looked at 13 exits and 8 loss limits for the same entry. Longer exits earn more per trade and win more often. About half of the extra profit is simply being in a rising market for longer, so the numbers below flatter.

## The rule P1 (long only, daily bars, nothing may be changed after this commit)
- Buy at the next open when the close is above its 200-day average and RSI(2) is below 10.
- Sell at the next open after the first close that is the highest close of the last 10 days (today included).
- Otherwise sell after 40 trading days.
- Variant P1b: also sell at the next open after a close more than 3% below the 200-day average ("the trend is broken").
- Shown next to it: the same with a 20-day high (P2), and U1 (5-day average, 10 days).

Seen data, every signal, 2 bp per side: healthcare funds 331 trades, 77.6% wins, +1.26% [+0.72, +1.76], +0.70% [+0.14, +1.25] better than being long the same fund on any day above its 200-day average for the same number of days; the 11 other funds 1,229 trades, 72.3%, +0.70% [+0.27, +1.03], +0.33% [-0.13, +0.68] better.

## Unseen data
- A: the same 14 funds from their first day to 2008-12.
- B: healthcare funds not used so far, whole history: VHT IHI IHF IHE PPH XPH FBT PJP PBE BBH XHE XHS.
- C: other US-listed stock funds not used so far, whole history: SMH SOXX IGV KRE KBE XRT XHB ITB XME XOP OIH GDX IYR VNQ IYT MDY IJR EFA EEM FXI EWJ EWZ EWT EWY EWG EWU.
- D: the 200 most traded US stocks of each day, dead ones included, 2004 to 2026-03 (information only: the rule is meant for funds).
Cost 5 bp per side for A, B, C and 5 bp per side for D. B overlaps with the seen healthcare funds (same sector, same years), so it says less than A and C.

## Verdict
- *Passed*: A+B+C pooled has at least 60% wins, a 95% interval above 0 for the net mean and for the excess over same-fund uptrend days; and healthcare alone (A healthcare + B) has at least 60% wins, a positive mean and a positive excess.
- *Works, but mostly market exposure*: wins and net mean as above, but the interval of the excess includes 0.
- *Failed*: anything else. Then U1 with the 5-day exit stays the recommendation.
- P1b becomes the default if, on A+B+C, it makes the worst trade smaller and costs less than one third of the net mean. Otherwise it is an option that is off.

## Prediction
Wins 70-75%, net +0.6% to +0.9%, excess +0.2% to +0.4% with an interval close to 0. Weakest in 1999-2002 and for country funds. Stocks (D): wins about 68%, more dispersion, excess about +0.4%.
