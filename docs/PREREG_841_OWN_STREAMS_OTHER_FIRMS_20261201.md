# PREREG #841 (2026-12-01): #829's five own streams at every other modelled firm product open to Jx

**Question.** Lucid caps Jx at 5 funded accounts across all products (#835 closed). Which other firm products, open to a
Malaysian resident and allowing Jx's own bot, pay #829's five streams enough to add capacity?

**Stage 0 (desk, done before the run; sources in `docs/PROP_VERIFY_20261122.md`, captured pages
`data/public/prop4_pages.json.gz`).**
- Excluded, Malaysia restricted: Goat Funded Futures (help article 14094470; checked today after its pages looked
  bot-friendly), FundedNext Futures, MyFundedFutures, Alpha Futures, FuturesElite, Blue Guardian Futures, Tradeify.
- Excluded, other: Top One (bots banned), Traders Launch (no supported platform), Bulenox (bot answer unknown, and its rules
  lose on coin flips: prop search 2).
- Already done: TTP Prime (#837), DayTraders EOD (#836), DayTraders Static (#823), Topstep (#828: no configuration qualified).
- **Scanned here:**
  - TTP Futures Instant 50K ($299 and $499, sensitivity prices). TTP's page: EOD trailing-to-static drawdown, copy trading
    "between your own 2 accounts".
  - DayTraders S2F 50K: the official targets ($3,500 / $3,000 / $2,500), 20% best-day rule, 10 qualifying days, payout
    100%. Priced at $199 and $342 (third-party), with the $1,250 daily pause modelled as a per-trade loss cap. DayTraders'
    page says the balance must stay above the level "at all times, including intraday", so this is real-time.
  - FTMO Futures Growth 50K and Pro 50K (Malaysia not restricted; bot policy for futures not verified: open item).
  - Blueberry Ascent 50K (own bots only, "Running a system obtained from a friend" banned; no Malaysia mention in 160 help
    articles).
  - TFD Static Core / Pro: information only (Malaysia unverified, excluded until support confirms).

**Data and rule.**
- #829's book: `scripts/p5_robust_829_20261201.book` (5 streams, 1.25R, anti-hedge across streams).
- Nothing is re-optimised per firm. Each stream goes on its own account (5 accounts per product).
- Trades are scaled to the product's modelled risk (`radar_price.scaled`, risk/900), as prop search 2 did.
- Each account runs through `recycle()` with the product's rules, via `M.series`; the five are summed.
- Loss limit on open P&L in real time (default). The EOD/closed-P&L variant is printed for information only.
- Windows: JUDGED 2021-01..2026-10, HOLDOUT 2024-01..2026-10.
- **Knowable-at-decision:** entries and exits are the replay-gated #829 orders (100% identical in the executable replay).
  The account rules act on closed trades and open P&L as they happen. No choice uses later outcomes.

**PASS (per product)**, on the real-time model — all of:
1. 5 accounts 2021–26 ≥ $5,000/yr;
2. holdout ≥ $3,000/yr;
3. cash on hand ≤ $5,000.

A product that passes is usable only if its open Stage 0 items clear (support questions).

```
uv run python -m scripts.own_streams_841_20261201 | tee docs/jx_runs/own_streams_841_20261201.txt
```
