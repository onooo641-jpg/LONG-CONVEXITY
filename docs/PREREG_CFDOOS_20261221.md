# PREREG CFDOOS (2026-12-21): win back the switched-off settings only on data they never saw

**Question (Jx: "can we fix these?").** The 60 s hold is fixed (v1.27). The 1-second quote difference is not a bot
bug: per trade the bot's timing is as good or better (OD575 A1 +0.223 R on the bot's rule vs +0.206 on the old model).
Most of the drop from $214K to $201K/yr is Finotive 1-Phase's close-based stop being switched off (B3) and pricing lower.
Four settings would earn more in 2024-26 but cannot be re-adopted on 2024-26 data (already used to choose them):
- Finotive 1-Phase: A1_C1.25 ($30,533 vs current A1 $26,561) or LM60_C1.25 ($35,609; limit at mid, 60 s, soft 1.25);
- FundingPips: LB60 ($28,602 vs $26,836);
- (FunderPro LB30_C1.5 prices below its current setting on 2024-26, $30,348 vs $31,875: not a candidate.)

**Data.** US100 Dukascopy ticks 2021-01-04 .. 2023-12-29 (never used for any entry or limit choice). Trades from US100 1m
bars (CFDFILLS `build_trades`, `CFDFILLS_START/END`), replayed with the bot's own quote rule (`CFDLEVER_QUOTE=prev`), all
15 CFDLEVER variants. Caveat: the soft-stop H values were chosen on NQ bars 2016-23, so for C1.25 this period overlaps
the bars it was picked on (US100 ticks and the bot's quote rule are new); a pass is weaker evidence for the soft stop
than for the limit entry.

**Timing of decisions (executable replay).** Signal at the 09:35 bar close (known 09:36:00); limit price = last quote at
or before 09:36:00; limit expiry, hold end, soft exit (1-minute close known at the minute end) and the 15:55 flat each
use the last quote at or before their second. No outcome later in the day is used.

**Rule (rule OD575 h2=0 for both firms).** A candidate is adopted only if, on 2021-23, its mean R per trade beats the
current setting's (A1) AND it beats it in at least 2 of the 3 calendar years. Finotive 1-Phase: if both candidates
qualify, take the one with the higher 2021-23 mean R. Its $/yr is then the 2024-26 price above (EA-rule replay).

**Confirmation of kept settings (report, with one action).** WSFunded (OD575 h2=1) and Finotive Pro (h2=0) LB60 vs A1 on
2021-23: if LB60 is below A1 overall AND in 2 of 3 years, that firm goes back to market entry.

**Costs.** Spread and slippage are in the ticks; the firm simulator is not re-run for 2021-23 (per-trade R only).

**Outputs.** `data/public/cfdoos_us100_eaquote.csv`, `docs/jx_runs/cfdoos_ticks_20261221.txt` (workflow `cfdoos.yml`),
decision `uv run python -u -m scripts.cfdoos_20261221` -> `docs/jx_runs/cfdoos_20261221.txt`. Kill-only: none (single
stage). A failed candidate is recorded and not re-tested on these years.

## Result (run 2026-12-21, workflow run 50815591136; decision re-run identical)
2021-23 US100 ticks, bot quote rule, OD575, mean R per trade (`docs/jx_runs/cfdoos_20261221.txt`):
- Finotive 1-Phase: A1 +0.1430; A1_C1.25 +0.1332 (beats A1 1/3 years); LM60_C1.25 +0.1171 (1/3) -> **keep A1**.
- FundingPips: A1 +0.1430; LB60 +0.1081 (1/3) -> **keep A1**.
- WSFunded (h2=1): A1 +0.1598; LB60 +0.1210, below A1 overall and in 2 of 3 years -> **REVERT to market entry**.
- Finotive Pro: A1 +0.1430; LB60 +0.1081, below in 2 of 3 years -> **REVERT to market entry**.
Action applied (`scripts/cfdoos_book_20261221.py`, `docs/jx_runs/cfdoos_book_20261221.txt`, re-run identical): 2024-26
WSFunded 40,985 -> 38,572 (cash 7,935), Finotive Pro 37,553 -> 32,589 (cash 13,710); six accounts 192,525 -> 185,148
(cash together 38,208). `InpLimitSec` 0 at both; presets regenerated. A1 is positive in every unseen year.
