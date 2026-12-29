# Freeze 11: is it worth more than a deposit, and what would be?

Written 2026-12-29 06:55 UTC and committed before any result below was computed.

## Why

The owner looked at the live version (index funds, 50% of the account per trade, +2.6% a year in the back-test) and said it earns less than a time deposit. Two things were missing so far: a comparison on equal terms (the published figures give idle cash no interest at all), and a test of versions that keep more money at work.

Known before this test: the published yearly growth of the live version (+2.6%) and of the 95% version (+6.0%), both without interest and dividends; SPY held +7.7% without dividends; the 200-day trend version on SPY +5.4% and on QQQ +9.0% (95%, no interest); about half of the edge of the dip rule is plain market exposure, and it is not proven better than a random day in an uptrend. The average 4-week bill rate 2002-2026 (1.7%) and today's rates were also seen. Not known: any account result with interest, with 2x funds, with the wide list, or with a core holding.

## Equal terms (all versions)

- US dollars, 2002-01-02 to 2026-12-23, daily closes. The rule is unchanged (freeze 6 and 7, wait after a sale as in note 8); signals always come from the plain index or sector fund.
- Fee per order: US$2.2 on an account of US$3,000, so 0.0733% of the account per order whatever the position size. The account is treated as staying at the owner's size, so the fee does not shrink as the back-test account grows. Fractions of shares are allowed (SPYM and QQQM make that nearly true).
- Slippage per side: 2 bp for SPY, QQQ, IWM; 5 bp for all other funds, 2x funds included.
- Dividends are added on the ex-date, after 30% US withholding tax. None for 2x funds.
- Idle cash earns the official 4-week Treasury bill rate (coupon equivalent, US Treasury) minus 0.10 points. Sensitivity: only the part of the account that is never used earns it ("half"), or nothing does ("none", as published so far).
- Benchmark "bills": the whole account earns the 4-week bill rate minus 0.10 points. "Extra" is the yearly growth minus that of the benchmark.
- 2x funds (SSO, QLD, UWM) are built from the bars of SPY, QQQ, IWM: twice the day's total return, minus financing of the borrowed part at the bill rate + 1.0 point, minus a 1.0% yearly fee, compounded daily; the opening price uses twice the overnight move. Check done before writing this: the same method for 3x funds with a cheaper setting was 0.2 to 0.8 points a year above the real UPRO, TQQQ and TNA, and for 2x funds 0.6 to 1.2 points above the real closing prices of SSO, QLD and UWM since 2022 (distributions not counted). The setting above is therefore the more expensive one.

## Versions

| | What |
|---|---|
| P1 | Live version: index trio, one position, 50% |
| P2 | Index trio, one position, 95% |
| P3 | As P1, but the money buys the 2x fund of the index that gives the signal, 50% |
| P4 | As P3, 95% |
| P5 | The 52 funds of freeze 6, one position, 95%, lowest RSI(2) first |
| P6 | The 52 funds, up to two positions, 47.5% each |
| P7 | 50% in SPY all the time (reset to 50% each January), the dips of P1 with the other 50% |
| P8 | SPY while its close is above the 200-day average, 95%, otherwise cash (next open) |
| P9 | The same with QQQ |
| P10 | SPY held, 100% |
| P11 | QQQ held, 100% |

## Marks for "clearly better than a deposit"

