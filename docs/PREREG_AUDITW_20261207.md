# PREREG AUDITW (2026-12-07): re-run W and his original with the external audit's corrections

## Why
An external review of the repo (Jx, 7 Dec; 47 findings) raised problems that could inflate W's reported figures. The
code confirms these:
- **#1 Look-ahead in the stop.** `strategies/ltf_sweep.py` builds the stop from bars with `ts <= confirmed_at`. Bars
  are stamped at their open, so this includes the bar that opens at `confirmed_at` and has not closed when the order
  is sent. The live engine (`bridge.live`, closed bars only) cannot see that bar, so its stop can differ.
- **#20 Replay gate too weak.** The "60/60 identical" W replay gate matched orders by `valid_from` and side only, not
  by entry, stop or target.
- **#3 Scaled, not simulated.** W's $1,300 figures were simulated at $900 and scaled; contracts were rounded, not
  floored.
- **#4/#5 No broker rounding.** Entries are unsnapped gap midpoints, while the bot snaps the entry to the 0.25 grid
  and sends brackets in whole ticks.
- **#32–#36 Costs missing.** API and CrossTrade fees were set to $0, and payout FX was not charged.

## Corrections (mechanical; no strategy parameter changes)
- **C1:** the stop's protective leg uses only bars closed by the order time (`ts < confirmed_at`). This becomes the
  strategy default (`stop_leg_closed_only=True`); `False` reproduces the old figures.
- **C2: broker rounding** as `bridge/topstepx.order_payload` does it:
  - entry = `snap_entry` (buy down, sell up, 0.25 grid);
  - stop and target = snapped entry ∓ `bracket_ticks` × 0.25;
  - orders with a bracket under one tick are dropped, as the bot refuses them.
- **C3:** simulate each setting at its own risk ($900 or $1,300) with the engine's floor sizing. No scaling.
- **C4: platform fees.**
  - Topstep API $14.50/month (`XFARules` default).
  - Lucid: CrossTrade $49/month, charged in full to the one account (conservative). The per-account cost at 5 accounts
    ($9.80) is reported too.
- **C5: FX and wire.** Payout FX and transfer costs are charged as 1.5% of positive annual net. This is an assumption,
  not a quote: it understates FX cost slightly, because payouts exceed net.

## Data, windows, firms
As CMPTOP (`scripts/compare_friend_top_20261203.py`):
- Databento NQ 1-minute data, 2016-01..2026-10-29.
- Windows SEARCH / VALIDATE / HOLDOUT, plus a time-weighted 2016–26.
- Firms: Lucid with ladder + DLL on open loss + 40% consistency, and Topstep 50K Consistency. One account.
- Fills: touch, strict, strict + 1 min late.
- Settings: his original ($900), his original at $1,300, W, #868a, #868c. #872i is dropped: it fails the replay gate.

## When each input is known
- The order time is `valid_from` = close of the CHoCH bar.
- After C1, entry, stop and target use only bars closed by then. Sizing uses the stop distance at that time.
- Fills and exits come from bars after `valid_from` (unchanged engine).

## Outputs
1. **The CMPTOP table with C1–C5**, plus the attribution: W strict 2016–26 and HOLDOUT with old figures, then C1 alone,
   then C1+C2, then C1+C2+C3, then all.
2. **Replay gate v2:** over the last 60 Databento sessions, the live engine (`forward_822.run_model`, at the setting's
   risk) vs the whole-day backtest orders. Matched on valid_from, side, entry, stop and target (within 1e-6). Reported
   before and after C1, for W and his original.
3. **The share of W orders whose stop changes under C1,** and the mean change in points.

## Decision rule (fixed now)
- **W stays the recommended setting if,** under C1–C5 with strict fills, its 2016–26 and HOLDOUT $/yr both exceed his
  original's (at $1,300) by ≥ 20% on both firms, and replay gate v2 matches ≥ 58 of 60 sessions after C1.
- **Otherwise** the recommendation is withdrawn, pending a new search on corrected code.
- Either way, the corrected figures replace the old ones on START_HERE and the README, and the old ledger rows are
  marked superseded.

## Addendum A (2026-12-07, written before any AUDITW output): Topstep call-up sensitivity
- **Audit #24–26:** the W comparison runs Topstep with the Live call-up off (`max_payout_usd_per_cycle=None`). The
  call-up logic exists in `recycle` (#TOPSTEP_CALLUP, 29 Nov), but it was never applied to W.
- **Added output 4,** for W and his original at $1,300 (C1–C5, strict fills, Topstep only): 2016–26 and HOLDOUT $/yr
  with the call-up at:
  - $40K of trader payouts (Topstep's published average);
  - $20K;
  - after 3 payouts (worst case in older snippets).
- Live Funded income is counted as $0, and each call-up restarts with a new Combine (as in #TOPSTEP_CALLUP).
- Reported, not judged. Script: `scripts/audit_w_callup_20261207.py`.

## Result (2026-12-07): W stays the recommended setting
**Corrected table (C1–C5, strict fills), $/yr per account:**

| Setting | Lucid 2016–26 | Lucid HOLDOUT | Topstep 2016–26 | Topstep HOLDOUT |
|---|---|---|---|---|
| W | $11,408 | $14,531 | $11,089 | $10,210 |
| His original at $1,300 | $5,216 | $9,583 | $2,275 | $5,349 |
| W / original | ×2.19 | ×1.52 | ×4.88 | ×1.91 |

**Decision rule:**
- **Part 1 YES:** W beats his original by ≥ 20% on both firms and both periods (table above).
- **Part 2 YES:** replay gate v2 matched 60/60 sessions after C1, with prices compared.

**What else the run showed:**
- **Old figures reproduced exactly** in the "old" attribution row (W strict $10,815 / $15,152 and $9,817 / $11,703).
- **C1 affected 2 of 707 W orders in 2024–26 and changed no W result.**
- **Addendum A (Topstep call-up), W 2016–26 / HOLDOUT:**
  - $40K paid: $9,975 / $10,210;
  - $20K paid: $8,885 / $8,716;
  - after 3 payouts: $5,528 / $7,031.
- **Re-runs:** the AUDITW and addendum A outputs were re-run identically; the replay gate re-run is in progress.
- **Files:** `docs/jx_runs/audit_w_20261207.txt`, `audit_w_callup_20261207.txt`, `replay_gate_w_v2_20261207.txt`.
  Response to every finding: `docs/AUDIT_RESPONSE_20261207.md`.
