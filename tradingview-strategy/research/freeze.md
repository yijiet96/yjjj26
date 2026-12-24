# Freeze note (written BEFORE opening any hold-out data)
Crypto hold-out 2024-01-01..2026-11-30, NQ hold-out 2020-01-01..2025-07-25, TX hold-out 2013-01-01..2026-12-23.
Primary: 12 coins, 2h bars, swing length 5/5, breakout by close of last confirmed swing, RVOL(time-of-day,20d)>=2, daily EMA20 side, stop 2 ATR, trail 3 ATR. Success = net R per trade > 0 and better than the no-volume version.
Secondary (same rule): 1h and 4h; trail 6 ATR; no volume filter; low-volume breakouts; 15m as a cost illustration.
Event studies: crypto 1h/2h/4h high-minus-low RVOL breakouts (expect > 0); NQ 60m/240m high-minus-low RVOL breakouts (expect < 0); NQ noise-area momentum (expect > 0); TX daily high-minus-low RVOL (no expectation, small sample).
Variants tried on the design period before this freeze: run1 12 cfg x 4 TF, run2 44 cfg x 3 TF, run3 14 cfg x 3 TF, run4 14 cfg x 3 TF x 4 swing lengths, NQ 42 rows, TX 2 swing lengths.
Second reserve, not opened now: coins ranked 13-24 by December-2020 volume.
Wed Dec 23 18:19:33 UTC 2026

## Second freeze (after the time hold-out was opened, before the reserve coins are opened)
Observed: the wide trail (6 ATR) held up better than the 3 ATR trail in both periods. That choice is now contaminated by the hold-out, so it is tested on coins never used before:
ranks 13-24 by December-2020 volume: DOT UNI ZIL AAVE EGLD THETA TRX ETC COMP WAVES FIL CRV, 2021-01..2026-11.
Prediction: 2h and 4h, RVOL>=2 + EMA side + 2 ATR stop + 6 ATR trail has net R > 0 in both sub-periods; high-volume beats low-volume.
Wed Dec 23 18:21:03 UTC 2026

## Third freeze (after looking at everything above; before opening the third coin set)
Exploratory finding: on 2h and 4h, adding "breakout bar closes in the top/bottom 25% of its range" to RVOL>=2 improved the 6-ATR-trail version in 8 of 8 slices. Found after the fact, so it needs clean data.
Third set: top 12 USDT-M perpetuals by December-2023 quote volume that are NOT among the 24 coins used so far; trades 2024-01-01..2026-11-30 only.
Predictions: (1) RVOL>=2 + candle, 2 ATR stop, 6 ATR trail: net R > 0 on 2h and on 4h; (2) better than breakout-only and than RVOL>=2 alone; (3) high-volume breakouts beat low-volume breakouts.
Wed Dec 23 18:27:20 UTC 2026

## Fourth freeze (noise-area rule on other markets; written before any of these files is analysed)
Rule, unchanged from the NQ test: 14-session mean |close/open-1| at the same minute as the noise band, upper = max(open, prev close)*(1+sigma), lower = min(open, prev close)*(1-sigma), decision every 30 minutes on the close, enter next minute open, exit when price is back inside max(upper, session VWAP) / min(lower, VWAP), flat at the close, no new entry in the last 30 minutes.
Markets: (a) Japan 225 cash hours 09:00-15:00 JST, (b) Hong Kong 33 09:30-12:00 + 13:00-16:00 HKT, (c) Germany 30 09:00-17:30 CET, (d) six China index ETFs 09:30-11:30 + 13:00-15:00, (e) TAIEX cash index 09:00-13:30 if official 5-second history is reachable.
Periods: 2015-2019 and 2020-2026 reported separately. Cost: 2 bp round trip assumed for every market (index-futures-like); gross always reported too.
Prediction: gross > 0 in both periods and net > 0 in 2020+ for the pooled non-US markets; for Taiwan alone net > 0 in 2020+.
If this fails, the noise-area rule is a US-index effect and must not be sold to the user as ready for Taiwan futures.
Wed Dec 23 18:31:18 UTC 2026

## Fifth freeze (do the user's three beliefs add anything to the noise-area rule? written before running)
Same trades as the fourth freeze and the NQ test, split once each, no tuning:
(1) Volume: first-30-minute volume / its own previous-14-session mean >= 1 versus < 1 (definition taken from the intraday-momentum literature). Also cumulative volume at the entry minute / previous-14-session mean at the same minute.
(2) Dow direction: trade in the direction of yesterday's close versus the 20-day EMA of daily closes, versus against it.
(3) Candle: the 30-minute decision bar closes in the extreme 25% of its own range in the trade direction, versus not.
Expectation: (1) high > low; (2) and (3) no firm expectation. A belief "survives" only if the difference has the same sign in both periods on NQ and in most other markets.
Wed Dec 23 18:36:16 UTC 2026