1. Extra of at least 3 points a year over the whole period.
2. Extra above 0 in at least four of the five periods (2002-08, 2009-14, 2015-19, 2020-22, 2023-26).
3. Deepest fall of the account at most 35%.
4. At least 60% winning trades (the owner's own condition; does not apply to P10 and P11).
5. The 95% interval of the yearly extra is above 0 (10,000 redraws of whole calendar quarters).

*Passed* = all five. *More return for more risk, not proven* = marks 1 to 3, but not 5. *Not worth it* = anything else.

Also reported, whatever they show: share of calendar years that end below the bills, worst calendar year, worst trade as a share of the account, share of days with money at work, results in Taiwan dollars (Federal Reserve H.10 rates), and what each version would mean today for NT$100,000 with the extra as measured and with half of it. Half is the cautious guess: 400 random lists of three funds had a middle value of about half the index trio (note 8).

A version that passes does not go live by itself. The owner decides, and a new version gets its own practice phase.

## Prediction

P1 +1 to +2 points over bills, so it fails mark 1. P2 about +4 with a fall of 17%. P3 about +3, P4 about +7 with a fall above 30%. P5 the highest return of the unleveraged dip versions and a fall of 35% or more. P7 +4 to +5 with a fall around 30%. P8 and P9 +4 and +8, failing mark 4. P10 and P11 the most money and falls above 50%. Mark 5 holds for P2 at best narrowly.

## Addendum (written 2026-12-29 06:59 UTC, after P1 to P11 were seen, before the lines below were run)

Seen so far: P2, P3, P4 and P7 pass all five marks, P5 and P6 fail badly (falls of 57% to 62%). A longer check that was not planned above, the dip rule on the S&P 500 index alone since 1951 (filled at the next close, no dividends), is much weaker: it lost to bills by about 3 points a year from 1951 to 1969 and gained only 1.3 points over the whole period, while the index itself gained 4.0 before dividends. So a larger position in the dip rule alone is not a safe answer.

Idea that came from these results, and therefore not a clean prediction: keep a core invested as long as the main trend is up, and use the dip rule only for the second half of the money.

| | What |
|---|---|
| P12 | Core: 50% of the account in SPY while its close is above the 200-day average (next open, buy and sell). Dips: the live rule with the other 50% |
| P13 | The same with QQQ as the core |

Same terms and marks as above; the core is set back to 50% only when it is bought. Win rate: dip trades and core trades are shown separately, mark 4 is judged on all trades together. P12 is also run on the S&P 500 index since 1951, next to P2, P7, P8 and the index held, with the same marks by era (1951-69, 1970-89, 1990-2001, 2002-26).

Prediction: P12 +4.5 to +5 points over bills with a fall of about 15% to 18%; P13 +6 with about the same fall. Mark 4 will be close, about 60% to 65% of all trades. On the long history P12 beats bills in three of four eras.

## Result (added after the run)

US dollars, 2002-01-02 to 2026-12-23, idle cash earns bills (1.65% a year over the period), fees of a US$3,000 account, dividends after 30% tax.

| | Version | Total a year | Extra over bills (95% interval) | Deepest fall | Trades, wins | Worst trade / account | Extra by period | Years below bills | Worst year | Marks 1-5 |
|---|---|---|---|---|---|---|---|---|---|---|
| P1 | Live: trio, 50% | +3.76% | +2.11 (+0.1 to +4.2) | 9.0% | 228, 75% | -6.2% | +2.0 +2.4 +1.8 +1.5 +2.8 | 9 of 25 | -6% (2010) | NO yes yes yes yes |
| P2 | Trio, 95% | +6.75% | +5.11 (+1.1 to +9.2) | 16.0% | 228, 76% | -11.7% | +4.8 +5.7 +4.8 +3.4 +6.6 | 7 of 25 | -10% (2010) | yes yes yes yes yes |
| P3 | 2x funds, 50% | +6.51% | +4.86 (+0.7 to +9.2) | 17.0% | 228, 75% | -12.3% | +4.8 +5.3 +4.6 +3.1 +6.1 | 8 of 25 | -11% (2010) | yes yes yes yes yes |
| P4 | 2x funds, 95% | +11.44% | +9.79 (+1.5 to +18.7) | 33.0% | 228, 75% | -23.2% | +9.5 +11.0 +9.6 +5.4 +12.2 | 8 of 25 | -21% (2010) | yes yes yes yes yes |
| P5 | 52 funds, one at 95% | +2.03% | +0.38 (-7.6 to +8.9) | 61.9% | 430, 65% | -18.3% | -2.5 +11.6 +1.1 +0.0 -11.1 | 11 of 25 | -43% (2022) | NO NO NO yes NO |
| P6 | 52 funds, two at 47.5% | -0.19% | -1.83 (-8.0 to +4.5) | 57.0% | 816, 63% | -9.7% | -4.3 +8.8 -3.3 -7.6 -6.7 | 12 of 25 | -40% (2022) | NO NO NO yes NO |
| P7 | Half SPY held, half dips | +7.51% | +5.87 (+0.9 to +10.8) | 33.9% | 228, 75% | -6.2% | -0.2 +10.5 +6.9 +4.6 +9.8 | 5 of 25 | -24% (2008) | yes yes yes yes yes |
| P8 | SPY above 200-day average, 95% | +6.80% | +5.16 (+0.6 to +9.7) | 21.0% | 83, 34% | -5.1% | +1.9 +9.2 +4.0 +4.1 +7.2 | 9 of 25 | -16% (2022) | yes yes yes NO yes |
| P9 | QQQ above 200-day average, 95% | +9.79% | +8.15 (+2.0 to +14.5) | 23.6% | 79, 28% | -8.4% | +1.5 +10.9 +7.1 +12.5 +14.3 | 9 of 25 | -13% (2022) | yes yes yes NO yes |
| – | Yardstick: 50% SPY (reset each January), rest in bills | +5.66% | +4.01 (+0.7 to +7.3) | 30.1% | – | – | -1.7 +8.1 +5.1 +3.7 +7.1 | 4 of 25 | -18% (2008) | not in the plan |
| – | Yardstick: 57% SPY, rest in bills | +6.17% | +4.52 (+0.7 to +8.3) | 34.0% | – | – | -2.0 +9.3 +5.8 +4.1 +8.1 | 4 of 25 | -21% (2008) | not in the plan |
| P10 | SPY held | +9.07% | +7.42 (+0.4 to +14.5) | 55.6% | – | – | -4.6 +16.4 +10.0 +6.5 +14.3 | 4 of 25 | -37% (2008) | yes yes NO – yes |
| P11 | QQQ held | +12.59% | +10.94 (+2.0 to +20.4) | 53.4% | – | – | -6.2 +24.0 +15.4 +7.6 +22.4 | 5 of 25 | -42% (2008) | yes yes NO – yes |
| P12 | SPY core while the trend is up, half dips | +6.20% | +4.55 (+0.4 to +8.7) | 17.8% | 311, 63% | -6.0% | +2.6 +7.0 +3.7 +3.1 +6.4 | 9 of 25 | -13% (2022) | yes yes yes yes yes |
| P13 | QQQ core while the trend is up, half dips | +7.86% | +6.21 (+1.2 to +11.2) | 20.8% | 307, 62% | -5.8% | +2.4 +7.8 +5.4 +8.1 +10.3 | 9 of 25 | -11% (2022) | yes yes yes yes yes |
| P12b | As P12, core sold 3% below the average | +6.31% | +4.67 (+0.4 to +9.0) | 18.2% | 258, 70% | -5.9% | +2.9 +7.6 +3.3 +3.4 +6.2 | 9 of 25 | -13% (2022) | yes yes yes yes yes |
| P8b | As P8, sold 3% below the average | +6.75% | +5.11 (+0.2 to +9.9) | 20.5% | 30, 37% | -5.7% | +2.0 +10.0 +3.1 +4.2 +6.7 | 9 of 25 | -17% (2022) | yes yes yes NO yes |

P12b and P8b were added after P12 and P8 had been seen; they use the exit line that the dip rule already has. They are not separate evidence. By the letter of the marks above P8, P9 and P8b are "not worth it", but only because of the owner's 60% win rate; P10 and P11 only because of the fall.

**What the owner said is right.** At today's rates the live version makes about NT$1,800 to 2,800 a year on NT$100,000 when idle cash earns nothing; Bank of Taiwan pays 1.85% on a one-year savings deposit and the 12-month promotions found on 2026-12-29 pay up to 2.55%. The version has a position on 35% of the days and uses half of the account, so on average 17% of the money is in the market. The answer depends on the interest: with 3.68% on all idle cash (a US-dollar money fund at moomoo Singapore; not known whether a resident of Taiwan can use it) the live version would make about NT$4,800 to 5,900, more than the Taiwan-dollar deposit.

Without any interest on idle cash the extra over bills shrinks to +0.75 for P1 (-1.3 to +2.8) and to +5.32 for P7 (+0.4 to +10.3).

### In Taiwan dollars, with the interest a small account can count on

Money that waits for a dip earns nothing here (whether this account gets interest on idle cash is not confirmed). Compared with a one-year savings deposit at Bank of Taiwan, renewed every January at the fixed rate of the preceding December (central bank file):

| 2002-01-02 to 2026-12-23 | A year | NT$100,000 became | Deepest fall | From the old high back to it | Years below the deposit | Worst year |
|---|---|---|---|---|---|---|
| Savings deposit | +1.48% | 144,000 | 0 | – | – | – |
| Live version (P1) | +2.17% | 171,000 | 16% | 5.0 years (2009-12 to 2014-12) | 11 of 25 | -14% (2010) |
| Half SPY held, half deposit | +5.41% | 373,000 | 28% | 4.5 years (2007-10 to 2012-03) | 4 of 25 | -17% (2008) |
| Half SPY held, half dips (P7) | +6.73% | 509,000 | 30% | 5.7 years (2007-07 to 2013-03) | 7 or 8 of 25 (2020 is a tie) | -23% (2008) |
| 30% SPY held, 70% deposit | +3.89% | 259,000 | 16% | 3.4 years (2007-10 to 2011-02) | 4 of 25 | -9% (2008) |
| SPY held (P10) | +8.82% | 826,000 | 53% | 5.5 years (2007-10 to 2013-04) | 4 of 25 | -37% (2008) |
| Half SPY while the trend is up (P12b), half dips; bill fund when out | +5.35% | 367,000 | 21% | 2.5 years | 10 of 25 | -15% (2010) |

One year on NT$100,000 at today's rates, exchange rate unchanged: 4-week bill 4.23% minus 0.10 = 4.13%, plus half of the measured extra (low) or all of it (high), minus the interest that idle money does not earn. Live version 1,800 to 2,800; half SPY and half deposit (1.85% to 2.55%) 5,000 to 7,300; 30% SPY and 70% deposit 3,800 to 5,500; half SPY and half dips 5,700 to 8,700; SPY held 7,800 to 11,500.

Small-account check: 25 separate years, each started with US$3,000, whole shares only (SPYM-sized shares for the held half), prices scaled to today's level and moomoo's fee per order. Half SPY and half dips grew by 6.7% a year when the years are chained (7.0% with fractions of shares and a fee in percent), the live version by 2.3% (2.4%). US dollars, idle cash earns nothing.

### What each half adds

- The half that is simply held: half SPY and half deposit made 3.9 points a year more than the deposit alone (95% interval +0.9 to +6.9). Held for five full years it still ended below the deposit in 5 of 21 cases, held for ten years in 1 of 16.
- The dip half, in Taiwan dollars, against the other half in a deposit: +1.3 points a year (-0.9 to +3.7), ahead in 15 of 25 years, worst year -10 points (2010), longest stretch behind 7.1 years (2007-12 to 2015-02). In US dollars with interest everywhere: +1.9 (-0.2 to +4.0). It cannot be told apart from luck. At today's rates it is worth about NT$400 to 1,700 a year on NT$100,000.
- To grow as fast with a deposit instead of the dips, 68% of the money would have to be in SPY; that choice also made +6.7% a year with one order a year, but with a fall of 37% instead of 30%. So the dip half bought a smaller fall, not more growth.
- S&P 500 index alone since 1951 (next-close fills, no dividends), dips added to a half that is held: -2.2 points a year in 1951-69, +0.2 in 1970-89, +2.9 in 1990-2001, +0.6 in 2002-26, +0.1 over the whole period.

### How often the split has to be put back

Moving money between a bank in Taiwan and a broker abroad costs a transfer fee every time, so the yearly reset was also tried with a tolerance (half SPY, half deposit, Taiwan dollars, run with the fourth program below, hence +5.44% and not +5.41%; added after the results above):

| Put back to 50% each January | A year | Deepest fall | Years below the deposit | Resets in 25 years |
|---|---|---|---|---|
| always | +5.44% | 28% | 4 | 24 |
| only when SPY is below 40% or above 60% | +5.51% | 27% | 4 | 3 (2015, 2021, 2025) |
| never | +6.53% | 27% | 4 | 0, but SPY is 85% of the money at the end |

If every reset cost 1% of the account (an assumption, not a quote), the first line would fall to +4.5% and the second to +5.3%. The second one is offered. Its old high came back after 5.3 years instead of 4.5.

### Longer history (S&P 500 index, no dividends, orders filled at the next close, 3-month bill rate)

Extra over bills in points a year, deepest fall in brackets; every era is counted from the last close before it starts:

| | 1951-69 | 1970-89 | 1990-2001 | 2002-26 | 1951-2026 |
|---|---|---|---|---|---|
| Dips 95% (P2) | -3.1 (28%) | +1.4 (30%) | +7.0 (10%) | +2.1 (14%) | +1.3 (30%) |
| Trend 95% (P8) | +5.9 (15%) | +1.8 (17%) | +3.0 (22%) | +4.1 (22%) | +3.8 (22%) |
| Core plus dips (P12) | +1.0 (18%) | +1.1 (23%) | +4.4 (13%) | +2.6 (16%) | +2.1 (23%) |
| Core plus dips, core sold 3% below (P12b) | +0.6 (20%) | +1.0 (33%) | +5.2 (15%) | +3.3 (15%) | +2.3 (33%) |
| Half held, rest in bills | +2.9 (14%) | -0.1 (20%) | +3.0 (17%) | +3.3 (31%) | +2.3 (31%) |
| Half held plus dips (P7) | +0.6 (19%) | +0.1 (32%) | +5.8 (20%) | +3.9 (32%) | +2.4 (32%) |
| Index held | +5.2 (28%) | -0.8 (48%) | +5.5 (37%) | +6.1 (57%) | +4.0 (57%) |

- The dip rule alone lost to bills for the first nineteen years, whatever the position size. With a 2x fund and 95% it lost 5.5 points a year from 1951 to 1969 with a fall of 65%, and 51% of the account in one trade in October 1987. So a bigger position or a 2x fund (P2 to P4) is not offered, although these versions pass the five marks for 2002-2026.
- The core works with other lengths too: averages of 100, 150, 200 and 250 days, sold at the average or 3% below, gave +3.6 to +5.1 points with the dips (2002-2026), and +0.7 to +2.5 since 1951.

### What the gain is made of

Having money in the market. A fixed 57% in SPY gave about the same yearly extra as P12b (+4.5 against +4.7) with one order a year instead of about 21, only with a fall of 34% instead of 18%. A published test also finds that the performance of market timing is "highly overstated" ([Zakamulin 2014, abstract only](https://ideas.repec.org/a/pal/assmgt/v15y2014i4d10.1057_jam.2014.25.html)).

### What is offered to the owner

First: buy an S&P 500 fund with half of the money and leave it, keep the other half in a Taiwan-dollar deposit, and keep the dip rule on paper. This mix was not one of the planned versions; it is the yardstick for P7. It is preferred because its gain over the deposit is clear of zero in 2002-2026, while the gain of the dip half on top of it is not, and because it needs one look a year.

Second: P7, once the practice phase is over and the owner still finds the daily check worth the time. It was in the plan before the results, passes all five marks, and needs no new trading rule or script. The stop lights then look at the dip trades only: with the held half included, the whole account was more than 11% below its high eight times in 2002-2026.

For someone who cannot accept a fall of 30%, holding less SPY is simpler than a new timing rule: 30% SPY and 70% deposit fell 16%.

Two earlier drafts were dropped after sceptical reviews. P12b was designed after the results had been seen, earned no more than a fixed share in SPY after fees, and needs new rules. P7 as the first choice went further than the evidence for its dip half.

Before anything is bought, the broker has to confirm two things: that a resident of Taiwan can keep the account for years (Taiwan is not on its country list of July 2026), and whether idle cash earns interest.

### Checks

- A second program, written from the rule text only, gave the same US-dollar results for P1, P2, P4, P7, P8, P10, P12 and P12b (differences of at most 0.02 points a year) and found no use of future prices.
- A third one did the same for the index since 1951 (differences of at most 0.15 points in any era).
- A fourth one, from the rule text and the raw files only, did the same for the Taiwan-dollar table, the one-year amounts and the effect of the dip half (differences of at most 0.03 points a year). Its program was also used for the figures added later: 30% SPY with a deposit, five- and ten-year holds, and the tolerance for the yearly reset.

### Predictions

- Right: P1 (slightly better), P9, P11, P12 (on the long history it beat bills in all four eras, not three) and P13 (fall a little deeper, 21%).
- Better than predicted: P2, P3, P4, P8 (+5.2 against +4) and P7 (+5.9 against +4 to +5, but with a fall of 34% against about 30%).
- Partly right: P10 fell more than 50% as expected, but P4 and P9 made more money.
- Wrong: P5, the wide list, was expected to be the best unleveraged dip version and made almost nothing over bills (+0.4) with a fall of 62%. Mark 5 was expected for P2 at best; it holds for every version except P5 and P6.
