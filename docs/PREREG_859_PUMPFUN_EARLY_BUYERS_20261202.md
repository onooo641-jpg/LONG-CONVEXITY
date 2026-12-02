# PREREG #859 (2026-12-02): do Pump.fun early buyers make money? (measurement only, no money)

**Asked by Jx** ("do the data check anyway"), after seeing people claim $1K a day from memecoins.
- Search gate note: G3 (a named payer) fails by construction: the payer is other traders, a near zero-sum game.
- This is a measurement to settle whether a fast, filtered, disciplined bot could still win. It is not a trading test.

**Data (probe 2026-12-02, `data/public/pump_probe.json.gz`).**
- Pump.fun's public API gives only about 1–2 days of coins and no per-coin trades (400/404).
- Source: **Dune** decoded Pump.fun tables (create and trade events: wallet, slot, time, SOL, tokens, buy/sell), via its
  API with Jx's free key (requested through the secure credential form; never written to the repo).
- Window: coins created 2026-09-01 to 2026-11-30 (3 months), all coins or a uniform random sample of ≥ 20,000.

**Questions and exact measures.**
1. **Share of wallets that profit:** realised SOL P&L per wallet over the window (sells − buys − fees), counting only
   tokens fully sold. Report % positive, the median, and the top 1% share of total profit.
2. **Early buyers:** for buys in the creation slot, in the first 10 s and in the first 60 s, a mechanical exit:
   - +100% take-profit;
   - −50% stop;
   - or 30 minutes, whichever comes first, at the next trade's price.
   Report mean and median net P&L per trade, and % positive.
3. **Trap filter, all inputs known at entry.** Skip the coin if any of:
   - the creator's initial buy is > 10% of supply;
   - ≥ 3 other wallets bought in the creation slot ("bundled");
   - the creator has created > 5 coins in the prior 7 days.
   Re-measure question 2 on the coins that pass.

**Costs.**
- Pump.fun's trade fee as stated on its own pages (read before the run; recorded with source).
- A Jito tip of 0.001 SOL per transaction (entry and exit) and a priority fee of 0.0005 SOL per transaction.
- Price impact as recorded in the trade itself; the bot's own impact at 0.1 SOL size is added from the bonding-curve
  formula.

**Knowable at decision.**
- Entry bucket: from the creation event (known in real time).
- Filters: creator buy size, same-slot buyers, creator history before the coin, all known in the creation slot.
- Exits: decided on later trades only.
- No selection by outcome: coins are taken by creation time, not by whether they graduated.

**Pass (to step 2: paper bot) — all of**, for the filtered early-entry rule in one pre-chosen bucket (first 10 s):
1. mean net P&L per trade > 0 after costs;
2. positive in each of the 3 months separately;
3. ≥ 500 qualifying trades per month;
4. at 0.1 SOL per trade, net ≥ $1,000/yr (ROI arithmetic).

Anything else is reported as information.

```
uv run python -m scripts.pumpfun_859_20261202 | tee docs/jx_runs/pumpfun_859_20261202.txt
```

## Addendum A (2026-12-02, before any data): Stage 1 pilot from the blockchain (Dune key declined)
- **Data:** Solana public RPC (api.mainnet-beta.solana.com, allowed by this environment).
  - `getSignaturesForAddress(mint)` + `getTransaction` per coin. Trades parsed from the signer's SOL change and token
    balance change; the first transaction is the coin's creation.
  - Coins sampled forward: every 2 hours the 100 newest coins from Pump.fun's public coin list (fields: mint, created
    time, creator). Each coin is read once it is ≥ 24 h old.
  - Coins are taken by creation time only, never by outcome.
- **Sample:** the first 600 sampled coins with complete trade histories. Expect about 3–5 days of collection.
- **Stage 1 is KILL-ONLY** (CLAUDE.md staged tests). KILL the idea if, for the filtered first-10-s rule:
  - mean net P&L per trade ≤ −10% with a 95% bootstrap upper bound < 0; or
  - fewer than 2% of filtered trades ever reach +100%.
  It can never pass at Stage 1. A pass needs the full 3-month test (main rule above), which needs Dune or a long
  forward collection.
