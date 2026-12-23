# CFDBIG3 (23 Dec 2026): third round of "more profit"

Question: what else raises $/yr by a lot, without repeating anything in CANDIDATES? Three levers not tested before.
Written before any run. Same data, engine, costs and 200 resampled histories as CFDBIG2 unless stated (2016-23 chooses, 2024-26 confirms).

## Part 1 FUTLOCK: close futures trades early at the account level (Z and W entries, stops and targets unchanged)
Futures evaluations have a best-day rule (Lucid 40%, Topstep 55%, Elevate X 40%), so a very big winner delays the pass. Overlay, known before each trade:
- challenge: close the trade when the day's net profit reaches **E** (none, 900, 1,000, 1,200, 1,500, 2,000 USD);
- challenge: also close when balance + open profit reaches the target and the best-day rule is then met ("pass lock", on whenever E is set; with E none, tested on its own);
- funded: close when the day's net profit reaches **F** (none, 750, 1,000, 1,500, 2,000 USD).
A level counts as hit only if the best open profit BEFORE the first bar that touches the stop (or Lucid's $1,200 daily loss) covers it plus commission plus one tick each way. The trade keeps its full worst dip.
Firms: Lucid, Topstep, Elevate X, TTP Prime, DayTraders; one account; W and Z at $1,300.
Rule: best cell per firm and strategy by the 2016-23 mean over 40 histories; confirm on 120 new histories, both pools. ADOPT if mean >= 1.15x the same strategy without the overlay on BOTH pools, neighbours (one step in E and in F) all above the no-overlay mean on 2024-26, and cash not more than 1.1x. Decision times: E and F fixed; balance and best day known from the day before.

## Part 2 GROW: official growth at FTMO Swing and BrightFunded Bright
a) risk per phase: challenge 0.5/0.75/1/1.25/1.5%, funded 0.5/0.75/1/1.25% (FTMO at most 1%). Choose on 2016-23 at +1 pt. ADOPT if >= 1.10x the current setting on both pools at +1, losing <= 10%, cash <= 1.25x.
b) scaling plans from the firms' own pages. FTMO: every 4 months, if the last 4 months' net profit >= 10% of the starting size, >= 2 rewards, balance >= 0: size +25% of the original, split 90% after the first. BrightFunded: same with +30%, profit in >= 2 of the months, 100% split from the third. A lost account starts again at the original size.
   Reported as an addition, counted only from 2-year histories; ADOPT (request it every time) if > 0, since it costs nothing.
Simulator: the separate simple one of Addendum C, extended; it must first reproduce the known figures.

## Part 3 GOLD2: a second, unrelated trade a day on the same CFD account (stage 1, kill only)
Opening drive as on US100 (direction of the first 5/10/15 minutes, stop = 1/8 or 1/4 of the 20-day median day range, target 4 or 8 stops, flat 5 or 6.5 hours later) on gold (PAXG token bars as a stand-in, 2020-09..2026-10), BTC and ETH,
starting 03:00, 08:20, 08:30, 09:30, 10:00 New York, 20:00. Costs per round trip: gold 0.03%, BTC/ETH 0.08%. Choose per market on 2020-09..2023; KILL if the chosen cell is < 0.10 R in either period or its correlation of wins with US100 is > 0.5. A survivor needs real gold prices before it counts.

## Addendum A (before pricing): one never-seen CFD firm with the winning shape
My Flash Funding 2-Step 100K: 6% + 6%, 4% daily, 8% static, 14-day payouts, 80%, $463.90 list ($347.90 on discount); third-party figures. Priced at 4x/8x/20x sizing, 1% risk, same bar as CFDBIG2 Addendum C. If it passes, its rules, Malaysia access and payout record are read before it counts.

## Results (23 Dec)
- **Part 1 FUTLOCK:** Topstep, DayTraders: the best choice is no early close. Elevate X and TTP Prime with Z: closing the challenge day at $1,200 (= the 40% best-day limit) gives $4,017 -> $5,153 and $3,886 -> $4,947 (2024-26), but the neighbour $1,000 collapses ($49 / $1,834): fails the neighbour rule, NOT adopted. W at Elevate X clears the ratio only because it starts near zero ($363 -> $498): not used. Lucid: no early close is best for Z ($5,938, same as CFDBIG2, so the patched simulator reproduces it); W +0%.
- **Part 2a:** FTMO at 1%/1%: +8.5% on 2024-26, under the 10% bar: keep 0.75%. BrightFunded 1.5% challenge / 1.25% funded: +22% on both pools at +1 (main engine $20,495 -> $25,026 and $13,104 -> $16,002; cash $5,766 -> $6,296): ADOPTED.
- **Part 2b scaling plans:** FTMO +2-5%, BrightFunded under 1%: few accounts live long enough with >= 10% in 4 months. Ask for it when it is due; not counted in totals.
- 90% split add-on at BrightFunded: worth +$2.1-3.3K/yr at 10-30% extra fee; price not visible.
- **Part 3 GOLD2:** gold negative in every cell (best -0.084 R, then -0.187 R); BTC +0.098 -> -0.028; ETH +0.109 -> +0.042. KILL.
- **Addendum A:** My Flash Funding passes on numbers ($24.6K at 8x, +1 pt) but has been bought by SwayFunded: its programme no longer has readable terms, SwayFunded's losses trail by default and it pays in crypto only, reviews 1.8 to 4.2. OUT.
- Read only: OANDA Prop Trader closed March 2026 (moved to FTMO); PropLynq (8%+5%, 10% static, bots allowed, on your own broker's MT5) has 1-2 reviews: watch; Lux and Nordic Funder: 6% loss limits, bots or MT5 unclear: out; E8 Classic now has a 4% loss limit: out.
