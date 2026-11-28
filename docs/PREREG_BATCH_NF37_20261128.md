# Batch NF37 (#704): bids at public liquidation clusters on Hyperliquid — Stage 0 feasibility probe, pre-registered 2026-11-28

**Idea (new):**
- Hyperliquid positions are public (`clearinghouseState` per address, including each position's `liquidationPx`).
- If large accounts can be listed, their liquidation prices form **known clusters** where forced selling will happen.
- Resting bids just below a long-liquidation cluster catch the same payer as #529 (forced selling), at levels known in advance instead
  of σ-based guesses.
- It uses public data only; no manipulation (the bids are passive).

**Stage 0 (job `ubatchnf37`):**
1. Find a free source of large HL account addresses:
   - the HL leaderboard file (`stats-data.hyperliquid.xyz/Mainnet/leaderboard`);
   - vault leader addresses (`vaultSummaries` / `vaultDetails`);
   - addresses in recent large trades (`recentTrades` users field) as a fallback.
2. For up to 500 addresses, read `clearinghouseState` and record each position's coin, size, entry, `liquidationPx` and margin.
3. Raw first replies go to `batchnf37_probe.json`.

**Gate:**
- **Feasible** if ≥ 200 addresses with open positions are readable and at least 20 coins have ≥ $1M of long notional with liquidation
  prices within 25% of the mark.
- Historical positions are not available free, so **any test is forward-only**. A feasible probe leads to a radar paper log
  pre-registered in an addendum (daily snapshot; paper bid 0.5% below the largest long-liquidation cluster within 15% of the mark,
  exit at the next daily close), compared with #529's fills on the same coins.
- If not feasible, NF37 is recorded as not testable with free data.
