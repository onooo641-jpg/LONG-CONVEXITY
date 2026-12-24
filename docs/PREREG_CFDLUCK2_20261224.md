# CFDLUCK2 (24 Dec 2026): verify the four "could still be luck" points

Jx asked to verify four statements from CFDLUCK. New code from scratch on raw 1-minute futures bars; it shares nothing with the audited engine. Diagnostic: no setting changes.

- **Bot rule rebuilt:** direction = 09:34 close minus 09:30 open; enter at the 09:35 open; stop 0.125 x median 09:30-15:55 range of the 20 previous days; target 8 x stop; flat at the 15:55 close; stop first when a bar touches both;
  a bar that opens beyond the stop fills at its open; no trade on days without a 15:55 bar; cost 0.0075% of price. Result ÷ stop distance.
- **1. Edge likely, not certain.** Average, t, and the share of 10,000 re-drawn histories (blocks of 4 weeks) with an average ≤ 0: 2016-23, 2024-26, and data not used for choosing the settings: NQ 2010-15, NQ 29 Oct - 1 Dec 2026, ES and YM 2010-15, RTY.
  (These sets were looked at two or three times before; NQ Nov 2026 was never used here.) US100 ticks 2024-26 from the audited list next to it. Trades needed for t = 2 at the measured average.
- **2. A few winners carry it.** Number of best trades to remove before the average reaches 0; same removal for a coin bot; and the fair version: 20 best and 20 worst removed. Share of months above 0.
- **3. 2026 is flat.** Trades and average per month; chance of a 2026 this weak or weaker if the true average is the 2016-25 average (10,000 draws from those trades); how often a run of that many trades was this weak before.
- **4. 2016-23 flatters.** Grid: entry 09:35 / 09:45 / 10:00, stop 0.05-0.15, target 4 / 6 / 8 / 10 x (60 settings, NQ). The chosen setting against the grid's average in 2016-23 and in 2024-26 (rank in both); walk-forward: each year uses the setting that was best in all years before it (from 2013), 2016-26.
- **Reading, fixed now:** each statement is "confirmed", "too harsh" or "too kind" by its numbers. 1: certain only if ≤ 1% of re-drawn 2024-26 histories are ≤ 0. 3: "nothing unusual" if the chance is above 10%. 4: the flattering is the chosen setting's drop from 2016-23 to 2024-26 beyond the grid's own change, and the walk-forward average.

## Addendum (24 Dec, after the first run, before pricing)
The chosen setting ranks 1st of 60 in 2024-26 and other markets show less than half the average. So the six accounts of CFDLUCK are also priced with **half the edge**: winners shrunk until the average trade is half the bot's own average in that period. Descriptive; nothing is chosen.

## Result (24 Dec, repeat run identical)
1. **Confirmed.** Ticks 2024-26: +0.164, t 1.59, 2.3% of re-drawn histories <= 0 (bars +0.209, 0.8%). Data not used for choosing: NQ 2010-15 +0.187 (4.4%), ES +0.059, YM +0.020, RTY +0.076, all together +0.075 (4.3%). NQ Nov 2026 +0.338 on 22 trades: says nothing.
2. **Confirmed, by design.** 16 best of 727 trades carry the tick profit; without 20 best -0.055, without 20 best and 20 worst -0.019; 8% reach the full target; quarters above 0: 50% (ticks), 75% (bars).
3. **Confirmed, nothing unusual** (21-25% chance with the full edge; 7-19% of past stretches as weak).
4. **Too harsh on 2016-23** (rank 11 of 60, grid average +0.065 / +0.053 in 2016-23 / 2024-26). New doubt: rank 1 of 60 in 2024-26, and that period was looked at in many tests. Walk-forward 2016-26 +0.208 (t 3.01), but -0.02 in 2024-26 (it picked stop 0.05, target 10x every year).
- Addendum: half the edge, six accounts: 115,398 / 121,500 a year (2016-23 / 2024-26) against 162,067 / 182,733; zero edge 74,633 / 72,448.
