# PREREG FILLBAR-B (2026-12-07): settle the fill-bar order with free tick data

## Question
FILLBAR left a wide band for W: fill-bar targets allowed (Lucid $11.4K/yr) vs only when certain ($2.8K/yr). For each
ambiguous trade (entry and target inside the same 1-minute bar, bar opened on the far side of the entry), did price
reach the entry BEFORE the target within that minute? Where in the band is W really?

## Data
- **Trades:** W and his original at $1,300, corrected AUDITW model, strict fills, `fill_bar_target="allow"`. Ambiguous =
  exit in the fill bar with a target exit AND the fill bar opened on the far side of the entry (exactly the trades
  `certain_only` changes). Listed by `scripts/fillbar_b_list_20261207.py` → `data/public/fillbar_b_minutes.csv`.
- **Ticks:** Dukascopy `USATECHIDXUSD` (Nasdaq-100 CFD, free, public datafeed, bid/ask ticks), the hourly file of
  each ambiguous minute plus the hour before, fetched by GitHub Actions (job `ufillbar`, paced, no key). Mid = (bid+ask)/2.
- NQ futures and the Nasdaq-100 CFD are arbitrage-linked; inside one minute the CFD's path is used as a stand-in for
  NQ's path after removing the level difference (basis).

## When each input is known
Only the order of prices inside the already-chosen fill minute is read; no trade is selected or changed by anything
after its own exit. Trades are taken exactly as the engine produced them.

