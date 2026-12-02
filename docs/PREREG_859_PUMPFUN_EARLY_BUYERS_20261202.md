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