- Question 1 (share of wallets that profit) is reported descriptively on the same sample.
- Pump.fun's fee is read from its own pages before the run and recorded with the source.

## Addendum B (2026-12-02 06:45 UTC, before any trade data is read): switch the trade source to GeckoTerminal
- **Why:** the public RPC managed ~1 transaction/s; one 284-transaction coin timed out at 300 s, so 600 coins would take weeks.
  GeckoTerminal's public pool-trades endpoint (`/networks/solana/pools/{bonding_curve}/trades`) returns up to 300 trades
  per coin with wallet, side, token and SOL amounts and block time (probe: `data/public/pump_gt_probe.json.gz`).
- **Collector:** `tools/pumpfun/collect.py loop`, run by `.github/workflows/pumpfun_collect.yml` in 5.5-hour GitHub jobs.
  - Every 10 minutes: the 100 newest coins from Pump.fun's coin list (mint, created time, creator, bonding curve).
  - Each coin is read once, when it is ≥ 40 minutes old (entries ≤ 60 s + 30-min time stop fit inside). 6 s between
    requests, 60 s pause on HTTP 429. Order: oldest ready coin first. Coins are taken by creation time only.
- **Busy coins (300 trades returned = truncated):** the first 40 minutes are re-read from the chain
  (`collect.py rpc_early`) and that record replaces the GeckoTerminal one. If a busy coin cannot be read from the chain,
  it is **kept in the denominator** and reported as missing; the kill test is run twice, once dropping it and once
  scoring every missing busy coin's trades as the best case (+100% exit), so missing data cannot hide a kill or fake one.
- **Coin-level failures** (endpoint error after 4 tries) are counted and reported; if > 10% of sampled coins fail,
  Stage 1 is reported as inconclusive, not as a kill.
- **Change to Addendum A:** read at ≥ 40 min instead of ≥ 24 h. Nothing else changes: same entry buckets, exits, filters,
  costs and kill thresholds.
- **Fix before data (2026-12-02 06:41 UTC, epoch 1796193681):** the first collector run listed coins with Pump.fun's
  `complete=false` filter, which hides coins that already graduated: selection by outcome. That run was cancelled and the
  filter removed. **Only coins with `sampled_at` ≥ 1796193681 are analysed.**

## Addendum C (2026-12-02, before any trade data is read): fee source and exact scoring
**Fee (verified on chain).** Live Pump.fun `TradeEvent`s decoded from public RPC on 2026-12-02: `fee_basis_points` 95
(protocol) + `creator_fee_basis_points` 30 = **1.25% per side** on low-cap coins. Matches third-party guides.
Pump.fun's docs (`pump-fun/pump-public-docs`, `docs/BLOCK0_TAX.md`) add a **"block 0 tax"**, live since 27 Nov. It is an
extra protocol fee on creation-slot trades by anyone but the creator. The rate is **0 today**, "we will announce before it
is turned on". That is a stated platform risk for creation-slot sniping and is reported with the result. The 1.25% is
charged on top of GeckoTerminal's SOL amounts (conservative if GeckoTerminal already nets it). A fee-0 line is reported
for sensitivity only.

**Scoring, one bot trade of 0.1 SOL per coin per bucket.**
- **Times:**
  - t0 = Pump.fun `created_timestamp`.
  - Creation slot = the block of the earliest trade, if that trade is ≤ 2 s after t0; otherwise the coin is flagged.
  - Price of a trade = its SOL ÷ its tokens.
