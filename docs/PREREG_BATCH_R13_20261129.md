# PREREG Batch R13 #774 (2026-11-29): #529 live frictions not yet measured, and smaller pots

**Base:** HL #529 harsh fills (S5: 2% through, costs × 3), 2024-02-01..2026-10-31, $15K pot; R12's book = $15,118/yr.

**Frictions (each measured alone, then all together):**
- **(a) Open-gap rejection.** The live planner places post-only bids just after 00:00 UTC. If the day **opens below** the bid, a
  post-only order would cross and be rejected, but the backtest fills at the open. Drop every fill with open < bid level.
- **(b) Funding.**
  - Longs pay HL's hourly funding. Charge each fill the sum of hourly rates times the pot-scaled size: over the **whole fill day**
    (24 h) for #389 fills, and over the **fill day plus the next day** (48 h) for #522 fills.
  - This is conservative: real holds start at the fill time, not at 00:00.
  - Rates come from HL `fundingHistory` (fetch job `ur13funding`). Fills with no funding data are charged the median hourly rate of
    those that have it.
- **(c) Delisting.** The engine drops #522 fills whose coin has no next-day bar (it was delisted or data ended), so they never count.
  Count them, then add them back under two stresses:
  - (c1) exit at the fill day's close;
  - (c2) a −50% loss.

**Smaller pots (capital question):**
- Pots of **$5K and $10K** with the per-fill cap = pot ÷ 10 (and the 1%-of-volume cap unchanged), harsh fills.
- Report $/yr and % per year on the pot.

**Pass criteria:**
- **(a) + (b) + (c1) together:** harsh $/yr ≥ **$10,000** on $15K **and** ≥ **75%** of $15,118. This is **PASS / FAIL**.
- (c2) is reported as a stress case. The smaller pots are descriptive.

```
uv run python -m scripts.batch_r13_20261129 | tee docs/jx_runs/batch_r13_20261129.txt
```
