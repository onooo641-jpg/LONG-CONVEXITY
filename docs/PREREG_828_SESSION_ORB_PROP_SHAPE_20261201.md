# PREREG #828 (2026-12-01): session opening-range strategies built to the firms' payout shape

## Why
- #826 measured what the firms' rules pay a trade with **no edge**: about $2.8–3.2K per account per year, if
  - the target is 1.25R (LucidFlex, 40% rule) or about 1.75R (Topstep);
  - commission is about $30 a trade or less (stop ≥ ~20 NQ points);
  - there are about 200 trades a year.
- The repo's own setups missed all three conditions (2R targets, 5–7 pt stops, $80–110 commission).
- #828 builds simple strategies that meet the conditions **by construction**, one per trading session. They don't overlap in
  time, so their accounts fail independently and never hold opposite positions at once.
- They are Jx's own: no shared-strategy or coordination clause applies.
- Every design value below comes from #826 or is a round number fixed now. None comes from these strategies' results.

## Strategy (`strategies/session_orb.py`)
- **Sessions** (New York time; each flat before the next opens):

  | Session | Opening range starts | Entries allowed until | Flat at |
  |---|---|---|---|
  | ASIA | 20:00 (evening before the trading date) | 22:30 | 01:30 |
  | LONDON | 03:00 | 05:30 | 08:30 |
  | NY | 09:30 | 12:00 | 15:55 |

- **Range:** high and low of the 1-minute bars in [open, open + L), with L ∈ {15, 30, 60} minutes (the grid).
- **Signal:** the first 1-minute close above the range high (long) or below the range low (short) after the range ends and
  before the entry deadline. Known at that bar's close.
- **Order:** a limit at the broken edge (the retest), valid from the next minute, expiring at the entry deadline.
  - Stop at the opposite edge, so risk = range height.
  - Target = entry ± k × risk, with k = 1.25 for Lucid accounts and 1.75 for Topstep accounts (#826).
  - Flat at the session's flat time.
- **Filters (#826 commission rule; fixed):** skip the day if the range height is < 20 or > 150 points.
- One trade per session per day.

## Data, costs, products
- NQ 1-minute bars 2016-01..2026-10 (`D.load("1m")`); `simulate(..., BacktestConfig(risk_per_trade_usd=900))`.
- **Lucid:** LucidFlex 50K DLL ON with the 40% evaluation rule (`--lucid-cons 0.40` model, #822 addendum C), k = 1.25.
- **Topstep:** Topstep 50K Consistency (real-time loss limit), k = 1.75.
- Coin flip: 200 runs, seed 1, `radar_price.flip`.

## Decision-time table
| Decision | Input | Known when |
|---|---|---|
| Range | bars inside the range window | at the range end |
| Signal and order | first close beyond the range | that bar's close; the order is live from the next minute |
| Exit | stop / target / flat time | as they happen |
| Choice of L per session and product | SEARCH 2016-01..2020-12: the L with the highest real net among those with real > 0 **and** coin-flip median > 0 | 2020-12-31 |
| Anti-hedge (only against the friend's account, if run together) | open positions at the entry minute | entry minute |

## Gates and verdict
1. **Executable replay (before any PASS):** 60 random days per selected configuration. Step minute by minute, using bars
   closed by then. ≥ 98% of days must be identical to the whole-day generator.
2. **PASS (#828), judged on 2021-01..2026-10** for the combined own portfolio (one account per selected session × product,
   Lucid ≤ 5, Topstep ≤ 5) — all of:
   - ≥ 3 accounts;
   - net ≥ $8,000/yr;
   - cash on hand ≤ $10,000;
   - HOLDOUT 2024-01..2026-10 net > 0;
   - every selected configuration has a positive coin-flip median on VALIDATE 2021–23;
   - the replay gate passed.
3. Also reported:
   - each configuration's commission per trade and trades a year (checks the design rule);
   - the plan with the friend's Topstep account added.

```
uv run python -m scripts.session_orb_828_20261201 | tee docs/jx_runs/session_orb_828_20261201.txt
```

## Result (2026-12-01): PASS
**Run:** `docs/jx_runs/session_orb_828_20261201.txt` (re-run identical).
- **Design check:** commission $7–17 a trade (the target was ≤ $30); 71–178 trades a year.
- **Chosen on SEARCH:** Lucid ASIA 30m, LONDON 30m, NY 15m. No Topstep configuration qualified: every SEARCH real and
  coin-flip figure there was negative or near zero.
- **Own portfolio** (3 Lucid accounts), 2021-01..2026-10: **$10,502/yr, $2,324 cash on hand.** HOLDOUT 2024–26: $6,824/yr.
  All five checks passed.
- **Replay gate** (`docs/jx_runs/replay_828_20261201.txt`): **60 of 60 days identical** for each configuration, stepped
  minute by minute on closed bars.

**Robustness** (`docs/jx_runs/session_orb_828_robust_20261201.txt`; reported, verdict unchanged):
- **Entries late:** 1 minute late $5,708/yr; 3 minutes late $8,551/yr. Path noise of about ±$3–4K/yr.
- **Commission ×2:** $10,580/yr (wide stops make commission small).
- **By year:** 2016 −$722, 2017 $1,400, 2018 $1,652, 2019 $5,275, 2020 $911, 2021 $16,373, 2022 $18,545, 2023 $6,456,
  2024 $5,115, 2025 $10,247, 2026 $4,661. Full period $6,458/yr; 2016–20 is in-sample for the choice of L.
- **Start-month risk:**
  - deepest dip: median −$2,324, 1 in 10 −$4,086, worst −$4,487;
  - 12-month net: median $3,867; 11% of starts lose in year one.
- **Coin-flip portfolio:** median $8,638/yr, 10th percentile $5,104/yr, 100% positive. **The payout is mostly the firm's
  structure**, as #826 predicted. The strategies' own edge is small.
- **Lucid 50% add-on:** identical (no day reaches 40% at 1.25R).

**Realistic expectation:** about $6–10K/yr from 3 LucidFlex accounts with about $2.5–4.5K of cash. It uses Jx's own
strategies, so it doesn't depend on the friend or on Lucid's answer about shared strategies. Lucid's 5-account cap leaves 2
slots for the friend's strategy if Lucid allows it.

**Next:**
- add to the bot, with the Asia session crossing midnight;
- add to the daily forward log;
- before money: 20 clean forward sessions, as #822's addendum B.
