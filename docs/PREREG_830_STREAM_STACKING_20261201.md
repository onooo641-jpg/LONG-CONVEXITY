# PREREG #830 (2026-12-01): two session streams per Lucid account

**Why.**
- Lucid caps a household at 5 accounts.
- #826 found the firms' payout is roughly proportional to trades per account.
- #829's 5 streams each run on their own account: NQ ASIA 30m, NQ LONDON 30m, NQ NY 15m, ES NY 15m, ES LONDON 30m.
- If each account trades **two** streams from different sessions (never at the same time), every account trades about twice
  as often. Each stream then appears on two accounts.
- What limits it: Lucid's 40% evaluation rule and the $1,200 daily cap are per day, and a day can now hold two trades.

**Fixed design (no selection).** Each stream appears exactly twice; each pair spans two sessions:

| Account | Streams |
|---|---|
| A1 | NQ ASIA + NQ LONDON |
| A2 | NQ ASIA + ES NY |
| A3 | NQ LONDON + NQ NY |
| A4 | NQ NY + ES LONDON |
| A5 | ES NY + ES LONDON |

- Each account's trades are the union of its two streams, after the anti-hedge filter across all 5 streams (as #829).
- Recycle: LucidFlex 50K DLL ON, 40% rule. The daily cap applies per trade as in all earlier runs (a conservative bound for a
  2-trade day).
- **Comparison:** P5 (#829: one stream per account).

**PASS (#830), 2021-01..2026-10** — all of:
1. stacked net/yr ≥ 1.25 × P5's;
2. stacked HOLDOUT net/yr > P5's HOLDOUT;
3. stacked cash on hand ≤ $10,000;
4. stacked coin-flip portfolio median > P5's.

The replay gate carries over: the streams' orders are unchanged.

```
uv run python -m scripts.stacking_830_20261201 | tee docs/jx_runs/stacking_830_20261201.txt
```

## Mechanical addendum (2026-12-01, before any stacked result was printed)
- `recycle()` refuses two trades on one day under an end-of-day loss limit ("cannot be walked trade by trade").
- For an EOD model (`realtime_mll=False`, as LucidFlex), what the rules see is only each day's total: the EOD loss limit, the
  40% largest-day rule, ≥ $150 winning days, and the payout share of the balance.
- **So each account's trades are merged into one row per trading day:**
  - gross and net summed;
  - the worst open loss set to the sum of the day's worst open losses (conservative; not used by EOD models);
  - exit time = the last exit.
- This is exact for the EOD rules, not an approximation.

## Result (2026-12-01; re-run identical; `docs/jx_runs/stacking_830_20261201.txt`): PASS
| 2021-01..2026-10 | $/yr | Cash on hand | HOLDOUT $/yr | Coin-flip median $/yr |
|---|---|---|---|---|
| P5, one stream per account | $14,951 | $2,885 | $14,875 | $13,006 |
| **Stacked, two streams per account** | **$24,723** | **$3,930** | **$25,855** | **$24,415** |

- **Trades a year per account:** 150–201 stacked, against 79–171 for one stream.
- **Reading:** the gain is the frequency effect #826 predicted: more trades per account under the 5-account cap. Real and coin
  flip are about equal, so it is the firm's structure. The streams' own edge stays small.
- **Modelling note:** the day merge is exact for Lucid's EOD rules. The daily cap is applied to the day's total ($1,200), as
  the DLL would.
- **Day-level check before money:** the forward log must show the two streams of an account never holding positions at the
  same time. Their sessions don't overlap, so this holds by construction.

**Robustness** (`docs/jx_runs/stacking_830_robust_20261201.txt`, re-run identical; reported):
- **Entries late:** 1 minute late $13,670/yr; 3 minutes late $13,044/yr. A large drop.
  - Live, the bot places the retest limit within seconds of the bar close, so the registered figure is the realistic case.
  - The late figure is the conservative floor. The forward log's order timing will show which applies.
- **By year:** 2016 −$585, 2017 $5,725, 2018 $16,907, 2019 $7,259, 2020 $19,150, 2021 $29,003, 2022 $25,939, 2023 $15,215,
  2024 $9,497, 2025 $49,564, 2026 $19,257. **Full 2016–26: $18,192/yr.**
- **Start-month risk:** worst dip −$4,644; 12-month net median $13,846; 5% of starts lose in year one.
- **Realistic expectation:** about $13–25K/yr from 5 Lucid accounts with about $4–5K of cash.

## CORRECTION addendum (2026-12-01): the day-merge overstated #830 (and #831)
- **The flaw:**
  - With 2–3 trades a day, Lucid's $1,200 daily loss limit (it includes open P&L) and the account's loss limit can stop the
    account **during** the day. A later trade that day then never happens.
  - The merge summed all of a day's trades and capped the total. It counted later winners after the limit would have stopped
    trading, and missed intraday breaches.
  - So the #830 and #831 figures above are optimistic and are **withdrawn as judged results**.
- **Fix (a trading rule known at decision time): stop for the day after the first losing trade.**
  - Each account's trades are taken in entry order within the trading date. All trades up to and including the first loser
    are kept; later ones are dropped.
  - Then the worst a day can lose is one stopped trade (~$900 < $1,200). No open position ever starts below −$900 on the day.
  - The intraday low of the realized balance is the day's close whenever the last trade is the loser. So the day-merge is
    exact for both the daily limit and the account limit.
- **Re-judged with the same checks:** #830 against P5 (unchanged: one trade a day per account), #831 against the corrected
  #830.

## Corrected result (2026-12-01): #830 FAIL (`docs/jx_runs/stacking_830_corrected_20261201.txt`)
- **Stacked, with stop-after-first-loss:** $10,419/yr, cash $6,394 (holdout $10,596/yr), against P5's $14,951 / $2,885.
  It fails "≥ 1.25 × P5" and "holdout > P5".
- **Robustness** (`docs/jx_runs/stacking_830_robust_corrected_20261201.txt`): 1 minute late $3,379/yr; full 2016–26
  $8,867/yr; worst start dip −$6,877.
- **The first PASS ($24.7K/yr) was an artifact of the day-merge** and is withdrawn (ledger ST830 and ST830r superseded).
- **#829's one stream per account is unaffected:** one trade a day, so no merge is involved.
