# PREREG #529 executor replay (2026-12-01): does the live program reproduce the backtest?

**Why.** #529 has a planner (`tools/wick529/planner.py`) but nothing that places bids, exits at the close, cancels stale bids
or enforces the pot. Before 2027-01-26 (forward-test go/no-go) a live program has to exist, and the backtest figure is only a
fair estimate of it if the program, run day by day, makes the same trades. This replay checks that.

**Program under test.** `tools/wick529/executor.py` (new). One daily cycle just after 00:00 UTC:
1. cancel all of its own resting bids from the previous day;
2. close every lot whose exit is due (reduce-only IOC);
   - a #389 fill exits at the close of its fill day;
   - a #522 fill exits at the next day's close;
   - every lot in a coin where a #522 bid filled that day exits at the next close (the planner's documented deviation);
3. stop placing new bids if equity has fallen more than the kill threshold below its high-water mark (default $3,150, the
   reserve from `docs/PREREG_529_START_RISK_20261129.md`);
4. plan the day's bids with the planner's own functions (`levels`, `plan_for`), then:
   - round prices down to Hyperliquid's tick rules (5 significant figures, at most 6 − szDecimals decimals);
   - round sizes down to szDecimals;
   - drop orders under $10;
5. place the bids: post-only (ALO), or a plain limit if the bid is at or above the best ask at placement;
6. write every action to a journal.

**Replay.** The same cycle, run day by day on Hyperliquid daily candles with a paper exchange.
- **Data:** `data/public/uncharted_385_candles.parquet`.
- **Window:** 2024-02-01..2026-10-31, the window of R12/R13.
- **Fills:** harsh terms as in the engine: a bid fills only if the day's low is ≥ 2% through it; the fill price is
  min(bid, open); costs × 3 (`R9.HL_COST`).
- **Pot:** $15,000 of notional (equity × leverage), constant, as in the engine.
  - **Live-like margin:** carried #522 lots use margin too. Fills beyond the pot are rejected one by one, in a random order
    within each day (seed 1), since daily bars do not show which wick came first.
