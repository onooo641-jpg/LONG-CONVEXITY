# PREREG FILLBAR (2026-12-07): is W's edge an artefact of the fill bar?

## Why
A hold-time check for IQ Capital's 15-second rule found:
- 40% of W's trades (corrected model, strict) enter and exit in the SAME 1-minute bar; they win 94% and carry $347K of
  W's $283K total net (2016–26, $1,300). Trades held 2+ bars lose $89K net.
- `backtest/engine._resolve_exit` checks the target from the fill bar itself, using that bar's whole high (long) or low
  (short). For a resting limit entry, the bar usually opens on the far side of the entry; within the bar the high may
  have printed BEFORE price came down to the entry. OHLC cannot tell. The engine already treats stop-vs-target in one
  bar pessimistically, but not entry-vs-target in the fill bar. The external audit (AUDITW) did not cover this.

## Rule (mechanical; no strategy parameter changes)
New engine option `fill_bar_target`:
- `"allow"` (old behaviour, default): the fill bar's high/low can hit the target.
- `"certain_only"`: in the fill bar the target counts only when the order is certain to have filled at the bar's open
  (long: open ≤ entry; short: open ≥ entry), so the whole bar comes after the fill. Otherwise the target can be hit
  from the NEXT bar on. The stop is still checked in the fill bar (pessimistic, unchanged).
Exits on later bars, stop-vs-target ambiguity, fills and costs: unchanged.

## Runs
His original at $1,300 and W, corrected AUDITW model (C1–C5), strict fills and touch fills, firms as AUDITW (Lucid,
Topstep), `allow` vs `certain_only`. Also the share of trades whose target came from an uncertain fill bar.

## When each input is known
Entry at valid_from or later as before; under `certain_only` a fill-bar target is credited only when the fill is known to
precede every price in that bar.

## Decision rule (fixed now)
Under `certain_only`, strict fills:
- **W stays recommended** if its 2016–26 and HOLDOUT $/yr are > 0 on both firms AND ≥ 1.20 × his original's (same
  treatment).
- **If W's figures fall below $3,000/yr on either firm in either period**, the recommendation is withdrawn: the edge is a
  fill-bar artefact until live or tick data show otherwise. Going live is put on hold.
- Otherwise (positive but < 1.20 × original, or between): reported as "weakened", W kept only as a candidate pending the
  forward log.
The `allow` figures are reported next to them as the optimistic end of the band.

Command: `uv run python -m scripts.fillbar_20261207 | tee docs/jx_runs/fillbar_20261207.txt`

## Result (2026-12-07): W WITHDRAWN under the pre-registered rule
**Strict fills, corrected model, $/yr per account, 2016–26 / 2024–26:**

| Setting | Fill-bar target | Lucid | Topstep | Raw trade net 2016–26 |
|---|---|---|---|---|
| W | allow (old) | $11,408 / $14,531 | $11,089 / $10,210 | +$283,036 |
| W | **certain_only** | **$2,779 / $3,919** | **$1,383 / $1,370** | **−$114,099** |
| His original at $1,300 | allow | $5,216 / $9,583 | $2,275 / $5,349 | −$101,653 |
| His original at $1,300 | certain_only | $2,581 / $5,171 | $922 / $2,199 | −$265,153 |

- **Same-bar exits:** 40% of W's trades under `allow` (net +$347K, i.e. more than all of W's profit); 2% under
  `certain_only`. W's win rate falls from 77% to 66%.
- **Touch fills tell the same story:** W raw net +$381K → −$56K.
- **What it means:** W's edge over his original, and most of its profit, comes from crediting a 0.5R target inside the
  same minute the entry filled. 1-minute OHLC cannot say whether that target printed before or after the fill. The truth
  lies between the two rows; `allow` is the optimistic end, `certain_only` the pessimistic end. The band is too wide to
  go live on.
- **Decision (pre-registered):** W's figures fall below $3,000/yr under `certain_only` → **recommendation withdrawn;
  going live on hold** until data that resolves the fill bar (tick or 1-second data, or live fills) shows otherwise.
- **The prop structure still helps:** even with raw trade net negative, the prop rules turn it into small positive $/yr
  (losses capped at fees). That is the coin-flip-like structural floor, not an edge.
