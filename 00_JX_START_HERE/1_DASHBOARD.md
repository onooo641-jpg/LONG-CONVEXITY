# DASHBOARD: start here (updated 2026-12-18)

This is the one page to open first. It shows what works, the numbers, what still has to be checked before real money,
and what is waiting on Jx. Everything else in the repo is supporting detail or history.

- **What failed, and why:** [`WHAT_FAILED.md`](4_WHAT_FAILED.md)
- **Where things are in the repo:** [`REPO_MAP.md`](5_REPO_MAP.md)

**Status:** nothing is trading with real money yet. Every number below comes from a backtest, and each one has a
reproducible command in [`FIGURES_LEDGER.md`](../docs/FIGURES_LEDGER.md).

---

## 1. What works: one account at each firm that passes

- **CFD firms** run the opening-drive bot (`mt5/OpeningDriveScaled.mq5`) on a 100K account.
- **Futures firms** run Z, the friend's strategy, at $1,300 risk on a 50K account.

| Firm | Type | $/yr (2024-26) | On real ticks | Most cash needed | $/yr ÷ cash | Days to 1st payout (typical / unlucky) | Fees paid by then | Typical 1st payout | Never paid |
|---|---|---|---|---|---|---|---|---|---|
| Finotive 1-Phase Pro | CFD | 39,806 | 28,125 | 7,243 | 5.5x | 64 / 181 | 1,828 | 3,015 | 0% |
| WSFunded Ultra (1 account max) | CFD | 37,646 | 29,344 | 5,246 | 7.2x | 73 / 218 | 1,058 | 2,125 | 0% |
| Finotive 1-Phase | CFD | 36,102 | 26,021 | 5,903 | 6.1x | 62 / 174 | 1,300 | 3,040 | 0% |
| **FundingPips 1-Step Flex** | CFD | 31,583 | ~18,000 ⚠ | **1,998** | **15.8x** | 106 / 232 | 666 | 1,647 | 17% |
| FunderPro Classic | CFD | 29,233 | 25,556 | 6,468 | 4.5x | 76 / 203 | 1,078 | 2,028 | 0% |
| Hola Prime 1-Step Fly ⚠ (demoted) | CFD | 29,080 | 13,499 ($8/lot comm.) | 3,352 | 8.7x | **54** / 170 | 958 | 2,826 | 0% |
| Funded Squad 1-Step Lite (new stop setting, 18 Dec) | CFD | 28,295 | ~21,800 (2x cost) | 5,832 | 4.9x | 92 / 198 (old setting) | 2,916 (old) | 9,730 (old) | 3% (old) |
| Lucid Flex 50K | Futures | 5,794 | n/a | 2,084 | 2.8x | 74 / 175 | 482 | 1,431 | 0% |
| Elevate X Standard 50K | Futures | 3,877 | n/a | 7,551 | 0.5x | 141 / 281 | 1,121 | 1,776 | 0% |
| TTP Prime 50K | Futures | 3,291 | n/a | 5,135 | 0.6x | 136 / 300 | 851 | 947 | 0% |
| Topstep 50K (baseline) | Futures | 2,197 | n/a | 4,786 | 0.5x | 112 / 241 | 1,184 | 1,822 | 0% |

**How to read the columns**
- **Most cash needed:** the deepest hole between 2021 and 2026.
- **Typical / unlucky:** the median start and the 90th-percentile start.
- **Never paid:** the share of starts still unpaid by October 2026.

**Notes**
- **"On real ticks"** reprices the same trades using real US100 tick prices, spread and stop slippage. Six of the
  seven CFD firms keep 71-87% of their profit (robust). **FundingPips keeps 58%, which counts as fill-sensitive**: its
  ~18K is an estimate scaled from a run at 1:5 leverage. Start it with one account and compare its first 20 trades.
- ⚠ **Hola Prime has been demoted.** Its official rulebook (read by Jx) charges $8 per lot round trip on Fly funded
  accounts:
  - With that charge, 1-Step Fly makes about **$13.5K/yr on real ticks** if a US100 lot is $1 per point, and about $21K
    only if a lot is $10 per point.
  - The 2-Step Lite account (no commission) makes about $12.3K.
  - Either way it is below Finotive, WSFunded and FunderPro. Malaysia access and the EA add-on are also still
    unconfirmed.
- **Also passing:**
  - FundedHero, with Jx's own session strategies: $7.2K/yr on $4.2K cash.
  - TradeDay passes only when you hold 5 accounts.
- **Full table with sources:** [`FIRST_PAYOUT_ALL_20261218.md`](3_ALL_FIRMS_ONE_ACCOUNT.md).

**Whole CFD book (several CFD accounts together, about $14K cash)**
- The backtest gives about $129-143K/yr for 2024-26.
- The careful planning figure is about **$80-100K/yr**:
  - choosing settings walk-forward, from past years only, takes some of it off;
  - so do pessimistic fills;
  - and 2025-26 were weaker years, with fewer clean trend days.
