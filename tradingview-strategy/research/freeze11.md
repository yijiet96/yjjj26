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