## Sixth freeze (28 years of official TX day-session OHLC; written before running)
Question: once the day session has moved outside its normal range, does it continue into the close? For a price with no memory the average is exactly zero.
Rule: sigma = mean of |close/open-1| over the previous 14 day sessions. Upper level = max(open, previous close of the same contract)*(1+k*sigma); lower level mirrored with min(). Buy at the upper level if the day's high reaches it, sell at the lower level if the low reaches it, always exit at the day close. No stop, so the order of high and low does not matter; if both levels are hit both trades count (a locked loss).
Primary k = 1.0, secondary k = 0.5. Contract: most traded monthly TX contract of that day session.
Positive control: the same daily rule on Nasdaq futures must show the pattern already known there (weak 2015-19, positive 2020-25). Also run on the other markets.
Prediction: gross > 0 in 1998-2012 (published papers say so) and gross > 2 bp in 2013-2026. If 2013-2026 is not above cost, Taiwan futures cannot be called supported.
Wed Dec 23 23:40:35 UTC 2026

## Seventh freeze (fixed-level version versus 30-minute-check version on minute data; written before running)
Fixed-level rule: levels known at the open: max(open, prev close)*(1+k*sigma14_full_day) and the mirror. First touch in either direction enters at the level or the minute open if it gaps, one entry per direction per day, exit at the close. k = 1.0 as in the TX test. Variants: stop at 0.5 x 14-day average range (the disaster stop already used), stop at the opposite level, no entry in the last 60 minutes.
Compared with the 30-minute version on NQ, JP225, HK33, DE30 and TAIEX 2026, same cost of 2 bp round trip. The version with the better net result in most market-periods and fewer trades becomes the default.
Wed Dec 23 23:41:43 UTC 2026

### Result of the seventh freeze
Net per trade, fixed level + 0.5 ADR stop versus 30-minute checks + 0.5 ADR stop: better in 7 of 9 market-periods (NQ x2, HK33 x2, DE30 x2, TAIEX), worse in JP225 x2; fewer trades everywhere. By yearly return it is better in only 4 of 9. By the written rule (net per trade, fewer trades) the fixed-level version becomes the default. The differences are inside the noise.

## Eighth freeze (the user's beliefs on 28 years of TX day sessions, and order delay; written before running)
A. Base = sixth-freeze rule, k = 1. For each condition known before the open, compare average gross per trade with and without it, in 1998-2006, 2007-2012, 2013-2019, 2020-2026:
 1 Dow direction: yesterday's close on the trade's side of its 20-day EMA (roll-adjusted closes).
 2 Dow structure: last two confirmed 5/5 swing highs and lows both rising (long) or both falling (short).
 3 Volume: yesterday's total TX volume above its previous 20-day average.
 4 Naked K: yesterday closed in the extreme 25% of its range on the trade's side.
 5 Narrow day: yesterday's range the smallest of 7 days.
 6 High volatility: sigma14 above its own previous 250-day median (principled cost filter: same cost, bigger move).
 Predictions: 1 small plus; 2, 3, 4, 5 about zero; 6 clearly plus in bp. A condition is switched on by default only if the difference is positive in all four periods AND its 2013-2026 interval excludes zero.
B. Minute data (NQ, JP225, HK33, DE30, TAIEX): the level orders go live 1, 5, 15, 30 minutes after the open (market order if price is already beyond), flat at the close or 5 minutes earlier. If 30 minutes costs less than 1 bp per trade on average, one 30-minute chart is enough; otherwise recommend a 5-minute chart.
Wed Dec 23 23:44:36 UTC 2026

### Result of the eighth freeze
A. No condition passes (needs a positive difference in all four periods and a 2013-2026 interval above zero). Differences 1998-2006 / 2007-2012 / 2013-2019 / 2020-2026, bp: Dow direction +3.5 / -21.4* / -5.2 / +10.0*; Dow structure -14.3* / -11.9 / -4.0 / +5.9; yesterday's volume +6.4 / -4.9 / +2.2 / +8.8 (2013-2026 +5.4 [-0.5,+11.4], the closest); strong close -19.0* / -9.5 / -3.5 / +0.5; narrow day +1.8 / -1.9 / +0.1 / -6.2; high volatility +8.9 / -7.9 / +0.6 / +3.4. All switches stay off by default.
B. Orders that go live 30 minutes after the open are not worse than orders live at the open (0.5 ADR stop, mean change over nine market-periods about +0.3 bp). One 30-minute chart is enough.

