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

## Result (2026-11-29; `docs/jx_runs/batch_r13_20261129.txt`, re-run identical): **PASS**
**Process note:** this plan was written before any run. Parts (a), (c) and the pot sizes were run once before the plan was pushed; the
funding part (b) ran only after the push. One mechanical fix was made before any figure was recorded: delisted #522 fills are now
dropped before the #389/#522 merge, as the engine does. With that, the base reproduces the engine exactly ($15,118/yr).

- **(a) Open-gap rejections:** 1 fill of 3,125 (0.03%). Effect +$89/yr (a losing fill removed).
- **(b) Funding:** HL hourly funding covers 97% of fill-days.
  - The mean charge is **−0.008% per fill**: on crash days funding is negative, so longs are **paid**.
  - Base with funding: $16,030/yr (+$912).
- **(c) Delisted holds:** 2 #522 fills.
  - (c1) exit at the fill-day close: +$1,680/yr (both were winners);
  - (c2) −50% loss: −$303/yr.
- **All together (a+b+c1): $17,801/yr** (118% of R12) → **PASS**. With (c2) instead: $15,818/yr.
- **Smaller pots (harsh, no extra frictions):**

| Pot | Per year | Return on the pot |
|---|---|---|
| $5K | $5,222 | 104% |
| $10K | $10,243 | 102% |
| $15K | $15,118 | 101% |

**Conservative planning figure (excluding the c1 windfall):** ~$15.8K/yr on $15K, about 100% a year at any pot size from $5K up.
