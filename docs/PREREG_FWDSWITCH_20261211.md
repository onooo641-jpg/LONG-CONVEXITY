# PREREG FWDSWITCH (2026-12-11): when may a Z variant replace Z, judged only on forward data

**Why.** Every rule change to Z that looked better in the backtest failed on unseen data (0.75R on 2010–15, #869) or
lost to Z in recent starts (W, ROLLSTART2026). The only clean evidence left is the forward paper log
(`data/forward/own822_log.csv`, workflow forward_822). It records each model's signal from published bars before the
outcome is known, from 2026-11-30 on. This file fixes the switch rule before any judging-period result is seen.

**Candidates vs Z (`ltf_sweep`):** `ltf_sweep#868W` (W), `ltf_sweep#868a`, `ltf_sweep#868c`, `ltf_sweep#872i`. Nothing
is added later.

**Data and measure.** Rows dated 2026-12-11 or later only. The 30 Nov–10 Dec rows are already seen and are excluded.
Per row: R = `net_pnl_strict_certain` / `risk` (risk-normalised, so Z's $900 and the variants' $1,300 compare; an
unfilled or no-signal day is 0 R).

**When.** First judged on the first check-in after **both** (a) 2027-06-01 and (b) Z has ≥ 80 filled trades in the
judging window. Before that, the log is only reported, never acted on (stage rule: never pass early).

**Switch rule (all must hold for a candidate):**
1. Paired by date, the candidate's mean daily R minus Z's > 0, with a one-sided t-stat ≥ 2.0 (Holm-adjusted across
   the 4 candidates).
2. The candidate's total R over the window ≥ Z's total R + 10 R.
3. Executable replay: the one-account LucidFlex plan (ZLEVERS pipeline, worse of on-time/late) run on the judging
   window's trades earns more than Z's. Trades come from the candidate's own forward signals filled on the 1-minute
   data, scored only on what was knowable each day.
4. Rules gate unchanged (same firm and product).
If more than one passes, take the highest mean daily R. If none passes, Z stays, and the next check is 6 months later
under the same rule.

**Who decides.** Changing the friend's rules is Jx's decision (CLAUDE.md). A pass produces a recommendation with the
numbers. The bot's `BRIDGE_STRATEGY` is not changed without Jx.
