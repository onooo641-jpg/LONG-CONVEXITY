# #875 Settings search under the conservative fill-bar rule (pre-registered 2026-12-07, before the FILLBAR-B result)

## When it runs
Only if FILLBAR-B (`docs/PREREG_FILLBAR_B_20261207.md`) does **not** reinstate W, i.e. the tick check puts W nearer the
`certain_only` figures. If FILLBAR-B reinstates W, #868–#873 stand and this is not run.

## Question
Under `fill_bar_target="certain_only"`, does any setting of the friend's ltf_sweep rules clearly beat both W and his
original? "Clearly" means ≥ 1.20 × the better of the two, at both firms.

## Lessons applied
- **FILLBAR:** #868–#873 optimised into an engine flaw. W's 0.5R target made 40% of trades fill and exit in one bar.
  Every figure here uses `certain_only`, and each result reports its same-bar exit share.
- **#872/#873:** each figure is the worse of strict fills and strict + 1 min late. CHoCH is required; max stop 40–90;
  cut-off 14:00/15:00 (never 11:00).
- **SELBIAS:** a search winner's 2024–26 figure is about 22–25% lucky. That haircut is applied to the winner before any
  comparison with Jx's plan.

## Data, costs, firms, windows
- Corrected AUDITW model (C1–C5) and `certain_only`. Lucid and Topstep, one account each.
- Risk per trade: $900 or $1,300, part of the search.
- Windows: SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10-29, EARLY 2010-06..2015-12.

## Search space (#873's, with targets widened, because a farther target depends less on the fill bar)
| Setting | Values |
|---|---|
| lookback | 3–8 |
| penetration | 0.5/1/1.5/2/3 |
| confirm | 30/40/45/50/60/75 |
| FVG | 0.25/0.5/0.75/1 |
| entry | mid/shallow/deep |
| buffer | 0.25/0.5/1/2 |
| **target** | **0.5/0.6/0.75/1.0/1.25/1.5** |
| max stop | 40/50/60/75/90 |
| min stop | 1/3/5 |
| cut-off | 14:00/15:00 |
| risk | $900/$1,300 |
| CHoCH | yes |

## Sampling (1,000, deterministic)
Same rounds as #873:
- round 0: uniform, seed 3;
- rounds 1–2: re-learned on worst-case SEARCH + VALIDATE (never HOLDOUT), 70/30, seeds 2 and 4;
- round 3: neighbours of the top 10, seed 5.

## Benchmark
The better, per firm and window, of W and his original ($900 and $1,300), all under `certain_only` worst case.

## Selection
- **Step 1:** top 20 by VALIDATE, and VALIDATE ≥ benchmark at both firms. Plateau flag.
- **Step 2:** SEARCH ≥ benchmark at both firms, and EARLY ≥ his original's EARLY.
- **Step 3:** HOLDOUT for the top 3, looked at once. This is the fourth look at 2024–26, so it is **kill-only**: a top 3
  below 1.20 × benchmark at both firms is dropped.

There is **no PASS from history.** A survivor becomes a candidate only. It goes live only after the forward log (strict,
`net_pnl_strict_certain`) has ≥ 40 filled trades with net ≥ 0, and after the replay gate (60/60) and the coin flip
(beats the median at both firms).

## Execution
- GitHub Actions `combo868.yml` (search=875) or locally, results in `data/combo875/`.
- Merge: `uv run python -m scripts.friend_combo_875_20261207 | tee docs/jx_runs/friend_combo_875_20261207.txt`.
- Re-run once and confirm identical.

## Addendum A (2026-12-07 19:00 UTC, mechanical, before any result)
- **Script:** `scripts/friend_combo_875_20261203.py`. The date suffix matches the `combo868.yml` workflow's module pattern.
  The merge output is still `docs/jx_runs/friend_combo_875_20261207.txt`.
- **"His original" in Step 2:** the better of his original's EARLY at $900 and at $1,300, per firm (the stricter reading).
- **Trigger met:** FILLBAR-B kept W withdrawn (18:40 UTC), so the search runs.

## Addendum B (2026-12-07 23:00 UTC, mechanical bug fix found during the first merge, before any Step 2/3 outcome was used)
- **Bug:** the merge passed `_bars()` (data from 2015-12-01 on, for speed) to the EARLY check. EARLY 2010-06..2015-12
  therefore saw only December 2015 (20 trades for his original), and every setting scored the same EARLY as his original
  (Lucid −$52, Topstep −$38), so the EARLY condition in Step 2 could not drop anything.
- **Fix:** EARLY now uses the full 1-minute history (`D.load("1m")`), as #873 did. SEARCH/VALIDATE/HOLDOUT results
  (all from 2016 on) are unchanged; the 1,000 results are not re-run. EARLY checks run in a pool of 3 on bars up to 2016-01-08 (speed and memory only; checked identical to the full history for his original at $900 and $1,300: Lucid −$983/−$654, Topstep −$724/−$663).
- The first merge was stopped part-way through Step 2 and its output discarded. It had printed Step 1 (unchanged by
  this fix) and SEARCH/VALIDATE for 10 shortlisted settings, but no HOLDOUT for any of them. Rules, thresholds and the
  shortlist are unchanged.

## Result (2026-12-08 02:50 UTC; `docs/jx_runs/friend_combo_875_20261207.txt`, re-run identical; ledger C875): FAIL
- **Benchmark** ($/yr SEARCH / VALIDATE / HOLDOUT): Lucid $1,479 / $5,542 / $5,171; Topstep −$106 / $3,256 / $2,199
  (best per cell of W, original $900 and original $1,300). His original's EARLY 2010–15: Lucid −$654, Topstep −$663.
- **Step 1:** 20 settings beat the benchmark's VALIDATE at both firms ($12.4K–$18.1K a year in 2021–23). All are 1.25R at
  $1,300, nearly all lookback 7; plateau check: none a lone peak.
- **Step 2:** 19 dropped, because SEARCH 2016–20 (mostly −$500 to +$1,500) or EARLY 2010–15 fell below the benchmark. 1 vetted:
  lookback 7, penetration 1.0, confirm 45, FVG 0.5, mid, buffer 0.5, 1.25R, max stop 40, min stop 5, 15:00, $1,300.
- **Step 3 (kill-only):** that setting's HOLDOUT was Lucid $1,965 vs $5,171 and Topstep $310 vs $2,199, so it was killed.
- **Reading:** the search found settings that fit 2021–23 only. Outside that period they do worse than W or his original.
  Nothing goes to the forward log. W and his original at $1,300 remain the reference figures (FILLBARB).
