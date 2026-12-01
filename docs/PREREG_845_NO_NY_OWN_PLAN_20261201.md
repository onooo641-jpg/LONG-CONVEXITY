# PREREG #845 (2026-12-01): an own-stream Lucid plan that never holds the opposite of the friend's strategy

**Why.**
- Lucid's hedging page (11404734) bans opposite positions "between different users' accounts" and "between different firms".
- Topstep bans trading "the same or opposite strategy simultaneously" with other people.
- Measured on 2021–26 (`docs/jx_runs/overlap_845_20261201.txt`): #829's NY streams are opposite a friend's trade 38% (NQ NY)
  and 31% (ES NY) of the time, nearly always with Jx's stream in first. ASIA and LONDON streams: 0%, because the friend's
  model trades only 09:30–15:30 New York.
- The overlaps are not coordinated, but a reviewer looking at linked people could read them as cross-account hedging.
- A plan without NY streams removes the question.

**Options (5 LucidFlex 50K accounts, #843 move-live model with #842 ladder, anti-hedge across all accounts):**
- **A (3 accounts):** NQ ASIA 30, NQ LONDON 30, ES LONDON 30 (the existing non-NY streams).
- **B (5, copies):** A + a second account on NQ LONDON 30 + a second account on NQ ASIA 30 (same trades, same direction).
- **C (5, other lengths):** A + NQ LONDON 15 + NQ ASIA 60.

**Selection:** between B and C by SEARCH (2016–20) $/yr, touch fills.

**PASS (the compliance-safe plan is usable)** — all of:
1. JUDGED 2021–26 ≥ $9,000/yr (touch);
2. HOLDOUT ≥ $7,000/yr;
3. cash ≤ $10,000;
4. any configuration not yet replay-gated (NQ LONDON 15, NQ ASIA 60) passes the replay gate (≥ 98% of 60 days identical)
   before the PASS stands.

Reported as information: through fills, the cost against #829 P5 under the same model ($13,259 touch / $12,237 through),
and A alone.

```
uv run python -m scripts.no_ny_845_20261201 | tee docs/jx_runs/no_ny_845_20261201.txt
```