## Exact rule
1. **Basis** per trade = median over the 5 minutes before the fill minute of (NQ 1-minute close − CFD mid at that
   minute's last tick). CFD levels: entry_c = entry − basis, target_c = target − basis.
2. **Mapping check (per trade):** the CFD minute range must be within 0.5–2.0 × the NQ bar range and the CFD minute
   close−open must have the same sign as NQ's (or both |·| < 1 point). Otherwise the trade is UNRESOLVED.
3. **Primary verdict (strict, like the engine):** long: TARGET-AFTER-FILL if the first CFD tick ≤ entry_c − 0.25 occurs
   before a later tick ≥ target_c + 0.25 within the minute; FILL-AFTER-TARGET otherwise (including when the target
   level is only reached before the fill). Short mirrored. If the CFD never reaches entry_c − 0.25 or target_c + 0.25
   inside the minute (basis noise), UNRESOLVED.
4. **Secondary (basis-free) check, reported:** long: time of the minute's lowest CFD tick < time of its highest tick
   (short mirrored). Agreement with the primary verdict is reported.
5. **Re-scored book:** each ambiguous trade takes its `allow` result if TARGET-AFTER-FILL, else its `certain_only`
   result. UNRESOLVED trades take the `certain_only` result (pessimistic). Non-ambiguous trades are identical in both.
   Prop $/yr evaluated exactly as AUDITW (FIRMS_COST, FX 1.5%).

## Validity gate (else INCONCLUSIVE)
- ≥ 80% of ambiguous trades resolved, AND
- secondary check agrees with the primary verdict on ≥ 80% of resolved trades.

## Decision (fixed now)
- **W reinstated** if the re-scored strict figures are ≥ $3,000/yr on both firms in 2016–26 and HOLDOUT AND ≥ 1.20 ×
  his original re-scored the same way.
- **W stays withdrawn** otherwise.
- Reported either way: share TARGET-AFTER-FILL; re-scored figures; the SELBIAS haircut applied on top.

Commands:
```
uv run python -m scripts.fillbar_b_list_20261207          # ambiguous minutes -> data/public/fillbar_b_minutes.csv
# GitHub Actions job ufillbar -> data/public/fillbar_b_ticks.parquet
uv run python -m scripts.fillbar_b_20261207 | tee docs/jx_runs/fillbar_b_20261207.txt
```

## Addendum A (2026-12-07 ~16:25 UTC, before any tick data is seen): pilot on a 25% sample, kill-only
**Why.** The full fetch (run 47852061943, 1,566 hour files) has been running over an hour. A pilot gives an early read.

**Sample.** A random 25% of the ambiguous trades per model, `random_state=1`: W 183, original 36, 256 hour files.
- Job `ufillbar_s` → `data/public/fillbar_b_ticks_pilot.parquet`.
- Same UA, pacing and back-off as the full job.

**Method.**
- Verdicts use the same `verdicts()` as the full test.
- Each unsampled or unresolved ambiguous trade is given TAF with probability p, where p is the sample's TAF share among
  resolved trades.
- 20 draws, seed 1. Each draw is re-scored and evaluated as in the full test.

**Report.** Median and min–max of W's and the original's $/yr per firm and window, plus the sample TAF share with a
95% Wilson interval.

**Kill-only rule.** The pilot can only stop W early:
- if the upper 95% TAF bound, applied to every ambiguous trade, leaves W below $3,000/yr in any firm/window cell, the
  pilot declares "W stays withdrawn";
- otherwise the result is "no early decision", and the full test decides.

The pilot can never reinstate W. The full-test rules above are unchanged.

```
uv run python -m scripts.fillbar_b_pilot_20261207 | tee docs/jx_runs/fillbar_b_pilot_20261207.txt
```

## Addendum B (2026-12-07 17:15 UTC, before any Databento trade data is seen): NQ futures trades as the primary source
**Why.** Dukascopy refuses most requests from GitHub runners: 79 of the first 100 hour files failed in the pilot, and the
earlier runs were lost. Jx approved Databento (existing free credits, 2026-12-07).

**Data.** Databento GLBX.MDP3 `trades`, NQ.v.0 (the backtest's own contract), for each of the 786 distinct fill minutes
[minute, minute + 1 min). Raw CME data is licensed: the workflow commits only the verdicts
(`data/public/fillbar_b_verdicts_nq.csv`).

**Verdict per trade (strict fills, as the engine).** No basis or mapping step is needed: it is the same instrument.
- **Long:** TAF if a trade at ≥ target + 0.25 prints after the first trade at ≤ entry − 0.25 in that minute.
- **Short:** mirrored.
- FAT if not, UNRESOLVED if either level does not trade.
- Trades sharing a timestamp keep Databento's sequence order.

**Re-scoring, validity and decision:** as in the main pre-registration. TAF trades keep the `allow` result; FAT and
unresolved trades take `certain_only`. Validity needs ≥ 80% resolved. The secondary check does not apply (exact
instrument), so the validity gate is resolved ≥ 80%.

**This replaces the CFD route as the primary verdict.** If both sources finish, their agreement is reported.
```
uv run python -m scripts.fillbar_b_nq_20261207 | tee docs/jx_runs/fillbar_b_nq_20261207.txt
```

## Result (2026-12-07 18:40 UTC, addendum B: Databento NQ trades; `docs/jx_runs/fillbar_b_nq_20261207.txt`, re-run identical; ledger FILLBARB)
- **Coverage:** 100% resolved for both W (733) and the original (146). The data cost $8.67 of Databento credit (Jx-approved).
- **Target after the fill:** W 188 (26%); original 32 (22%).
  - In about three of four ambiguous trades, the target traded before the entry filled.
  - The old engine counted those as wins. They were not.

$/yr per account, 2016–26 / HOLDOUT:

| | Lucid | Topstep |
|---|---|---|
| W ($1,300) | 2,839 / 3,918 | 1,615 / 1,291 |
| His original at $1,300 | 2,429 / 5,171 | 858 / 2,199 |
| W HOLDOUT after the 22%/25% selection haircut | 3,056 | 969 |

- **Settled position:** both strategies sit at the low (`certain_only`) end of the FILLBAR range.
- **Decision: W STAYS WITHDRAWN.** W is below $3,000/yr on Topstep, and not ≥ 1.2 × the original.
- **#875** (search under the conservative rule) now runs as pre-registered.
- The Dukascopy CFD route was abandoned: 503s from GitHub runners, 28 of 256 pilot hours. No agreement check was possible.
