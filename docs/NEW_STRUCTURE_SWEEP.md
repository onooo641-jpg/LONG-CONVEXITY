# New-structure sweep (procedure, 2026-12-01)

**Why.** Edges tend to appear when something new launches, before competition arrives. Wick bids, points farming, funding gaps
and pre-IPO perps were all strong when new and decayed within 1–2 years. The daily radar covers DeFi pools, Merkl, Snapshot,
prop-firm pages, new protocols and new perp listings. This weekly sweep covers **new kinds of structure** that no fixed feed
catches.

**Categories, each week (last 7–10 days):**
1. new perp DEXes or exchanges, and their fee, maker-rebate or points programmes;
2. new HIP-3, pre-IPO or tokenized-stock markets;
3. new token-sale and launchpad platforms and sales. Hedgeable only if a pre-launch market exists before the commitment
   deadline.
4. new incentive programmes open to retail, with published budgets;
5. new prop-firm products and rule changes;
6. new US corporate-event patterns (tenders, cash-outs, round-ups). Tiingo delisted data is available while the key is set.
7. regulation that changes any of the above.

**Each candidate goes through `docs/SEARCH_GATE.md` G1–G7 at the desk.** Only the top 1–3 are built fully: probe → pre-register
→ scorer with tests → run → re-run → record.

**Scheduling:** a weekly scheduled task was attempted on 2026-12-01 but was blocked by the session's permission settings. Until
Jx allows it, the sweep runs when a session is asked to do it.

## Sweep log
### 2026-12-01 (first sweep)
- **Reya:** taker fee 3 bps, zero maker fee plus maker rebates (cryptobriefing; date not stated).
  - → Depends on NF40's verdict (Lighter MM, final session 2026-12-02). If passive-quoting markouts pass, add Reya to the NF40
    forward measurement.
- **PopDEX MegaPop:** a weekly prize draw ($150K seed, 40% of net fees) → **excluded** (a lottery or gambling).
- **RISEx Ignite points:** 200K points/week, weights unpublished → **G5/G6 fail** (points farming crowded out since 2025, NF46;
  not testable before TGE).
- **Token sales** (TownSquare and ALLOX on Sonar; an Octra sale dated Dec 18, year unconfirmed; Infinex INX TGE 2026)
  → NF43/NF44 weekly log; each counts only if a pre-launch market exists before commitment.
- **Anthropic IPO** (S-1 reported filed 2026-10-26; pre-IPO perps on HL, Binance and Coinbase) → #815 is closed for Jx (no IPO
  access). Recorded as context.
- **Built this week:** nothing new. The Tiingo data for #810/#814 is still downloading (paced).

### 2026-12-01 (afternoon, from official prop pages)
- **Topstep Perps (planned):** Topstep's footer says "TopstepTrader plans to offer simulated trading of perpetual futures
  contracts"; "Topstep Perps" is already in the site navigation.
  - Why it matters: coin-flip trades earn money under Topstep's rules (median $7,699 on NQ, 78% positive). So the payout comes
    from the rules, not the strategy, and a crypto-perps evaluation with the same economics could be priced the same way.
  - A 24/7 market also means more trading days per month.
  - **Trigger:** when its rules page appears, price it with `backtest/recycle.py`, using coin flips on BTC/ETH perp candles
    (Hyperliquid data already in `data/public/`) and the friend's trade sizes. Bot policy and Malaysia access are Stage 0. The
    promo watch fetches topstep.com daily, so a launch shows up there.
- **Goat Funded Futures** also lists "Perps" and "Predictions" products (60% off, code CYBERMONDAY60, on its homepage
  2026-12-01). Not usable: it bans strategies shared with another person (prop search 4).
- **Idea checked: run a simple strategy Jx writes himself at firms that ban shared strategies.** Coin flips show the payout
  comes from the rules, and an own strategy would avoid the shared-strategy bans. But those firms' rules don't pay coin flips
  (prop search 2, `docs/jx_runs/prop_search2_20261126.txt`, real-time model):
  - Tradeify Select Flex −$7,291;
  - Blueberry Ascent −$14,638;
  - Bulenox Momentum −$22,653;
  - Traders Launch 100K −$29,350.
  So an own strategy with no edge would lose there. Only Goat and Finotive were never priced. Goat bans copying "other
  people" but allows "your own automated strategies", so it could be priced if Jx ever has a strategy of his own. **Parked.**

### 2026-12-01 (evening)
- **Decibel (Aptos perp DEX):** maker rebates, liquidation rebates and a points programme (third-party).
  - → Not built. NF40 (2026-12-01) just showed passive maker quoting on zero-fee venues has no edge across days, and points
    are excluded from verdicts (NF25).
- **Prop firm changes found (third-party):**
  - MyFundedFutures suspended 20+ countries (already excluded for Malaysia).
  - Goat added a 1-step Pro plan (Goat is not open to Malaysian residents).
  - TradeDay revised its FastPass EOD terms (no automation path; parked).
  - No change found for Topstep, Lucid or DayTraders. The radar's rule-page watch covers those daily.
