# PREREG #849 (2026-12-02): #829's five own streams on Funded Futures Network (FFN) Standard MAX 50K

**Why.**
- FFN 50K was borderline for the friend's strategy (prop search 3: coin-flip median $4,823, 76% positive), so its rules
  pay zero-edge trades.
- Malaysia is selectable at FFN's checkout (PROP_VERIFY), and directory text says bots are allowed.
- Own streams were never priced there.

**Stage 0 open items (support questions, not blocking the backtest):**
- FFN's own-page bot policy for a strategy Jx wrote;
- the maximum number of accounts;
- any activity or inactivity rule;
- a Rithmic connection through NinjaTrader (CrossTrade).

**Rule.**
- `ffn_max(50, price, 0, 100)` (scripts/prop_search3_20261126.py; FFN rules articles 2.3, 3.1, 3.2, 4.2, 5.2, 5.3):
  - end-of-day trailing drawdown judged at the session close, locking at buffer + $100;
  - consistency 40% per payout;
  - payout above the $2,000 buffer, $500 minimum, cap $1,000;
  - 80% split;
  - soft DLL $1,250, modelled as a per-trade loss cap.
- #829's book, 5 accounts, $900 trades, anti-hedge across streams; plain `recycle()` per account via `M.series`.
- JUDGED 2021–26 and HOLDOUT.

**PASS (as #841's bar), at the 50%-off price $89 with the $100 reset** — all of:
1. ≥ $5,000/yr;
2. holdout ≥ $3,000/yr;
3. cash ≤ $5,000.

Also reported, for information:
- list price $178;
- touch vs through fills;
- the same with a 1-day-in-30 activity rule (in case FFN has one).

```
uv run python -m scripts.ffn_849_20261202 | tee docs/jx_runs/ffn_849_20261202.txt
```

## Addendum A (2026-12-02, before the run): FFN's own rule articles (`data/public/propverify/*fundedfuturesnetwork*`)
**Facts from the articles:**
- Malaysia is not on FFN's restricted list (12.1).
- Sim funded accounts: at most 5 per user. One strategy may copy-trade at most 5 accounts (7.1).
- Standard MAX: **$120 activation fee** (11.1; #849 assumed $0 from a promo).
- **Inactivity (6.5):** at least 3 days with realised P&L of $5 or more (either way) in every rolling 29 days, or the
  account is cancelled automatically.
- Payout caps on a 50K: $1,000 for payouts 1–3, $1,250 from the 4th. The model keeps $1,000, which is conservative.
- **T1 news (3.3):** a funded account must be flat from 1 minute before to 1 minute after CPI, NFP, GDP (8:30 ET) and FOMC
  decisions (14:00). Otherwise it is liquidated and its profits forfeited.

**Re-run:** #849's rules plus `activation=120` and the activity rule (3 days in 29, any non-zero trade counts), at $89 and
$178, touch and through. Judged on #849's bar at $89.
- **News is a bot requirement, not modelled.** On FFN the LONDON streams must flatten by 08:28 ET, and on FOMC days the NY
  streams by 13:58. Recorded as a precondition.

```
uv run python -m scripts.ffn_849_20261202 --addendum-a | tee docs/jx_runs/ffn_849a_20261202.txt
```

## Addendum B (2026-12-02, information, before the run): today's 70% code
- The promo radar shows code NEXUS, 70% off any Standard MAX: a 50K costs $53.40. The $120 activation is waived only during
  separate "No Activation Fee" promotions (article 8.2); the reset stays $100.
- Addendum A's rules (activity rule on) at $53.40, with $120 and with $0 activation. Touch and through. Judged on #849's bar
  as information only: promos come and go.

```
uv run python -m scripts.ffn_849_20261202 --promo70 | tee docs/jx_runs/ffn_849b_20261202.txt
```
