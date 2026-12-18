# Working in this repo (read first)

Owner: Jx. Project: prop-firm account recycling (Topstep 50K) with a friend's automated NQ
strategy, plus a search for other structural edges. README.md explains the business.

## Standing rules
- Branch: all work goes on `claude/ict-trading-resources-ugh07b` (the fetch workflow only
  runs on it). Two sessions may work at once: run `git pull --rebase` before every commit
  and push, and never force-push. Do not merge other branches unless Jx asks.
- No strategy-parameter changes (mechanical fixes are fine). Do not reinstate the 11:00 cutoff.
- **Pre-register every test before running it**: write `docs/PREREG_<NAME>_<YYYYMMDD>.md`
  (question, data, exact rule, costs, pass criteria), commit and push it, then run.
- **No pass without an executable replay (rule added 2026-12-01 after #529).** Before any idea is called PASS, run it through a
  day-by-day (or tick-by-tick) program that sees only what was knowable at each decision. Score the program's own trades, not a
  formula over the whole history. Every pre-registration lists, for each decision (enter, size, exit, select, merge, de-duplicate),
  the time its inputs become known. Banned: dropping, merging or choosing trades by an outcome later in the same day or period
  (#529's #389/#522 merge), and selecting events by something that appeared after the commitment (NF43's later hyperps).
  Robustness checks must run on the executable book, not on a shared helper that could carry the bug.
- **Rules gate before any prop test (rule added 2026-12-02 after a day of reversals):** a prop product is backtested or
  quoted only after its entry in `backtest/rules_register.py` covers all 22 rule categories from the firm's own pages
  (`uv run python -m scripts.rule_gate` shows no unknown). Every "risk" becomes a written support question before money.
  Compliance clauses (account stacking, rolling, opposite positions with other people, one account per IP, news sizing)
  are read before economics.
- **Search gate first (2026-12-01):** no idea is pre-registered or fetched before it passes `docs/SEARCH_GATE.md` (new, access,
  payer, ROI arithmetic, durability, data survives the event via a probe, executable replay). Build the top 1–3 fully, one at a time.
- **Staged tests (kill early, never pass early).** Pre-register stages from cheapest to most expensive:
  Stage 0 desk check (rules, bot policy, Malaysia access, five-part filter: minutes); Stage 1 pilot on the
  cheapest small slice of data (e.g. 2 months, 2 chains) with a KILL-ONLY threshold set loose enough that a
  real opportunity would not fail it by noise; Stage 2 the full test. A stage may stop the test early when the
  idea clearly fails; it may never declare a pass early, and the full-test rules are never changed after
  seeing pilot data.
- Every reported figure needs a reproducible command and a row in `docs/FIGURES_LEDGER.md`;
  raw output goes to `docs/jx_runs/<script>.txt`; re-run once and confirm identical output.
  **Jx (2026-12-15): skip the repeat run for ideas that fail;** re-run only results that pass or are adopted.
- Each tested idea gets a row in `docs/CANDIDATES.md`. Numbering: main branch continues
  from #60; the non-prop branch uses #100 upward to avoid collisions.
- Be honest about uncertainty; say which facts are verified vs third-party vs assumed.
- Never commit API keys or secrets. Spending money needs Jx's explicit approval.
- The friend's live trading runs on the friend's own computer and account.
- No help evading prop-firm rules or bot detection; no geoblock circumvention.
- Opportunity lists: structural, data/economics-driven edges only. Leave out Jx's YouTube,
  homestay or other creativity-dependent ventures. Prefer non-Malaysia-focused ideas with
  ROI comparable to Topstep recycling.
- Jx wants work carried through to a conclusive answer without asking permission at each step.
- **Never ask Jx for permission for the next step (rule set by Jx, 2026-11-22).** Decide and do everything that can be done without him:
  pre-register, fetch, test, fix, re-run, record, push. Only stop for things only Jx can do or decide: spending money, accounts/KYC,
  placing live trades, or facts only he can obtain (e.g. a checkout price behind a login). Report what was done, not what could be done.

- **No support emails for Jx (rule set by Jx, 2026-12-08).** Do not ask Jx to send support emails or chats. Verify from
  official pages only. Where a rule is unclear or the page is silent or blocked, choose the setup that does not need the
  answer, or treat the firm/variant as out. The zero-email plan is 5 LucidFlex 50K on Jx's own streams (friend not
  trading at Lucid); Topstep with the friend's code stays out unless Jx brings an answer himself.
  **Refined 2026-12-08 (Jx: "I would lose money opportunities"):** an unclear firm is not dropped unpriced. Price it as if
  the unclear point were allowed (rules gate marks it "risk"). If it clears the pass bar and beats the marginal option,
  it goes into ONE batched question for Jx, with the $/yr at stake. Otherwise drop it silently. Never send drip-fed
  emails; at most one batch, only when money is proven at stake (#882).

- **Names (Jx, 2026-12-08):** "W" is **Jx's** strategy (the settings he chose in #868, run on the sweep code,
  `FRIEND_VARIANTS["ltf_sweep#868W"]`). **"Z" (Jx, 2026-12-08) is the friend's strategy** (his default settings, formerly
  "his original"); always call it Z. Do not label things with test numbers when talking to Jx.
