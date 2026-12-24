# Freeze 7 - rule P1b on the owner's other markets, nothing changed

Written 2026-12-24 05:42 UTC and committed before these markets were looked at with this exit.

P1 passed on the unseen funds of freeze6.md, and the loss limit of P1b met its condition (worst trade -26% instead of -46%, cost 0.08 of 0.76 points), so **P1b is the rule from here on**: buy at the next open when the close is above its 200-day average and RSI(2) is below 10; sell at the next open after the highest close of the last 10 days, or after a close more than 3% below the 200-day average, or after 40 trading days.

1. **Taiwan**: 0050, 0056, 00631L (whole Yahoo history), and the TAIEX index 1997-2008 as a stand-in for the years before the funds' data. Cost per round trip: commission 0.1425% x 0.6 each way, tax 0.1%, slippage 0.05% each way (0.37% together).
2. **BTC and ETH** spot, whole Yahoo history, 0.1% each way.
3. **Single US stocks**, dead ones included: the 200 most traded of each day, 2004-2026, and healthcare companies among the 1,000 and 300 most traded, from 2019. 5 bp each way.

Verdict for each of 0050 (with the TAIEX years), BTC+ETH, top-200 stocks, healthcare stocks: *passed* = at least 60% wins, 95% interval of the net mean above 0, positive excess over same-market uptrend days. *Paper trading only* = at least 60% wins and a positive mean. *Failed* = anything else.

Prediction: 0050 wins about 70%, mean +0.3% to +0.6% after costs, interval includes 0. BTC+ETH paper trading only. Top-200 stocks pass, healthcare stocks do not.
