# Freeze 3 - small-coin rules that go to validation

Written 2026-12-24 05:22 UTC (commit time) and committed before any coin data after 2023-12-31 was looked at. Follows the plan in freeze2.md (design 2020-2023, validation 2024-01..2025-06, final 2025-07..2026-11).

## What the design period showed (2020-06..2023-12, about 430 settings looked at, so these numbers are flattering)
| Idea | Result in design | Decision |
|---|---|---|
| Short any coin after a +20% day | wins 67-73% with a wide stop, but the mean is about zero: 2020-21 squeezes eat it | only when BTC is below its 200-day average |
| Buy any coin after a -10% day | mean positive, but not when BTC is below its 200-day average (2022: -1% to -2.6% per trade), and not on loud volume | only when BTC is above its 200-day average, quiet volume |
| RSI(2) pullback, daily bars | long 64% / +1.4% [-0.6,+3.6], short 66% but loses money | reported, not taken further |
| RSI(2) pullback, 4-hour bars | 62-67%, mean about the size of the costs | dropped |
| Trend line touched and held (buy at support, short at resistance) | worse than entering on a random day, in every version | dropped |
| Trend line broken | slightly better than a random day; only worth the costs in the direction of BTC's trend | taken further, because the owner uses trend lines |
| All rules with only 3-5 positions at once | mean per trade falls by more than half: the slots fill up on the first day of a crash, the best bounces come later | the limited-slot result is the one that counts |

## Rules (nothing may be changed after this commit)
Universe, costs, funding and fills as in freeze2.md. Signal at the daily close (00:00 UTC, 08:00 in Taipei), entry at the next open. BTC trend = BTC close against its 200-day simple average. If stop and target fall inside the same hour the stop counts; a stop exit pays 0.2% extra.
- **V1, long after a drop**: BTC above its average; the coin fell 10% or more that day; the day's dollar volume is below 2x its 30-day median. Target +10%, stop -15%, otherwise out after 72 hours.
- **V2, short after a jump**: BTC below its average; the coin rose 15% or more that day; it had not already risen 20% or more in the five days before. Target 10%, stop 15%, otherwise out after 72 hours.
- **V3, trend-line break in the direction of BTC's trend**: line through the last two confirmed swing highs (falling line, long side) or swing lows (rising line, short side), a swing being the extreme of 5 bars on each side, both swings within 90 days. First daily close through the line. Long only with BTC above, short only with BTC below its average. Target 1.0 ATR(14), stop 1.5 ATR(14), otherwise out after 120 hours.

## How they are judged
- Main result: at most 5 open positions per rule, the most traded coin first when there are more signals than slots. Also shown: every signal taken, and the average over random picks.
- To go on to the final period a rule needs, in validation: win rate at least 57% and a mean net result above 0. At most two rules go on; if all three qualify, the two with the higher mean.
- Verdict on validation and final together, with the pass marks of freeze2.md (win rate at least 60%, 95% interval above 0, costs at most one third of the gross result, better than a random day for the same coin and side).

## Prediction
Design with 5 slots: V1 62% / +0.9%, V2 62% / +0.4%, V3 long 60% / +0.9% and short 55% / +1.2% per trade, all but V3 long with intervals that include zero. I expect the win rates to hold within a few points and the means to shrink; at least one of the three should fail. A pass on all marks would be a surprise.
