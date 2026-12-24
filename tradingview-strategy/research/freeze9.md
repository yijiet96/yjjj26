# Freeze 9: written before the first real trade (2026-12-24)

Purpose: fix the live version, the stop conditions and the expectations now, so that the first results cannot move the goalposts.

## 1. Decision

The user decided on 2026-12-24: real money on SPY, QQQ, IWM; 50% of the account per trade; review after 10 real trades; small coins stopped.
Healthcare funds (XLV, IBB, XBI) are used for paper practice only. Script: `pine/pullback_v1.pine` v1.1. Record book: `trade_log_v1.xlsx`.

## 2. Frozen rule (buy and sell rules unchanged since freeze 6 and 7; the wait after a sale since note 8)

- Buy at the next open when the close is above the 200-day average and RSI(2) is under 10; several at once: the lowest RSI.
- Sell at the next open after a 10-day closing high, a close more than 3% below the 200-day average, or 40 trading days.
- One position at a time. Nothing else is bought on the evening of a sale.
- No change to these numbers because of live results. A new idea is a new version, tested first on data that was not used to build it.

## 3. Gates

| Step | Condition |
|---|---|
| Paper to real money | Two completed paper round trips, both by the rule. Signals on the index funds before that are skipped |
| Yellow light (halve the next trade once; the 50% setting stays, because the account lines depend on it) | Account 7% below its high; 5 or fewer wins in the first 10, 11 or fewer in the first 20; one trade at -11% or worse; average buy 0.10% or more above the open; one trade not by the rule |
| Red light (stop buying) | Account 11% below its high; 4 or fewer wins in the first 10, 10 or fewer in the first 20; one trade at -14% or worse; average buy 0.30% or more above the open; three trades not by the rule |
| Raising the size to 95% may be considered | 10 real trades, no yellow or red line touched at any time during them, all by the rule, no red light so far in the current record book, and the user accepts a 17% drawdown and an 11% loss of the account in one trade |
| Review not passed | A red light comes first: stop buying. Without one, keep the current size and review again after the next 10 trades, looking at those 10 only |
| Red light that goes out again | Still counts: stop buying, sell the open position by the rule |
| Restart, if only the broken-rule or the buy-price light was red | Fix the cause, then two completed paper round trips, both by the rule |
| Restart, if the account, a win count or the worst trade was red (even if some trades were not by the rule) | 10 more paper trades on the index funds with 6 or more wins; with fewer, no restart |
| How a restart works | A new copy of the record book with an empty real-money sheet, the starting amount set to the balance of that day, 50% per trade (also if it was 95% before). Not smaller: at 25% per trade the fixed fees would take 86% to 89% of the gross profit. A second red light of any kind: stop for good. Two account red lights together mean about -21% at 50% per trade, about -29% if one of them comes at 95%, about -36% if both do |
| Changing a light line | Only before the first real trade |

## 4. Expectations before any live result

Redrawn 20,000 times from the 228 back-test trades at 50% per trade, in blocks of three consecutive trades. "No edge" means every trade is shifted so that the average net return is zero.

| | As in the back-test | No edge at all |
|---|---|---|
| Typical wins in the first 10 | 8 | 7 |
| Account after 10 trades, middle value | +3.2% | +0.2% |
| Account after 10 trades, 5% to 95% | -5.1% to +10.5% | -7.9% to +7.4% |
| Account lower than at the start after 10 trades | 26% | 48% |
| The tenth-trade review passes (no light at all) | 85% | 67% |
| Red light within 20 trades | 5.4% | 16.1% |
| At least one light on the four result rows within 20 trades | 28% | 54% |
| 6 or more wins in 10 paper trades (restart rule) | 93% | 85% |

- The tenth-trade review and the restart rule therefore check the execution, not the edge. The review passes two times out of three even if the rule is worthless.
- The user's own record cannot settle it soon: with 110 trades (12 years) the average (+0.61%, spread 3.2%) can be told from zero in only 54% of the redraws, with 220 trades (24 years) in 81%.
- Costs at the size actually used: for an account fixed at US$3,000 with US company fees and today's prices, costs take 39% of the gross profit at 50% per trade (US$4.6 of US$11.7 per trade) and 23% at 95%. Mark 3 of freeze 2 (at most one third) is therefore not met at 50% per trade. The 29% shown elsewhere is the average of a back-test account that grows. Mark 5 (worst trade at most 5% of the account) is not met either: 6.0%.
- Mark 4 of freeze 2 (better than a random uptrend day, after costs) is not met either: +0.23% (-0.20 to +0.64) for the 228 trades after fees and slippage, with no cost charged to the random day. With the same costs on both sides it is +0.48% (+0.05 to +0.90) from 2002 and +0.43% (-0.06 to +0.90) from 2009.
- Freeze 2 asks for all five marks. Two are met (win rate; positive after costs in every period), three are not. By that standard the live version has NOT passed, and 95% per trade has not either (worst trade -11.4% of the account). The first ten trades at 50% of the account are for learning to execute, not because the rule has passed.
- With today's prices and a fixed US$3,000 account the expected profit is about NT$2,200 a year (US company fees). A cautious guess is about 1.3% a year: the middle value of 400 random lists of three non-healthcare funds, run from 2009 at 50% per trade with US fees (23% of them lose; the index list makes 2.5% on the same basis).

## 5. State at the start

- Closes of 2026-12-23: SPY 0.3%, QQQ 1.6% and IWM 4.8% below their 200-day averages. The exchange is closed on 2026-12-25 and 2027-01-01. Whatever the closes are, none of the three can give a buy signal on 12-24, 12-28, 12-29 or 12-30: the best possible margin over the average with RSI(2) under 10 is negative on each of those days (solved as a linear programme). The first possible signal is the close of 2026-12-31, so the first possible buy is at the open of 2027-01-04.
- Comparable past states (all three below the average, SPY within 2%): 164 days, of which 151 were followed by a buy signal so far. Half of these saw it within 52 trading days, a quarter within 33, three quarters within 82; the shortest wait was 8 trading days and the longest 271. They lead to only 14 different signal dates, so this is a rough guide.

## 6. Checked before the start

- The script and an independent Python program agree on 681 trades of six funds. The script has not been run on tradingview.com.
- The record book was filled with 25 sets of trades and gives the same results, lights and review answers as a separate Python calculation. 250 more real-money books (mostly random, with late buys, broken rules, missing answers and all three sizes) were replayed trade by trade: no difference in any light or conclusion.
- Both moomoo companies state that a market order entered before the open is held and sent when regular trading starts. No real order was placed.
