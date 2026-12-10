# LUCIDREPLAY: does the live bot, with Jx's Lucid settings, place the orders the Lucid figures assume? (2026-12-10)

**Why.** The earlier replay (PR1, `prop_replay_20261201`) found 100% identical prices at Topstep settings and $900. Jx
will run something different:
- LucidFlex 50K, Z at **$1,300**, guard **off**, 40-micro ceiling;
- with today's bridge changes (orphan sweep, roll check, account-profit ceiling).

The Lucid figures use the research book `C875._book(bars, {}, 1300, late=False)`: Z, certain-only fill bar, snapped
orders. This replay checks the bot against that book, size included.

**Data.** The same 150 random weekdays as PR1: `np.random.default_rng(1)` over 2016-01-04..2026-10-27, processed NQ
1-minute bars.

**Rule.**
- **Live side.** `LiveEngine` with `DryRunBroker` (nothing is sent), ticked every minute 09:30–15:30 ET.
- **Config.** The PR1 config with these changes: `preset="LucidFlex 50K"`, `max_contracts=40`, `daily_loss_limit=1200`,
  `consistency=0.40`, `use_guard=False`, `risk_usd=1300`.
- **What is recorded.** For each journal `placed` row: direction, entry, stop, target and qty.
- **Model side.** For each research-book trade on that day (filled trades only): direction, entry, stop, target, and
  `min(contracts, 40)`.

**Decision timing.** The bot sees only bars up to each minute. Nothing is chosen with later information. Its own
orders are scored.

**Classes per day with data.**
- **identical:** every book trade has a placed order with the same direction, entry, stop and target (to 1e-6), and
  the same quantity.
- **qty-only:** prices match and the quantity differs.
- **price-only:** direction matches and a price differs.
- **logic:** a book trade with no placed order, or a different direction.

A day where the bot placed an order the book does not fill is counted separately as "placed, not filled in the
model". That is expected for limit entries.

**Pass.** identical ≥ 98% of days with a book trade, and no logic days. qty-only and price-only days are explained
one by one.

**Output.** `scripts/lucid_replay_20261210.py`, written to `docs/jx_runs/lucid_replay_20261210.txt`. Run twice and
check the two outputs are identical.

## Run 1 (`docs/jx_runs/lucid_replay_20261210_run1.txt`): NOT YET

| Days with a book trade | identical | qty-only | price-only | logic |
|---|---|---|---|---|
| 111 | 85 | 0 | 26 | 0 |

**Explanation of the 26 price-only days.** Every one differs by exactly half a tick (0.125) on the entry, and stop and
target are equal.
- **Not a real difference.** The journal's `placed` row logs the strategy's raw gap midpoint. The order the broker
  receives is snapped: `crosstrade.bracket_levels` and `snap_entry` move buys down and sells up. That is the book's
  price.
- **One real difference: 2018-04-27, 34 vs 35 micros.** The bot sized from the raw entry, while the model sizes from
  the snapped entry.

## Addendum A (2026-12-10, before run 2)

- **Fix (mechanical, no strategy change).** `LiveEngine.send` sizes from the snapped entry and a stop a whole number
  of ticks away, exactly as `audit_w.snap_orders`. An order whose stop is under one tick away is skipped, as the book
  drops it.
- **Scoring change.** The bot's journaled entry is passed through `snap_entry`. This is the price the broker payload
  carries, so the bot is scored on what it actually sends.
- Classes and the pass bar are unchanged.

## Run 2 (`docs/jx_runs/lucid_replay_20261210.txt`): **PASS**

All 111 days with a book trade are identical: direction, snapped entry, stop, target and quantity. There are no
qty-only, price-only or logic days.
- 3 days have no data (holidays).
- 36 days have no book trade; on 32 of them the bot rested a limit entry that the model also leaves unfilled.

The live bot with Jx's Lucid settings ($1,300, guard off, 40-micro cap) places exactly the orders the Lucid figures
assume.
