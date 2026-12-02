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