- **Sizes:** each bid is min($1,500, 1% of the previous day's USD volume), as the planner does. The engine used the fill day's
  volume, which is not known when the bid is placed.
- **szDecimals:** not in the candle file. The replay rounds prices only (5 significant figures, rounded down) and leaves sizes
  unrounded; it says so.
- **Not modelled here** (already measured in R13): open-gap post-only rejection, funding and delisting. Exit slippage beyond the
  costs × 3 is not modelled either.

**Reference.** The engine's book for the same window and terms: R12/R13 = **$15,118/yr**, reproduced in the same run.

**Reported.**
- Replay $/yr, fills, and the ratio to the engine.
- The effect of each deviation alone, starting from the engine:
  - previous-day sizing;
  - both bids filling on deep days;
  - margin with carried lots, first come first served;
  - price rounding;
  - the $10 minimum.
- The worst month and the largest drawdown of the replay, and the kill switch's effect if it ever triggers.

**Pass criteria (registered now):**
- **PASS:** replay ≥ **80%** of the engine's $/yr **and** ≥ **$10,000/yr** on the $15K pot. The backtest figure is then a fair
  estimate of the program.
- **FAIL:** otherwise. Report which deviation costs most, change the executor's design to remove it (e.g. pro-rata sizing), and
  re-register before re-running. The rule (#389 + #522) is never changed.

**Unit tests (before the replay):** lot accounting and exit timing, idempotent re-runs (no double placement on the same day),
cancellation of stale bids, the kill switch, tick rounding, and the ALO / plain-limit choice.

```
uv run pytest -q tests/test_wick529_executor.py
uv run python -m scripts.replay_529_executor_20261201 | tee docs/jx_runs/replay_529_executor_20261201.txt
```

## Result v1 (2026-12-01, `docs/jx_runs/replay_529_executor_20261201.txt`): FAIL
- **Engine:** $15,118/yr, 3,125 fills.
- **Executor with every deviation off (reproduction):** $14,350/yr (94.9%), 3,006 fills. The 4% gap is fills the executor cannot
  take: the planner needs 32 completed bars, the engine's #389 only 30 days of age (diagnosed in v2).
- **Each deviation alone:**

| Deviation | $/yr | Change |
|---|---|---|
| previous-day sizing | $13,588 | −$762 |
| both bids fill on deep days (both lots held to the next close) | $10,470 | **−$3,880** |
| margin: carried lots count, first come first served, at most $15K open | $13,276 | −$1,074 (fills 3,006 → 1,238) |
| price rounding | $14,322 | −$28 |
| $10 minimum | $14,286 | −$64 |
| delisted #522 holds kept | $16,031 | +$1,681 |

- **Live program, all on:** $9,273/yr without the kill switch, **$8,079/yr** with it (53% of the engine). The kill switch fired
  at equity $36,170: a $3,150 fall from a high-water mark is normal variance (largest drawdown $7,511).
- **What this means:** the engine's "$15K pot" scales each day's NEW fills to $15K but ignores the previous day's #522 lots.
  So it can hold up to ~$30K of positions. The planner's deep-day rule (both lots to the next close) was never what the engine
  tested.

## Addendum v2 (registered 2026-12-01, before running v2): executor design matched to the engine's own rules
The rule (#389 + #522) is unchanged. Only how the program carries it out changes. Each choice follows from what the engine
does; none is picked from the v1 numbers.
1. **Deep days:** every lot keeps its own registered exit.
   - A #389 lot exits at its fill day's close, even if the #522 bid in that coin also filled.
   - A #522 lot exits at the next close.
   - **Why:** each lot then follows a rule that was tested on its own (#389, #522). The v1 rule (#389 lot held to the next
     close) was tested nowhere.
2. **Capacity, as the engine counts it:**
   - **New fills:** at most one pot ($15K) of new fills per day. An intraday watcher cancels the day's remaining bids once
     the filled notional plus the largest remaining bid would exceed it.
   - **Total positions:** at most two pots ($30K) open, including carried #522 lots. Hard backstop: account leverage 2× on
     $15K equity.
   - **Why:** the engine allows a pot of new fills a day plus the previous day's #522 lots.
   - **Replay:** first come first served, random order within a day (seed 1). Watcher overshoot is not modelled.
3. **Kill switch:** no new bids once equity is more than **$7,500** below the starting equity.
   - **Why:** that is the worst start-to-trough loss in the Binance 2020–26 stress path
     (`docs/PREREG_529_START_RISK_20261129.md`, −$7,423). Losing more than any historical start did means something is broken.
   - The v1 trailing $3,150 threshold mixed up the reserve (money to set aside) with a stop.
4. **Listing age:** kept as the planner has it (32 completed bars). The cost is reported.

**Same pass criteria:** the live program (all deviations on, kill switch on) ≥ 80% of the engine's $/yr **and** ≥
$10,000/yr. If v2 fails, the honest live estimate is v2's figure, and the #529 numbers in `docs/EDGES_PASSED.md` and the
investor material are restated to it. There is no v3 tuning.

## Result v2 (2026-12-01, `docs/jx_runs/replay_529_executor_20261201_v2.txt`): FAIL, and the reason is in the engine
- **Live program v2:** **$8,341/yr** (55% of the engine), kill switch never fired. Worst month −$3,487; largest drawdown −$7,997;
  capacity reached on 40 days.
- **Capacity is solved:** the watcher alone gives 98.3% of the reproduction.
- **Deep days are the problem.** Alone, "both bids fill, each lot its own exit" costs −$5,668/yr.
- **Root cause, from the engine's own fills (same window, harsh):**
  - On the 966 coin-days where both bids filled, the #389 lot averaged **−0.74%**. The 2,019 shallow-only #389 fills averaged
    +1.98%, and #522 fills +5.85%.
  - The engine's merge (`D1.combined`) drops those 966 losing lots. That uses knowledge (did the #522 bid fill later that day?)
    which a live program does not have when the #389 bid fills.
  - **The $15,118 headline therefore contains a look-ahead.**
- **Standalone books (executable as tested), $15K pot:** #522 alone **$9,084/yr** (1,106 fills); #389 alone $4,381/yr.
- **Restated live estimate (as registered in addendum v2):** about **$8.3K/yr** on $15K on Hyperliquid, not $15K. dYdX and
  Paradex figures come from the same merge, so they are overstated too (not replayed; scale ≈ 0.55 assumed).

## Addendum v3 (registered 2026-12-01, before running): #522-only program, and an executable forward criterion
This is **not a re-tune of v2.** It is a different rule that was registered and passed on its own earlier (#522, WK1: Stage 2
+3.97%/fill, t 5.89, PASS). It needs no knowledge of the future.
- **Program:** the v2 executor with `--rules 522`: one bid per coin at the #522 level, exit at the next close. Capacity watcher
  and kill switch as in v2.
- **Faithfulness criterion:** replay ≥ **80%** of the #522-alone engine book ($9,084/yr) → **FAITHFUL**. Its $/yr is reported
  as the #522-only live estimate. No absolute bar applies: this restates a figure, it does not test a new edge.
- **Forward test (paper, 2026-12-01 → 2027-01-26):** the registered #529 verdict in `scripts/review_529_forward.py` stays as
  registered. That scorer drops #389 fills on #522 coin-days, which is the same look-ahead.
  - The script now also prints two **executable** figures: #522 alone, and both rules with every lot kept.
  - **Go-live gate, registered now before any forward fill is scored:** #522 alone ≥ **30 fills and mean ≥ +1.0%**, on the
    radar's harsh terms.

## Addendum v3b (registered 2026-12-01, before running): restate start risk and the cash plan with #522 only
- **Same scripts, methods and rules** (`docs/PREREG_529_START_RISK_20261129.md`, `docs/PREREG_CASHPLAN_20261130.md`). The only
  change is the book: `--rule522` uses the #522 fills alone instead of the #389/#522 merge.
- **Reserve rule, unchanged:** the 1-in-10 deepest loss on the Binance path. The cash plan's set-aside rule is unchanged too.
- **Recorded either way:** these replace the merged-book figures in `docs/START_HERE.md` and `docs/EDGES_PASSED.md`.

```
uv run python -m scripts.start_risk_529_20261129 --rule522 | tee docs/jx_runs/start_risk_529_522only_20261201.txt
uv run python -m scripts.cashplan_20261130 --rule522 | tee docs/jx_runs/cashplan_522only_20261201.txt
```

## Result v3 / v3b (2026-12-01): #522 is executable and faithful, but NOT durable → #529 leaves "passed"
- **v3 replay:** FAITHFUL. Live program $9,776/yr on $15K on HL 2024-02..2026-10 (101% reproduction).
- **v3b start risk, #522 alone** (`docs/jx_runs/start_risk_529_522only_20261201.txt`):

| Path | Deepest loss median | 1 in 4 | 1 in 10 | Worst | 12-month losing |
|---|---|---|---|---|---|
| HL | −$353 | −$1,387 | −$1,862 | −$2,699 | 0% |
| Binance 2020–26 | −$11,838 | −$21,059 | **−$25,256** | **−$36,224** | 26% |

  - **Reserve by the registered rule: $25,256 for a $15K pot. Pot-at-risk flag: YES** (12-month worst −$34,739).
  - The merged book's −$3,150 / −$7,423 / 4% came from the look-ahead.
- **v3b cash plan with a $5K #522 pilot:** set aside $4,000 (was $2,500). The pilot alone: 12 months losing 26%, worst −$11,580,
  more than the pot.
- **Decomposition** (`scripts/decompose_529_20261201.py`):
  - **#522 per fill, by year:**
    - Binance: 2020 +9.85%, 2021 +13.39%, **2022 −5.92% (506 fills)**, 2023 +2.74%, 2024 +7.46%, 2025 +1.15%,
      2026 +0.01%, which is −$32K pot-weighted.
    - HL: 2024 +8.67%, 2025 +3.19%, 2026 +3.92%.
  - **Bad years** (n ≥ 20 and mean < −1%, the D-batches' rule): #522 Binance [2022]; #389 alone Binance [2022, 2025];
    both rules Binance [2022].
  - **#389-only fills** (coin-days where #522 did not fill) look excellent in every year. That is the same selection effect,
    because "did not go deeper" is known only at the close.
- **Status:** #522 / #529 is **not durable** by the standard every D-batch used. It moves to "forward test only" next to #569
  and #555.
  - The forward test and its #522 go-live gate stay.
  - **Even a pass there would not undo the Binance 2022 result.** Live money would need a reserve far above the edge's yearly
    return.

## Addendum v3c (registered 2026-12-01, before running): is #520 (the rule behind Paradex #636) durable?
- **Rule:** #520 = one bid at the #522 level (4σ30, clipped 5–30%), exit at the same day's close. A single bid, so the merge
  look-ahead does not apply.
- **Data:** Binance USD-M 2020–26 and HL 2024–26, harsh fills (2% through, costs × 3), $15K pot.
- **Durability rule (the D-batches'):** a bad year = ≥ 20 fills and mean < −1%. Any bad year → #520 / #636 "not durable",
  demoted like #529.

```
uv run python -m scripts.durability_520_20261201 | tee docs/jx_runs/durability_520_20261201.txt
```

## Result v3c (2026-12-01): #520 NOT durable → Paradex #636 demoted too
- **HL, per fill:** 2024 +8.31%, 2025 +5.04%, 2026 +2.66%. No bad year, but the dollars shrink: $12.7K, $6.9K, $3.4K.
- **Binance, per fill:** 2020 +3.75%, 2021 +9.15%, **2022 −3.04% (507 fills)**, 2023 +1.92%, 2024 +7.13%, 2025 +1.39%,
  2026 +0.78%. Pot-weighted 2025 −$3.9K and 2026 −$14.4K.
- **Verdict by the registered rule: NOT DURABLE.** Every own-capital wick-bid edge (#529, #522, #520 / #636) is now forward
  test only.
