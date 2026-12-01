# PREREG #835 (2026-12-01): #829's five streams on LucidDaily at its best shape (1.5R)

**Why.**
- #829 fills Lucid's 5-account household cap with LucidFlex.
- If the cap counts per product (an open question to Lucid support), LucidDaily could hold 5 more accounts.
- #826 found LucidDaily pays zero-edge trades best at 1.5R ($3.0K/yr per account at about 200 trades a year).

**Streams.** NQ ASIA 30m, NQ LONDON 30m, NQ NY 15m, ES NY 15m, ES LONDON 30m.
- Exactly #829's sessions, ranges and filters. Only the target changes, to 1.5R (from #826, not from any result).
- Anti-hedge across the 5.

**Product.** LucidDaily $85.40 (`LD` model: 50% evaluation consistency, as modelled since prop search 3).

**PASS (#835), 2021-01..2026-10** — all of:
1. net ≥ $8,000/yr;
2. HOLDOUT > 0;
3. cash ≤ $10,000;
4. coin-flip portfolio median > 0 on VALIDATE;
5. replay gate: the targets change, so 2 days per stream are spot-checked with the #828 replay (≥ 98%).

**Also reported:** the combined 10-account figure (#829 on LucidFlex + #835 on LucidDaily), as information. Both stream
sets trade at the same times in the same direction, so the anti-hedge filter does not apply between them. The two accounts
running a stream hold the same position.

```
uv run python -m scripts.luciddaily_835_20261201 | tee docs/jx_runs/luciddaily_835_20261201.txt
```
