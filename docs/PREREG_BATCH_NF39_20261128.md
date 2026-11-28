# Batch NF39 (#714–#717): timing and relative-value signals inside Hyperliquid's thin altcoin perps — pre-registered 2026-11-28, before running

**Why:**
- Every passing non-prop edge so far is a liquidity-provision effect: wick bids that buy forced selling.
- This batch tests four *different* mechanisms on the same thin, retail, permissionless venue. None was tested before (CANDIDATES has
  no lead-lag, residual-reversal, hour-of-day or alt-weekend rows):
  - slow price discovery in thin alts after BTC moves;
  - idiosyncratic overreaction;
  - intraday liquidity cycles;
  - weekend thin-book drift.

**Data:**
- HL hourly candles, `wickscale_hl_1h.parquet`: 196 perps, 2026-04-24..2026-11-25.
- `v_usd` = volume × close. BTC is the reference; BTC and ETH are excluded from the traded alt universe.

**Common:**
- **Costs:** 0.045% taker per side (0.09% per leg, round trip). Stress: costs × 1.5.
- **Size:** min($1,500, 1% of the signal period's USD volume), scaled down so that ≤ $15,000 is open at once.
- An exit hour with no trade rolls to the next traded hour, up to +3 h; otherwise the trade is dropped.
- **Split:** Stage 1 = data start..2026-08-15 (kill only); Stage 2 = 2026-08-16..2026-11-25 (unseen).

| # | Idea | Rule |
|---|---|---|
| 714 | **BTC → thin-alt lead-lag** | When BTC's hourly return is ≥ +1% (≤ −1%), at that hour's close buy (sell) every alt with ≥ $20K volume that hour. Exit at the next hour's close. **Stale-print check:** the same trade entered one traded hour later (enter at the next traded close, exit at the traded close after it) must also have mean > 0 in Stage 2. |
| 715 | **Daily residual reversal** | At each 00:00 UTC close, residual = alt's 24 h return − β × BTC's 24 h return (β from the previous 30 days of hourly returns). Among alts with ≥ $480K volume in the past 24 h, **long the 5 lowest residuals and short the 5 highest**, hold 24 h. Each leg is a trade. |
| 716 | **Hour-of-day** | Equal-weight alt basket (alts with ≥ $20K volume in the previous hour), long for one hour. **Stage 1 selects** the 3 UTC hours with the highest mean basket return. Stage 2 trades only those hours. One trade = one basket-hour with $15,000 notional (capped by 1% of summed volume); cost 0.09%. |
| 717 | **Alt weekend drift** | Equal-weight alt basket minus BTC (one-for-one hedge), Saturday 00:00 → Monday 00:00 UTC. **Direction = the sign of the Stage 1 mean.** One trade = one weekend, $15,000 notional, cost 0.18% (two legs). |

**Stage 1 KILL:**
- #714/#715: ≥ 30 trades and mean net ≤ 0.
- #716/#717: the selected hours' (or direction's) Stage 1 mean ≤ cost. The Stage 1 figures are in-sample selections for #716/#717.

**Stage 2 PASS:** all of
- #714/#715 (standard NF bars): ≥ 30 trades, mean net ≥ 0.3%, t ≥ 2, positive without the 3 best trades, positive at costs × 1.5;
  for #714 also the stale-print check.
- #716/#717: ≥ 10 trades, mean net > 0, t ≥ 2, positive without the 3 best, positive at costs × 1.5.
- **All four:** Stage 2 ≥ **$1,000/yr** (capacity floor).

**Multiple testing:** four tests. Only a pass with Stage 2 t ≥ 2.5 goes to the radar forward log.

**Known limits:**
- Hourly closes in thin books can be stale (NF16 lesson). This is why #714 carries the delayed check.
- #716 and #717 have no such check, so a pass there would be reviewed for stale-print effects before any forward log.

**Script/output:** `scripts/batch_nf39_20261128.py` → `docs/jx_runs/batch_nf39_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_nf39_20261128.txt`, re-run identical): **0 of 4**

| # | Idea | Stage 1 | Stage 2 (unseen) | Verdict |
|---|---|---|---|---|
| 714 | BTC → alt lead-lag | −0.30% (t −15.1, 7,608 trades) | +0.05% (t 2.73); one traded hour later −0.06% (t −3.83) | KILL |
| 715 | daily residual reversal | +0.34% (t 1.17) | +0.16% (t 0.52) | FAIL |
| 716 | hour-of-day (00h, 16h, 20h chosen on Stage 1) | +0.02% net | −0.10% (t −2.40) | FAIL |
| 717 | alt weekend drift | −0.10% gross, below the 0.18% cost | −0.14% | KILL |

**Reading:**
- Thin HL alts do **not** lag BTC in a tradeable way. In Stage 1 they over-shoot and revert within the hour. The small Stage 2
  positive vanishes one hour later, so it is a stale-close effect.
- Intraday and weekend timing patterns are smaller than the 0.09% taker cost.
- Residual reversal is positive but noisy (t 0.5).
- The only working mechanism on these venues is still resting liquidity (wick bids), which earns the spread instead of paying it.