## Ninth freeze (written 2026-12-24 before any US data after July 2025 was looked at)
Reason: the NQ minute file ends 2025-07-25. Which market to recommend depends on whether the effect is still alive in the 17 months since then.
Test A (daily bars): QQQ regular-session daily open/high/low/close. Rule = fixed level, k=1, 14-day mean |close/open-1|, previous close, no stop, both directions, exit at the close (same `rule()` as the TX 28-year test). 2015-01..2025-07 is only a calibration check against the NQ daily result (+2.3bp / +8.9bp gross); the fresh window is 2025-08-01..2026-12-23.
Test B (minute bars, only if a source allows it): QQQ 1-minute bars, the script's automatic US mode (30-minute checks, k=1, stop .5 of the 14-day average range) and the fixed-level mode (stop .5), fresh window only, net of 2bp.
Prediction: gross mean positive in both tests, but the 95% interval includes 0, because about 190-290 trades with a spread of 80-100bp give a standard error of 5-7bp.
Decision rule: net mean <= 0 -> tell the user the last 17 months did not pay and do not rank NQ above TX on evidence. Net mean > 0 -> "consistent with before", not proof. No parameter is changed in either case.

### Result of the ninth freeze
Test A: QQQ daily bars. Calibration agrees with the NQ minute file (open-to-close return correlation .997). Gross per trade 2015-2019 +1.7bp [-2.7,+6.4], 2020-2025.07 +7.3bp [+1.7,+13.1], fresh window 2025-08-01..2026-12-23: 192 trades, +13.8bp [+3.3,+25.1], +11.8bp after 2bp, +8.2bp gross without the best three trades. Better than predicted (the interval was expected to include 0). By the decision rule this is "consistent with before". Test B could not be run: no free source with US minute bars for this window.

## Exploratory (not a freeze: these NQ minutes were already used): can the Nasdaq trade be closed in the Taiwan morning?
Same fixed-level rule (orders live 30 minutes after the open, stop .5 ADR) but the exit is 16:00, 16:54 or 19:00 New York time instead of the close. Expectation: about the same average, a bit more noise.

### Test C (added to the ninth freeze before looking): the rule with its disaster stop on hourly bars
QQQ 60-minute regular-session bars, 2025-08-01..2026-12-23 (minute bars are not available for free). Levels from the daily bars as in test A; first touch enters; stop 0.5 x 14-day average range; exit at the close. When entry and stop fall inside the same hour the order is unknown, so both a pessimistic and an optimistic count are reported. A second line lets the orders go live only after the first hour bar.
Prediction: still positive, a little lower than without the stop.

### Result of test C
Second source (Yahoo) agrees with the first on all 351 common days (largest difference 0.07bp). Hourly bars, stop .5 ADR: +10.5bp gross [+0.7,+21.0] when the unknown order inside the entry hour is taken as favourable, -23.0bp when it is taken as unfavourable. Calibration on the NQ minute file (where the truth is known: +4.68 / +6.94bp) shows the favourable count is off by only +0.3 / +0.7bp while the unfavourable one is off by -21 / -32bp (it counts lows that happened before the entry). So the best estimate for the fresh window with the stop is about +10bp gross, about +8bp after 2bp.

### Choices made after seeing results (declared so they can be discounted)
1. The script's default is now the fixed-level version for every market, exactly what the seventh freeze's written rule said. An earlier draft used 30-minute checks for US markets; that was a choice made after seeing results and was dropped.
2. US holidays and half days are skipped, and on the third Wednesday Taiwan futures are closed before 13:30. Both are calendar facts, added after the script and the minute engine disagreed on those days.
3. Ranking Nasdaq above Taiwan futures follows the ninth freeze's decision rule plus the stricter Taiwan cost count in `results/tx_roll.txt`.
Wed Dec 23 2026 / Thu Dec 24 2026 UTC

## Independent rebuild and stress test (2026-12-24, after all results above)
A second program written from scratch reproduced the Nasdaq, QQQ and Taiwan numbers above, and a scramble test found no look-ahead (300 of 300 entries unchanged after every later bar was randomised). It also weakened the conclusion in four ways; the first two were re-checked with `code/fresh_quarters.py`:
1. The newest-data result is concentrated. With the disaster stop, 13.3 of the 16.2 percentage points earned since August 2025 came in October-December 2026; without that quarter the mean is +1.8bp [-7.2,+11.5] after 2bp. Without the stop it is +6.3bp [-3.4,+16.1]. The 17 months just before (2024-03..2025-07) lost 1.3bp per trade.
2. 80% of the 2015-2025/7 net profit came from 2018 and 2022. Without those two years the mean is +0.9bp [-2.4,+4.2]. The rule harvests a few volatile stretches and is roughly flat otherwise.
3. Over the same years (2015-2026) and at the same 2bp cost, Nasdaq beats Taiwan futures by only about 1 to 2bp per trade and the difference is not significant (chance of no real difference about 23-31%). Nasdaq is preferred for its lower cost share, not because it is proven better.
4. The lower end of the 2020-2025/7 interval sits at about zero (between -0.3 and +0.2 depending on the resampling), so "above zero" should not be stressed. Filling every entry at the worst price of its minute would cut the 2020-2025/7 mean to +0.9bp.