- See NOTES_JX, sections "CFD concerns 1, 2, 5" and "CFDBEST2".

**Why CFD beats futures here:** the CFD firms' rules (a static max loss, 1:5-1:20 leverage, cheap fees) fit a strategy
that wins about 20% of trades but earns a lot on trend days. The futures firms' trailing drawdowns cut that strategy
short.

---

## 2. Checks before real money (all three done, 18 Dec)

| Check | What it answers | Status |
|---|---|---|
| **Bot logic** | Does the MT5 bot take the same trades as the backtest? | ✅ **PASS.** 99.7-99.9% same days, same total R; re-run identical. It found and fixed a real bug: on US half-days the bot used to hold the position overnight. Fixed in v1.23, which needs `early_close_2026_27.csv` in `MQL5\Files`. |
| **Spread** | Are real US100 spreads close to what the model charges (~1.9 points)? | ✅ **Close enough** (third-party source): FundingPips 2.4, Hola 2.3, Finotive 2.0 points. Slightly above the model, but well inside the 2x-cost stress test. WSFunded, FunderPro and Funded Squad are not listed anywhere readable. |
| **Real tick fills** | Do profits survive real tick-by-tick fills? | ✅ **Survives.** Six of 7 CFD accounts keep 71-87% (robust). FundingPips keeps 58% (fill-sensitive: start small). The cost is the spread plus rare stop gaps. Re-run identical. |

Earlier checks already passed:
- no bug in the CFD figures (CFDAUDIT);
- real US100 CFD prices 2012-26 behave like NQ (CFDVERIFY);
- walk-forward settings (CFDWF);
- a daily forward paper log that matches the backtest 21 of 21 times (`scripts/forward_cfd.py`).

---

## 3. Waiting on Jx (only he can do these)

1. **Choose the first firm.**
   - Verified options: FundingPips Flex (least cash) or Finotive 1-Phase. Finotive is 65% off until 23 Dec. Before
     buying Finotive, read its Notional Volume Strike and Floating Drawdown Strike rules.
   - Hola is demoted (commission), so skip it.
2. **Decide how the PC runs the bot.** It must be on from about 22:20 to 05:00 Malaysia time on US trading days (one hour earlier
   during US summer time).
   Options:
   - a wake/sleep schedule on his own PC;
   - a cheap always-on box;
   - a VPS, only at firms that allow one. FunderPro allows a VPS. FundingPips, Funded Squad and Goat ban VPS and VPN.
3. **Set up the bot:** follow [`CFD_EA_SETUP.md`](2_BOT_SETUP.md), which has per-firm settings and the early-close
   file.

---

## 4. Futures side (Z and W)

- **Z** (the friend's strategy, $1,300 risk) passes at Lucid Flex, Elevate X, TTP and Topstep. The figures are in
  section 1.
  - Lucid is the best of these, at $5.8K/yr per account, with up to 5 accounts.
  - Z's edge exists only after 2021; there is no edge in 2010-15. The forward log (`data/forward/`) is the guard.
- **W** (Jx's setting) was withdrawn on 7 Dec. The fill-bar check with real NQ trades put it at the low end. No better
  setting was found after that.
- **Live tooling for futures:** `bridge/` (CrossTrade / NinjaTrader).
  - Guides: [`HANDOFF_GO_LIVE_CROSSTRADE.md`](../docs/HANDOFF_GO_LIVE_CROSSTRADE.md) and [`GO_LIVE.md`](../docs/GO_LIVE.md).
  - `bridge/poslink.py` stops Z from ever trading opposite a CFD position.

---

## 5. Non-prop (parked since 7 Dec at Jx's request)

| Idea | Status |
|---|---|
| UniswapX quoter (#820) | HOLD: the profit relied on one quote source. |
| Wick bids (#522) | Forward paper test runs to 26 Jan 2027: 0 fills so far, no money. |
| Liquidation bot (#100) | Shadow test only, verdict scheduled 19 Dec. A new bot was estimated at about $0-600/month. |

The lesson: open-market edges pay 5-15%/yr. More than that appears only where someone else pays, as with prop firms.
Details: [`WHAT_FAILED.md`](4_WHAT_FAILED.md).

---

## 6. Where the detail lives

| Need | File |
|---|---|
| Every figure plus the command that makes it | [`FIGURES_LEDGER.md`](../docs/FIGURES_LEDGER.md); raw output in `docs/jx_runs/` |
| Every idea ever tested (one row each) | [`CANDIDATES.md`](../docs/CANDIDATES.md) |
| Day-by-day log (prop) | [`NOTES_JX.md`](../docs/NOTES_JX.md), newest at the bottom |
| Day-by-day log (non-prop) | [`NOTES_NONPROP.md`](../docs/NOTES_NONPROP.md) |
| Firm rules, checked against official pages | `backtest/rules_register.py` (`uv run python -m scripts.rule_gate`) |
| The test rules this repo follows | [`../CLAUDE.md`](../CLAUDE.md) |
