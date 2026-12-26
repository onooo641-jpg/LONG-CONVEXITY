# PREREG CFDPOOL (2026-12-26): a morning score learned from four index markets instead of one

**Why.** CFDEDGE D (ridge, NQ only) separated good from bad mornings with t 2.1-2.2, just short. The bot already uses one fact (clean opening). More rows, not more facts, is what is new here.
**Model.** The 12 facts of CFDEDGE D, unchanged, plus clean x opening move and clean >= 0.5 (two terms, for the known step). Rows: the bot's opening trade on NQ, ES, YM and RTY (each with its own range, cost 1 bp), result cut at -1 / +8.
Ridge, penalty rows / 10, standardised per market on the training years. Trained each January on all earlier years from 2011, all markets; scored on NQ only. For ES/YM/RTY rows the "S&P and Dow agreement" facts use the two other large indices.
**Known in time:** all facts at 09:36, weights from earlier years only, cut-offs from the training scores of clean (messy) mornings.
**Stage 1 (NQ 2016-23 only, kill only), two uses:** (a) clean mornings: skip the lowest third; taken minus skipped t >= 2.5, positive in 2016-19 and 2020-23. (b) messy mornings: trade the top third; mean >= +0.20 with t >= 2.5, both halves positive.
Shown for information: rank correlation of score and result.
**Stage 2 (survivor only):** account engine at the eleven $10K accounts, COSTLIM=1, `worse()` empty, profit +3%, first look at 2024-26. One try; no other models or cut-offs afterwards.
Command: `uv run python -u -m scripts.cfdpool_20261226` -> `docs/jx_runs/cfdpool_20261226.txt`

## Result (26 Dec 2026): FAIL at stage 1, both uses
8,868 rows by 2023. Rank correlation of score and result -0.012. (a) clean: taken +0.350, skipped +0.384, t -0.18. (b) messy top third: -0.003, t -0.02. Clean +0.362 against messy -0.056 stays the only useful fact. Closed.
