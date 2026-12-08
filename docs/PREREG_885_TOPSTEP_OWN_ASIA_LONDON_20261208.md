# PREREG #885 (2026-12-08): Jx's own Asia/London session streams on Topstep 50K

**Why.** W cannot run at Topstep beside the friend (#884: 70% of W's trades are his). Topstep's 5 funded slots are free for
a strategy that never trades with or against the friend. The friend's bot trades New York hours only (entries to 15:30,
flat 16:00 ET). Asia and London session streams cannot coincide with his trades.

## Rules gate
`backtest/rules_register.py` entry "Topstep 50K Consistency (own Asia/London streams #885)": 0 unknown.

Risks:
- call-up;
- 30-day inactivity (gaps are printed);
- news (London streams are flat at 08:30 ET);
- stacking.

Firm model `A.FIRMS_COST["Topstep"]`:
- Consistency path;
- $2,000 EOD trailing floor checked on **open** P&L in real time;
- $49/mo, reset $49, activation $149, API $14.50/mo.

List price is the base case. The 50%-off promo (to 31 Dec 2026) is a sensitivity only.

## Candidates (fixed now)
- Session ORB (#828 code), target 1.25R, range filters as #832.
- Markets NQ, ES, YM, RTY × sessions ASIA, LONDON × range 15/30/60 min: 24 streams.
- Through entries, $900 risk (pool default).

## Selection (SEARCH 2016–20 only)
1. Each stream alone on one Topstep account.
2. Keep streams with SEARCH > 0 and rank them by SEARCH.
3. Take the top 5, at most one per (market, session) so the accounts are not near-copies.
4. `no_cross_hedge` across the 5 Topstep streams plus the 5 Lucid #829 streams (Topstep bans opposite positions across a
   user's accounts).

## Measures
- Topstep set, n = selected accounts: net $/yr for SEARCH / VALIDATE / HOLDOUT / JUDGED, max cash.
- Risk sensitivity at $600 and $1,300 (information).
- Promo-price sensitivity.
- Each selected stream's longest gap between trades (2021–26).
- Overlap with the friend's original: same direction within 5 min, and opposite while both are open. Expected 0.

## PASS (bar as #861/#878)
1. JUDGED ≥ $5,000/yr;
2. HOLDOUT ≥ $3,000/yr;
3. cash ≤ $10,000;
4. friend overlap < 1% both ways.

A pass is added to the plan only as a forward-logged variant. Selection uses SEARCH only, and VALIDATE/HOLDOUT are never
used to choose.

## When each input is known
- Signals are bar by bar.
- Selection uses SEARCH only.
- Rules and prices are fixed now.

`uv run python -m scripts.topstep_own_885_20261208 | tee docs/jx_runs/topstep_own_885_20261208.txt`. Re-run once, identical.

## Result (2026-12-08; `docs/jx_runs/topstep_own_885_20261208.txt`, re-run identical)
**FAIL.** Only 4 of 24 streams are positive in SEARCH, and only barely ($119–572/yr):
- NQ ASIA 30;
- YM ASIA 30;
- RTY ASIA 60;
- ES LONDON 30.

As a 4-account Topstep set at $900 (list price, after FX and API):

| | SEARCH | VALIDATE | HOLDOUT | JUDGED | max cash |
|---|---|---|---|---|---|
| list, $900 | $1,407 | $1,282 | **−$3,707** | **−$1,119** | $12.2K |
| list, $1,300 | $2,411 | $2,524 | −$3 | $1,315 | $9.2K |
| promo 50% off, $900 | $2,444 | $2,522 | −$2,355 | $176 | $7.5K |

- **Friend overlap: 0.0%** same and 0.0% opposite for every stream, as expected.
- **YM and RTY ASIA have gaps of 341–389 days** between trades, so Topstep's 30-day inactivity rule would close them.
- **Cause:** Topstep checks the floor on open P&L in real time, and these wide-stop streams breathe through it. Lucid's
  end-of-day floor is why the same streams work there.
