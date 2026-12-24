# Freeze 9: written before the first real trade (2026-12-24)

Purpose: fix the live version, the stop conditions and the expectations now, so that the first results cannot move the goalposts.

## 1. Decision

The user decided on 2026-12-24: real money on SPY, QQQ, IWM; 50% of the account per trade; review after 10 real trades; small coins stopped.
Healthcare funds (XLV, IBB, XBI) are used for paper practice only. Script: `pine/pullback_v1.pine` v1.1. Record book: `trade_log_v1.xlsx`.

## 2. Frozen rule (unchanged since freeze 5 and 8)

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
| Raising the size to 95% may be considered | 10 real trades, no yellow or red line touched at any time during them, all by the rule, and the user accepts a 17% drawdown and an 11% loss of the account in one trade |
| Review not passed | Stay at 50%. Review again after the next 10 trades, looking at those 10 only |
| Restart after a red light with every trade done by the rule | 10 more paper trades on the index funds with 6 or more wins, then real money at half size |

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
- With today's prices and a fixed US$3,000 account the expected profit is about NT$2,200 a year (US company fees). A cautious guess, using the random-list result in freeze 8, is about 1.5% a year.

## 5. State at the start

- Closes of 2026-12-23: SPY 0.3%, QQQ 1.6% and IWM 4.8% below their 200-day averages. The exchange is closed on 2026-12-25 and 2027-01-01. Whatever the closes are, none of the three can give a buy signal on 12-24, 12-28, 12-29 or 12-30: the best possible margin over the average with RSI(2) under 10 is negative on each of those days (solved as a linear programme). The first possible signal is the close of 2026-12-31, so the first possible buy is at the open of 2027-01-04.
- Comparable past states (all three below the average, SPY within 2%): 151 days in 65 episodes; half of them saw the next buy signal within 52 trading days, a quarter within 33, three quarters within 82. The shortest wait was 8 trading days.

## 6. Checked before the start

- The script and an independent Python program agree on 681 trades of six funds. The script has not been run on tradingview.com.
- The record book was filled with 14 sets of trades and gives the same results, lights and review answers as a separate Python calculation.
- Both moomoo companies state that a market order entered before the open is held and sent when regular trading starts. No real order was placed.
