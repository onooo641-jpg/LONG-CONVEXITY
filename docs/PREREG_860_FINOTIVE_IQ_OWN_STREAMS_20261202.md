# PREREG #860 (2026-12-02): Jx's own five streams (#829) at Finotive Futures and IQ Capital Futures

**Why.** Jx corrected the summary of prop search 4 (#821): the friend does not trade the strategy. Re-reading #821, its kills
were mostly ownership rules ("a system obtained from a friend", "your own strategies", source code), which still exclude the
friend's strategy but **never applied to Jx's own streams**. #841 priced the own streams at every other modelled product
open to Malaysia. Goat and Tradeify are excluded there (Malaysia restricted), and Blueberry was priced. **Finotive Futures
and IQ Capital Futures were never checked for own streams.** Third-party directories (propfirmmatch, saveonpropfirms,
thegodfunded) suggest neither restricts Malaysia; Finotive allows bots on Instant/One-Step; IQ Capital allows bots with full
source access. All of this is unverified until official pages are read.

**Stage 0 (desk, official pages; fetched by GitHub job `uprop6pages` into `data/public/prop6_pages.json.gz`).** KILL a firm
if any of these fails:
1. Malaysia not restricted (official list);
2. fully automated own bots allowed on the product (exact wording recorded);
3. an execution path the repo supports: ProjectX, or NinjaTrader via CrossTrade (Rithmic or Tradovate);
4. rules published in enough detail to model.

Then **rules gate:** a `backtest/rules_register.py` entry covering all 22 categories, with
`uv run python -m scripts.rule_gate` showing no unknown. Every "risk" becomes a written support question.

**Stage 1 (pricing): exactly the #841 method, nothing re-optimised.**
- #829 book (`scripts/p5_robust_829_20261201.book`);
- 5 accounts, one stream each;
- trades scaled to product risk/900;
- `recycle()` with the product's rules, loss limit on open P&L in real time;
- JUDGED 2021-01..2026-10, HOLDOUT 2024-01..2026-10.

**PASS (per product, same as #841):**
1. 5 accounts ≥ $5,000/yr;
2. holdout ≥ $3,000/yr;
3. cash on hand ≤ $5,000.

**Knowable at decision:** the replay-gated #829 orders; account rules act on closed trades and open P&L as they happen.

**Compliance read first:**
- account caps;
- copy trading between own accounts;
- one account per IP / device;
- hedging across firms (Jx's streams also run at Lucid);
- news windows.

A clause that bans running the same own strategy at another firm kills that firm for this plan.

```
uv run python -m scripts.own_streams_860_20261202 | tee docs/jx_runs/own_streams_860_20261202.txt
```
