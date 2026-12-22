# PREREG CFDTICKPATH (2026-12-22): open-P&L extremes from the tick path, not from NQ bars

**Question (from an outside audit Jx pasted, 2026-12-22):** the CFD book engine takes each trade's P&L from the US100
tick replay (bot quote rule), but its worst and best open P&L during the trade (MAE/MFE) still come from NQ 1-minute
bars (`cfdtick2._tick_on` only widens MAE when the tick loss is bigger). Firm rules on floating loss, daily loss on
equity and equity-trailing drawdowns read MAE/MFE. Do the account figures change when MAE/MFE come from the ticks?

**Data:** the CFDQUOTE tick replay again (Dukascopy US100 ticks 2024-01..2026-10, same trades, quote rule `prev`),
workflow `.github/workflows/cfdtickpath.yml`, which also writes, per trade and entry variant, `mae_`/`mfe_` = worst and
best open P&L in points on the closing-side quote (BID long, ASK short) from the fill tick to the exit tick inclusive
(`cfdlever.path_ext`). Output `data/public/cfdlever_us100_eaquote_path.csv` (derived per-trade table only).
Check: its `pts_A1` must equal the current quote table (same trades, same exits); else no verdict.

**Decision times:** unchanged from CFDBOOK. MAE/MFE are only read by the account simulator for breaches and trailing
floors of that same trade; nothing selects, sizes or merges trades on them.

**Rule:** `CFDTICKPATH=replace`: for a trade with tick coverage, MAE = max(tick worst, loss), MFE = max(tick best, gain)
(times the trade's S ratio, as the P&L adjustment). `CFDTICKPATH=max`: max of bar and tick extremes (conservative).
Trades without tick coverage keep the bar values. Costs, settings, windows: as CFDBOOK (cost x1, current settings).

**Runs:** `CFDTICKPATH=replace` and `=max` with `CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv
uv run python -u -m scripts.cfdbook_20261221`, plus the unchanged run (no CFDTICKPATH; regression: must equal
`docs/jx_runs/cfdbook_20261221.txt`, verified identical before this file).

**Decision:** per account, the dashboard figure becomes the lower of the current and the `replace` 2024-26 $/yr (cash:
the higher). A change of more than 10% in any account's 2024-26 $/yr is reported to Jx as a model error, with the
cause. `max` is context. Re-run once; must be identical.

**Wording (adopted now, no test needed):** "real fills" on the dashboard means: tick-replayed fills (each trade replayed
on Dukascopy US100 ticks with the bot's quote rule), not broker statements. Broker behaviour is checked only by a live
MT5 demo.

## Result (2026-12-22, run 50957837227; book runs after this file was pushed)
Tick table check: 2,190 trades, every `pts_` and `kind_` column equal to the quote table; tick MAE coverage 100%;
worst open loss median 1.05 S (spread at entry included). Book (`docs/jx_runs/cfdtickpath_book_replace_20261222.txt`,
re-run identical; `max` identical to `replace`): only FunderPro changes, 2024-26 $29,828 -> $30,148, cash alone 6,468 ->
5,550; every other account unchanged; six accounts 2024-26 $192,525 -> $192,845; cash together 37,294 -> 37,833.
**Decision (as pre-registered):** dashboard keeps the lower $/yr (current figures) and the higher cash (37,833, shown as
~$38K, unchanged). No account moves more than 10%: the bar-based MAE/MFE was not a material error. The audit's point is
closed for profit and survival; broker fills remain for the live demo.