- **Headline period (Jx, 2026-12-08):** compare strategies on 2024-01..2026-10 (the current regime), not 2021–26.
  Other periods may appear as context only.
  "#829 session streams" are Jx's session ORB streams. Never call W the friend's strategy.

- **Jx's folder (Jx, 2026-12-18): `00_JX_START_HERE/` is the only part of the repo Jx reads.** It holds the dashboard, bot setup,
  the all-firms table, what failed and the repo map. After every result that changes a figure, status, setting or
  next step, update `00_JX_START_HERE/1_DASHBOARD.md` (and the other pages there if they are affected) in the same push.
  Everything else (scripts, data, logs, preregs, ledger) is the working side; never move it, because paths are load-bearing.

## Benchmark every idea against
**Corrected 2026-11-26 (`docs/AUDIT_PRE_LIVE_20261126.md`): the loss limit is checked on OPEN P&L in real time.**
`recycle()` now does this by default (`realtime_mll=True`, needs the `mae_usd` column `simulate` adds); figures made before
then used closed P&L and are optimistic (`realtime_mll=False` reproduces them). Coin flips must go through
`scripts/radar_price.flip` (it swaps worst/best open P&L for flipped trades).
Topstep 50K Consistency path, 2016–26, corrected (2026-11-27): **$39,949 real net ($3,689/yr)**, coin-flip median $7,699 (78% positive),
worst dip −$3,862. Lucid's EOD drawdown ignores open P&L (set `realtime_mll=False` for Lucid EOD accounts). Old closed-P&L benchmark (Standard path): $44,359, coin flip $18,046, worst dip −$3,520. Multi-firm plan figures: `docs/PREREG_PORTFOLIO2_20261120.md` (Topstep + Lucid + MFFU,
Breakout dropped: no API) and `docs/PREREG_MARKETMIX_20261120.md` (NQ/ES/YM mix with anti-hedge filter).

## Tools in the repo
- `backtest/recycle.py`: `XFARules` + `recycle()` model any prop-firm rule set
  (trailing/static drawdown, buffers, caps, ladders, consistency, one-time pricing, instant funding).
- Friend's trades: `simulate(pd.read_parquet(D.PROCESSED_DIR / "ideas_orders_NQ.parquet"), D.load("1m"),
  BacktestConfig(risk_per_trade_usd=900))`, see any `scripts/*_20261120.py` for the pattern.
- Coin-flip structural test: same trade sizes, random sign, commission kept, 200 runs, seed 1.
- Free public data: the sandbox network blocks most sites. Add a job to `scripts/fetch_public.py`,
  put its name in `.github/fetch_public_request.txt` and push; GitHub Actions (US servers) runs it
  and commits `data/public/*.parquet`. Existing data: Hyperliquid candles/funding, DefiLlama
  lending/pools/prices, Polymarket (blocked from US), MYX snapshots.
- Tests: `uv run pytest -q`.

## Where results live
- **`docs/INDEX.md` first:** the repo has three workstreams (A prop-firm recycling, B liquidation bot #100,
  C non-prop search/radar). Write prop-firm notes to `docs/NOTES_JX.md` and non-prop notes to
  `docs/NOTES_NONPROP.md` (except verdict sections a pre-registration already names in NOTES_JX).
- `docs/NOTES_JX.md`: running log and conclusions (latest: "Conclusion of the 2026-11-20 search").
- `docs/IDEAS_64_STATUS.md`: status of the original 64 ideas.
- `docs/HANDOFF_NONPROP.md`: what non-prop ideas were tried, why they failed, what is left.
- `docs/HANDOFF_GO_LIVE_CROSSTRADE.md`: going live on Lucid / DayTraders via CrossTrade: status, facts with sources, checklist.
