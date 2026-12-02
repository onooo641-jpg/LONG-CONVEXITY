# PREREG #853 (2026-12-02, information for the next drop): Jx's own streams on Topstep's $3K Challenge

**Product (Topstep Labs page 15520357, captured 2026-11-26):**
- Two rounds, each from $0: reach +$3,000 before the static −$1,000 floor (on open P&L, as Topstep checks). Passing both
  pays a fixed $3,000 and the account closes.
- $49 per attempt; 10 micros maximum.
- Limited drops ("first come, first serve"). No limit on purchases; 5 at a time in the Payout Round.
- Zero-edge trades: per-round pass chance about 25%, so about 6% pass both and pay $3,000 for $49.
- Prop search 2 found coin flips positive for the friend's trades (85%).

**Question.** Per $49 Challenge, what do #829's streams earn, and how long does an attempt take? That tells Jx whether to
buy, and how many, at the next drop.

**Rule.**
- `challenge()` from `scripts/prop_search2_c2_20261126.py` (trades scaled to the 10-micro cap; MAE-based breach), one
  stream per Challenge, attempts in sequence.
- Each stream from #829's book. Windows JUDGED (2021–26) and HOLDOUT.
- Per stream: attempts, passes, net per attempt, trading days per attempt.
- Coin flips (200, seed 1, VALIDATE): median net per attempt.
- **Worth buying at a drop** if, pooled over the 5 streams: net per attempt > $0 in JUDGED and HOLDOUT, and the VALIDATE
  coin-flip median net per attempt > $0.
- Information, not a plan line (no continuous availability).

```
uv run python -m scripts.challenge3k_853_20261202 | tee docs/jx_runs/challenge3k_853_20261202.txt
```

## Addendum A (2026-12-02, before the run): the other Challenge sizes
- Same per-attempt test for the $1.5K Challenge ($39, target $1,500, static −$500, 2 micros, payout $1,500) and the $6K
  Challenge ($149, target $6,000, static −$2,000, 10 micros, payout $6,000). Parameters from prop search 2 Stage C2
  (Topstep Labs page).
- Same "worth buying at a drop" rule.

```
uv run python -m scripts.challenge3k_853_20261202 --sizes | tee docs/jx_runs/challenge_sizes_853_20261202.txt
```
