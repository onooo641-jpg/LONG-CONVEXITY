# PREREG TRADERSLAUNCH (2026-12-09): Traders Launch Futures (standard 80%) for Z, W or the session streams

Written before any Traders Launch figure. #821 (2026-12-01) killed Traders Launch only for "no NinjaTrader/ProjectX
path". Jx (2026-12-08): firms dropped for the platform come back if another service works. Quantower (supported for
evaluation and SimFunded) runs automated C# strategies, so the bot would be ported there. Rules gate:
`backtest/rules_register.py` "Traders Launch Futures 80% 100K/200K/300K (Z, W or own streams)": 0 unknown, 4 risk
(bot permission implicit, friend's code, device/IP silent, martingale review).

## Rules (official pages, "last reviewed 2026-07-16")
| Size | Price | Target | EOD drawdown (locks at start) | Micros | Payout buffer |
|---|---|---|---|---|---|
| 100K | $159 | $2,000 | $1,000 | 20 | $1,000 |
| 200K | $299 | $4,000 | $2,000 | 40 | $2,000 |
| 300K | $599 | $6,000 | $3,000 | 60 | $3,000 |
- Evaluation: breach checked on open P&L (conservative); session profit cap 40% of target modelled as "best day ≤ 40% of
  profit to pass" (conservative: real rule closes the day at the cap); 60-day limit (extension ignored); a bust is a new
  purchase; one trade every 7 days or breach (modelled, evaluation only; a funded account is only turned off).
- Funded (after the buffer stage): floor locked at the start; payouts above +1%, no cap, no consistency, daily; 80%.
  Policy: withdraw everything above the buffer once it is ≥ $500.
- Commission $1.74 per micro round trip (official). No DLL. Max 5 accounts.
- Platform cost: Quantower licence **assumed $70/month per user** ($840/yr; not verified), no CrossTrade.

## Cells
Strategies Z, W, Session (five streams, one per account, anti-hedged); risk per trade by size: 100K $300 / $500,
200K $500 / $900, 300K $900 / $1,300 (books scaled from $1,300). 5 accounts. Corrected engine; worse of on-time and
1 min late. Choice on 2021–23 worse-of. **PASS:** 2024–26 ≥ $3,000/yr, 2021–23 ≥ $0, max cash ≤ $15,000.
Information: coin flip (1 account, 2021–23, 200 runs, seed 1); chosen cell without the 7-day rule (keep-alive trades).
Decision inputs: the engine sees only trades up to the current bar (`recycle()` replay); the payout policy uses only
the current balance.

A pass means: port the chosen strategy to Quantower and run it on Sim against the forward log before money; Z/W only
while the friend does not trade (coordination clause). Bot permission goes into the one batched question.

Command: `uv run python -m scripts.traderslaunch_20261209 | tee docs/jx_runs/traderslaunch_20261209.txt`. Re-run once,
identical.
