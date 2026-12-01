# PREREG #837 (2026-12-01): #829's five streams on The Trading Pit Futures Prime 50K

**Why.**
- TTP allows bots and copying between a trader's own accounts. It bans only shared or mirrored trading between different
  people (official pages, prop search 4 addendum), so Jx's own streams are allowed.
- Up to 5 accounts are tolerated ("more than 5 … can lead to upgrades being denied").
- The model (`TTP_PRIME50`, radar addendum 10): $99, 40% evaluation consistency, 30-day evaluation limit, payout 50% up to
  $2,500, 80% split.
- **Caveat:** The Trading Pit is on the Securities Commission Malaysia Investor Alert List (since 2025-12-06). That is a
  regulatory warning, not a ban; it is Jx's call.

**Streams.** #829's five at 1.25R, anti-hedged.

**Readings.** Whether TTP's drawdown counts open P&L is inferred, not stated. The judged reading is real-time; EOD-only is
reported.

**PASS (#837), real-time**, 2021-01..2026-10 — all of:
1. net ≥ $8,000/yr;
2. HOLDOUT > 0;
3. cash ≤ $10,000;
4. VALIDATE coin-flip portfolio median > 0.

```
uv run python -m scripts.ttp_837_20261201 | tee docs/jx_runs/ttp_837_20261201.txt
```

## Result (2026-12-01; `docs/jx_runs/ttp_837_20261201.txt`): FAIL as judged; passes if TTP's drawdown is end-of-day only
| Reading | 2021–26 $/yr | Cash on hand | Holdout $/yr | VALIDATE coin flip $/yr | Checks |
|---|---|---|---|---|---|
| **real-time (judged)** | $4,176 | $9,993 | $2,840 | $3,247 | fail (< $8K) |
| EOD-only | $12,104 | $4,708 | $14,146 | $8,601 | pass |

- **Jx action:** ask TTP support whether the Futures Prime drawdown is checked on open P&L intraday (support question 11).
  - If end-of-day only, re-register at the confirmed rule.
  - It would add up to 5 accounts, subject to Jx's view of the SC Investor Alert List entry.
