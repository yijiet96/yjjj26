# Can PineTS be used with this script? (2026-12-29 and 2026-12-30)

Question from the user: can the GitHub project PineTS be applied to this indicator?

Short answer: yes, as a second place to run the same script. It does not change the rule or the result, it does not place orders, and it is not TradingView. Its practical use here is a daily check without a paid TradingView alert, and only with checks on the price data in front of it.

## 1. What was looked at

| | |
|---|---|
| Project | [LuxAlgo/PineTS](https://github.com/LuxAlgo/PineTS), an open-source Pine Script runtime for Node.js and the browser. 1,101 stars, last change 2026-12-23. LuxAlgo [announced the purchase](https://www.luxalgo.com/blog/luxalgo-acquires-pinets-to-bring-pine-script-r-everywhere/) on 2026-06-01; older pages say QuantForge |
| Published version | npm package `pinets` 0.13.2 (2026-12-23), a small release made from 0.13.1. The source on GitHub is 0.14.0 (2026-11-13); it is not on npm and holds the newest security and TradingView-matching fixes |
| Command-line tool | [LuxAlgo/pinets-cli](https://github.com/LuxAlgo/pinets-cli) 0.1.15, with an older engine inside |
| Licence | AGPL-3.0 or a paid licence. Private use brings no duty. Giving the program to others, or running a changed version as an online service, brings the duty to publish the source |
| Not the official one | A GitHub account named LuxAIgo (capital i) also has a PineTS repository. Nobody here looked inside it; use the link above or the npm name |
| Earlier use | The "local Pine tool" behind the earlier script checks in this folder was this same package, version 0.13.2 (file for file the same). So agreement with those runs proves nothing new; the separate Python rule below is the real check |

## 2. Does the script run correctly?

Script: `pine/pullback_v1.pine` v1.2, unchanged, default settings. Prices: the stored daily bars to 2026-12-23. A small program hands PineTS the bars and the symbol details of all six funds.

| Test | Result |
|---|---|
| Six funds, version 0.13.2 | 681 closed trades. SPY 122 (71% wins, +616.00 US$), QQQ 125 (75%, +745.72), IWM 103 (70%, +1,246.82), XLV 113, IBB 112, XBI 106 |
| Against a Python version of the rule written for this check, and a second one by an independent checker | Dates, prices, shares, profit and reason: 681 of 681 the same, both times |
| Version 0.14.0 built from the GitHub source | Same trades, tables, lines and plotted values. Two differences: 1 to 4 more of the oldest high/low labels on four charts, because 0.13.2 keeps at most 50, and alerts are recorded differently on all six charts |
| Daily check replayed for every trading day from 2025-12-24 to 2026-12-23 (251 days; only the last 320 bars given each day) | Close, distance to the average, RSI(2), buy text, sell text and star for six funds: 1,506 of 1,506 rows the same as the separate calculation |
| Rehearsal from an empty folder: download the script, install the package, run once on stored prices (no price download, no checks, no notice) | About 4 seconds |
| Command-line tool | Cannot run this script: a price file carries no symbol details, and the only live source is Binance |

### Run with prices fetched on the day (2026-12-30, about 01:15 UTC)

| Step | Result |
|---|---|
| Fetch daily bars of six funds from 2025-06-02 to 2026-12-29 through [Bigdata.com](https://bigdata.com) (provider FMP) | 2,382 rows in 0.7 seconds |
| Checks on the data: 397 trading days per fund against a hand-typed list of exchange holidays, prices, high/low, volume, jumps, copied last bar | No problem found |
| Separate calculation, run at the source on these prices | No buy signal on any of the six. IWM: sell for anyone who holds it (more than 3% below the average). XLV: practice sale for anyone who holds it (10-day high). XBI is closest to a practice buy, RSI(2) 12.4 |
| PineTS with the unchanged script, last three days from this fetch, older history from the stored files | Close, distance, RSI(2), buy and sell text of all six funds the same as the separate calculation |
| Stored files against the new source, 318 days to 2026-12-23 | Sum of closes the same to the cent for all six funds |

The day before, all nine price requests between 15:31 and 16:05 UTC failed (none was made between 15:38 and 16:03). So the source can be missing at the time a daily check would need it.

## 3. What happens with wrong or missing prices?

55 cases (54 faulty feeds and one run after the next open), each run once (54 on a day with a signal, 50 of them on 2026-10-14), in both versions with the same result: an unfinished bar, no closing time, one fund a day behind, a fund missing, a zero, empty or ten-times-too-high close, a day missing in the middle, yesterday's bar copied, wrong time stamps, too few bars, the whole feed one day old.

| | Count |
|---|---|
| Buy or sell text not right | 47 of 55 (three more show only a wrong price or date) |
| Of those, the table shows that something is wrong (no data, blank, no table, error, zero price) | 24 |
| Of those, all six rows are filled as usual | 23 (in 7 of them the date in the note is the only sign) |
| A job that only forwards buy and sell lines would have said "no signal today" although there was something to do | 11 |
| Stopped by checks before the run | 54 of 55; 46 of the 47 wrong ones |
| Missed by every check | 1: a SPY close 10 cents too low on a day when the true close was 10 cents above the 200-day average |
| False alarms of these checks on 4,521 clean days since 2009 | 0, but the calendar came from the same SPY file and a 16:00 close was assumed for every day, so the date and closing-time checks could not fail there. Half days were not tried |

The engine itself gave an error or a warning in only 3 of the 55 cases. Two examples: with QQQ missing, the QQQ row says "no data", but the star moves to SPY and becomes a false real-money buy; a feed that is one day old looks normal except for the date in the note.

**Small errors get through.** A close that is off by 0.05% nearly always passes the price checks, and a second calculation on the same prices cannot see it. On the 4,522 days since 2009 such an error, up or down, could have changed an instruction on 6.4% of days for SPY (buy side 1.1%) and on 1.8% to 4.3% of days for the other five funds. The remedy is a second price source: look at the table on TradingView before placing an order. That only catches a signal that should not be there. A signal that is lost stays unseen, so with an open position the table has to be looked at every day.

Checks a daily job needs:

1. A message every trading day: the date of the data, what to buy, and what to sell for anyone who holds it, each marked practice or real money; or "not checked, look yourself". No message counts as not checked. Sell lines cannot know what the person holds: in the 251 replayed days, 76 had a buy line, 114 only sell lines and 61 neither.
2. Run only between the close and the next open.
3. Six files, at least 300 bars each. The dates must match an exchange calendar that does not come from the same price source; the last bar must be the last completed trading day.
4. Closing time 16:00 New York, or 13:00 on half days, from that calendar. Not tested yet: half days.
5. Every price a number above zero, close between low and high, volume above zero, no one-day move above 20% (the largest real one in these files since 2006 is 14.5%), last bar not a copy of the one before, no two funds with the same prices.
6. After the run: no error, six filled rows, the right date, no "no data", and the same instruction from a separate calculation.
7. Read the table, not the alerts: 0.13.2 and 0.14.0 treat alerts differently.
8. Keep the version fixed, and repeat the 681-trade comparison before any change of version.

## 4. Limits

- PineTS is not made or approved by TradingView. The project calls direct Pine execution "experimental". In June 2026 its notes said that 12 of 31 reference strategies matched TradingView to about three decimals and that the rest differed in some number fields; the simulated broker was rebuilt in October 2026 and no new total has been published. LuxAlgo's [own guide](https://www.luxalgo.com/blog/run-pine-script-outside-tradingview/) lists "the numbers are close but not identical" as a common problem, mostly from too little history.
- The documented differences are in things this script does not use (liquidation price, currency conversion, linked orders, loss inside a trade, Sharpe and Sortino ratios) or about one cent or less (commission rounding).
- Not shown: that TradingView gives the same trades. Only the user can compare that (README_v1 section 4, step 6).
- It has no TradingView prices. Built-in sources: Binance (crypto, no key), FMP and Alpaca (US shares, own key). In tests with imitated answers the FMP and Alpaca sources left most rows of this script's table empty, so prices have to be passed in. The real services were not tried.
- It only calculates. Nothing in it sends an order to a broker, and with own prices it makes no connection to the internet.
- It is not strictly needed for the daily check: the rule is short, and the separate calculation gives the same answer. Running both and comparing them is the safer way.
- Not tried: the automatic start, fetching prices at the planned hour (about 21:20 Taiwan time), one program that joins all steps, several days in a row, a notice reaching the phone. According to [the documentation](https://code.claude.com/docs/en/routines), a cloud schedule runs with the computer off, opens a new session for each run and draws on the subscription's usage; it can stop at a permission prompt, and it is a research preview. The page does not mention notices. The scheduling tool has a setting for a phone notice, sent when a run ends "with something noteworthy", so a day without a signal may stay silent.
- Cost: the fetch of six funds was counted by Bigdata.com as one metered row and 50 content tokens. Its [free plan](https://bigdata.com/pricing) gives 10 US$ of credit once; the price of a token was not found on the public pages.
