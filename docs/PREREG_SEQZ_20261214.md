# PREREG SEQZ (2026-12-14): buy Lucid accounts one at a time, over every monthly start

**Question.** ROTATEZ3 found that SEQ needs about $2,500 less cash than buying all 5 at once (copies) for about the
same profit. SEQ means: account k+1 is bought when account k passes its evaluation, and every account takes every Z
trade. That result came from one start date per window, and after the first move to live the model restarted all
accounts together. Two things are checked here:
- Does SEQ hold for every monthly start?
- Does re-staggering after each move to live (`SEQR`) do better?

**Rules gate.** "LucidFlex 50K (friend's strategy)", 0 unknown. Every account trades the same side of the same
signal; Lucid's limits are 5 funded accounts and 10 evaluations.

**Data and model.** As STAGGERZ and BUDGETZ: Z at $1,300, certain-only fill bar, entries 1 minute late, Lucid micro
costs (recost "A"), the $1,200 DLL on open loss. `BZ.plan_from` runs the evaluation, funded and live cycle with the
move-to-live trigger from start s0. CrossTrade is $49/month per user from s0.

**Plans, from each of the 118 monthly starts s0 (2016-01..2025-10).**
- `copies`: 5 accounts at s0, i.e. `plan_from([t] * 5, s0)`.
- `SEQ`: start_0 = s0. start_k is account k−1's first evaluation pass after start_{k−1}, from `L.eval_phase` on the
  book. Account k trades the book from start_k. The move-to-live trigger and restart are as in `plan_from`; at a
  restart every account that has started restarts at once.
- `SEQR`: as SEQ, and at each restart date S the staggering starts again: account 0 at S, account k at account k−1's
  first pass after S.
- Accounts whose start never comes, because there is no pass before the data ends, are never bought.

**When each input is known.** A start date is a pass date, which is known on that day (Jx buys the next evaluation
then). Restart dates come from `plan_from`'s own day-by-day cycle. Nothing is chosen by a later outcome.

**Measures per plan.**
- Deepest cumulative cash with CrossTrade.
- Share of starts covered by $3,000, $5,000, $7,500 and $10,000.
- Cash covering 50% and 75% of starts.
- Median net after 12 and 24 months (only starts with 24 months of data, s0 ≤ 2024-10).
- Median net to the end of the data, per year.
- Also shown for 2024–25 starts.

**Decision rule.**
- `SEQ` (or `SEQR`) is **confirmed better per dollar** if all three hold:
  - its 50% cash need is below copies';
  - its 75% cash need is below copies';
  - its median 24-month net is ≥ 90% of copies'.
- `SEQR` replaces `SEQ` as the recommendation only if it is confirmed and its median 24-month net is above SEQ's.
- Otherwise SEQ stays as ROTATEZ3 found it, and copies stays the plan for anyone with $12K of cash.

Re-run once; the output must be identical.