- **Entry price:**
  - **10 s bucket:** the volume-weighted price of non-creator buys after the creation slot and at or before t0 + 10 s.
    If there are none, the price of the last trade at or before t0 + 10 s. Entry time = t0 + 10 s.
  - **60 s bucket:** the same with t0 + 60 s, using buys after the creation slot.
  - **Creation-slot bucket:** the volume-weighted price of non-creator buys in the creation slot. If none, the
    creator's buy price.
  - **Own impact** (constant-product virtual reserves, k = 30 SOL × 1.073 B tokens): 0.1 ÷ √(price × k), added on entry
    and on exit.
- **Exit:** walk the trades after entry time.
  - The first trade with price ≥ 2 × entry (TP), price ≤ 0.5 × entry (stop), or time ≥ entry + 30 min triggers the exit.
  - The fill is the price of the next trade after the trigger (the trigger's own price if none follows).
  - If no trigger is hit, the position is marked at the last trade.
- **Net per trade:**
  - tokens = 0.1 × (1 − 1.25%) ÷ (entry × (1 + impact));
  - proceeds = tokens × exit × (1 − impact) × (1 − 1.25%);
  - net = proceeds − 0.1 − 2 × 0.0015 SOL (Jito 0.001 + priority 0.0005 per transaction).
  - Return = net ÷ 0.1.
- **Filters (all inputs in or before the creation slot; used for the 10 s and 60 s buckets):**
  - creator's creation-slot tokens ÷ 1 B > 10%;
  - ≥ 3 distinct non-creator wallets buying in the creation slot;
  - creator has > 5 earlier coins with t0 in the prior 7 days **within our sample**. Our sample sees only part of all
    coins, so this filter is under-detected; this is stated.
  - For the creation-slot bucket the filters are not knowable at entry, so it is reported unfiltered only.
- **Kill tests (filtered 10 s bucket):**
  - mean return ≤ −10% with a 2,000-resample bootstrap (seed 1, over coins) 95% upper bound < 0; or
  - TP hit rate < 2%.
- **Busy coins** (GeckoTerminal returned 300 trades): use the `rpc_early` record if present. From the chain, buy SOL =
  −(signer SOL change) − transaction fee, tokens = token change. Otherwise apply Addendum B's two-way handling.
- **Information only:**
  - Q1 wallet P&L inside the 40-min windows: wallets that sold ≥ 99% of what they bought in a coin. Report share
    positive, median, top-1% share.
  - P&L of the most active early wallets (≥ 20 buys within 10 s of creation): do existing sniper bots win?

## Addendum D (2026-12-02, before any trade data is read): a non-kill result is treated as a bug until these pass
If any bucket is not killed, before it is reported as anything but "under audit":
1. Ten random positive trades are recomputed by hand from the raw GeckoTerminal records (entry VWAP, trigger, next-trade fill).
2. For 20 coins, GeckoTerminal SOL/token amounts are compared with the on-chain `TradeEvent`s (sol_amount, token_amount,
   fee). If GeckoTerminal already excludes the fee, the fee is still charged; if it reports gross, nothing changes.
3. Coins with no exit trigger are confirmed marked at their last trade, and no coin with a read record is dropped.
4. Every truncated coin is confirmed either re-read from the chain or handled by Addendum B's two-way rule.
5. The mean is recomputed without the top 1% of trades; a result that turns negative is reported as lottery-driven.

## Addendum E (2026-12-02 07:36 UTC, before any scoring): two reads per coin (collector v2)
- **Why:** the first 10 reads showed 2 of 10 coins at GeckoTerminal's 300-trade cap. Sampling 100 coins every 10 minutes
  outran the read rate (≈ 600 reads/hour), so coins would be read later and more would be capped. The chain read of a
  capped coin takes ≈ 8 minutes (≈ 3 transactions/s on the public node).
- **v2 rule:**
  - every 10 minutes, the **30 newest coins** are sampled (marked `"v": 2`);
  - each coin is read at **≥ 10 minutes old** and, unless that read already hit 300 trades, again at **≥ 40 minutes old**;
  - the two reads are unioned by transaction.
  - A coin is complete if the 10-minute read is under the cap and the 40-minute read reaches back to (strictly before)
    the last second of the 10-minute read. Otherwise it goes to the chain read (Addendum B rule unchanged).
- **Chain read now decodes Pump.fun's own `TradeEvent`s** (exact SOL before fee, tokens, wallet) instead of balance
  changes. On 3 trades checked, GeckoTerminal's amounts equal the event amounts exactly, so GeckoTerminal reports SOL
  before the fee, and the 1.25% charge on top is not double-counted (part of Addendum D check 2).
  Version-1 transactions are now requested (they were silently skipped before).
- Coins already read once at ≥ 40 minutes under the earlier rule (`sampled_at` ≥ 1796193681) stay in the sample.
- Selection is still by creation time only; nothing else changes (entries, exits, filters, costs, kill thresholds).
- v2 start epoch: 1796196980.

## Addendum F (2026-12-02, before any scoring): SOL-quoted coins only
- **Found in the first reads:** about 6% of new coins (5 of 80) are not quoted in SOL. Pump.fun's `create_v2` lets a coin be
  paired with another token: seen were USDC (`EPjFWd…`) and other mints (`Xsv9hR…`, `XsoCS1…`, `SPCXxc…`, `Ai8AhT…`).
  For those coins, GeckoTerminal's "SOL" side is that token, and the on-chain `TradeEvent` SOL field is 0.
- **Rule:** the test covers **coins whose trades are all quoted in wrapped SOL**. The quote token is fixed at creation and
  known at entry, so this is not selection by outcome. Other coins are counted and reported as excluded.
- **Bug check (Addendum D item 2) so far:**
  - SOL-quoted trades: GeckoTerminal amounts equal the event amounts exactly (3 of 3).
  - The busy coin read from the chain was non-SOL-quoted: token amounts matched GeckoTerminal; its quote amount is not
    in the SOL field. It is excluded by this rule.
  - The 20-coin check is repeated on SOL-quoted coins when the data is scored.

## Addendum G (2026-12-02 12:35 UTC, before any scoring): run Stage 1 on the coins complete now
- Jx asked for a faster answer. Stage 1 is run on **every coin complete at this commit** instead of waiting for 600.
  That is about 300 v2 coins plus about 150 earlier reads. Busy coins without a chain read are handled by Addendum B's
  two-way rule.
- Kill thresholds, rules and the bug checks (Addendum D) are unchanged. A smaller sample makes the bootstrap bound
  wider, so a KILL needs a clearer result, not a weaker one.

## Stage 1 result and decision (2026-12-02; `docs/jx_runs/pumpfun_859_20261202.txt`, `pumpfun_859_audit.txt`)
- **Sample:** coins created 07:35–09:08 UTC on 2 Dec (one 90-minute window). 142 filtered first-10-s trades.
- **Filtered first-10-s rule:** mean **+0.0%** (95% −10.0% to +11.2%), median −6.4%, 27% positive, TP hit 16.2%.
  - Unfiltered: −7.9%.
  - Creation slot: −10.5% (95% −18.3% to −2.7%).
  - First 60 s: −4.3% / −9.5%.
- **Kill test:** NOT KILLED (the mean is not ≤ −10%; TP hit ≥ 2%).
- **Bug checks (Addendum D):**
  - 10 positive trades recompute exactly.
  - The 21 zero-trade coins scored flat → −0.7%.
  - Without the top trade (+314%) → −2.2%.
  - 17 busy coins unread: scored at best case → +9.9%; dropped → 0.0%.
- **Decision (Jx, 2026-12-02: "memecoins doesn't look like the way"):** **DROPPED, not passed.**
  - There is no evidence of an edge. At best it breaks even, driven by rare pumps, against faster bots, with a
    stated platform risk (the block 0 tax).
  - A full 3-month Stage 2 is not worth its cost.
  - Collectors stopped and their schedules removed. Data kept in `data/pumpfun/`.
