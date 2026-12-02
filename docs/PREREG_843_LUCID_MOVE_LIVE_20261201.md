# PREREG #843 (2026-12-01): Lucid's move-to-live event, modelled for the 5-account plans

**Found (Lucid's own page, "New Live Structure", support.lucidtrading.com 16558826, captured in
`data/public/help_sitemaps.json.gz`):**
- Traders enter the live review pool after the final payout (Payout 5) on a Flex plan, after "a significant amount of
  capital lifetime", or at the risk team's discretion.
- "All eligible funded prop accounts (with at least one payout) are moved when a trader transitions to live."
- "All simulated prop accounts are closed when a trader is moved live, or opts out of trading live via cash-out ... If you
  are not comfortable with evaluations being closed, do not keep evaluations in reserve."
- "If one household member is trading live, others may not trade simulated accounts."
- Live accounts:
  - start at $0 with a $2,000 end-of-day drawdown (50K) and no daily loss limit;
  - the drawdown locks at +$100 once profit reaches $2,000, or at the first payout;
  - daily payouts;
  - live scaling plan: 20 / 30 / 40 micros below $2,000 / $4,000 / above.
- "Traders who have been moved live may return to purchase a new evaluation after blowing a live account. Standard
  cooldown period: 2 weeks."

**The model so far** ends one account at its 5th payout and buys a new evaluation for that slot only (`max_payouts_per_xfa=5`).
It ignores that the event closes every other account, reserves included.

**Rule modelled (judged, variant A):**
1. The five slots (#829's streams, one per slot) run evaluation → funded → evaluation... as before (#839b pieces, with
   #842's funded scaling plan).
2. **Trigger T:** the first 5th payout on any funded account (Lucid's discretionary triggers are not modelled; the figures
   are therefore an upper bound on how late the event comes).
3. **At T:**
   - every funded account with ≥ 1 payout by T becomes a live account on its own stream;
   - every other account (evaluations, reserves, funded with no payout) is closed;
   - fees already paid are lost, with no refund (conservative: Lucid refunds an unpaid funded account's evaluation fee if
     ≥ 50% of its drawdown remains).
4. **Each live account** runs its stream from T under the live rules: instant funded, $2,000 EOD drawdown, locking at
   +$100 once profit reaches $2,000, no DLL, live scaling ladder, 90/10 split. Payouts take 50% of profit once locked, no
   cap, minimum $500 (conservative: Lucid says daily payouts and states no cap). It ends at its first bust. The live bonus is
   not counted.
5. **Restart:** sim trading resumes 14 days after the last live account ends. If a live account never ends before the data
   ends, there is no restart (it keeps earning).

**Variant B (information):** live accounts are closed at T (no live income) and sim restarts at T + 14 days, as if Jx
declined live. The cash-out amount ("50% of a trader's live starting balance") is unclear and counted as $0.

**Validation:** the same simulator with the trigger switched off must reproduce #839b's piece chains (`reserve_839`
pieces, with #842's ladder) exactly.

**Reported, for the 5-account plan without and with reserves (touch and through fills), JUDGED 2021–26 and HOLDOUT:**
- $/yr, cash on hand;
- number of move-live events and days paused.

**Rule:**
- Any headline (#829 P5 $/yr; #839b $/yr) that falls more than 5% is superseded by the #843 figure.
- #829 is re-judged on its own bar 4 (cash ≤ $10,000) and on whether P5 still beats #828's three accounts by ≥ $2,000/yr.
- #839b is re-judged on its bars: ≥ 1.2 × no reserve, holdout > no reserve, cash ≤ $10,000; both sides use #843's model.

```
uv run python -m scripts.lucid_live_843_20261201 | tee docs/jx_runs/lucid_live_843_20261201.txt
```

## Addendum A (2026-12-01, before running it): Plan E's Lucid half
- Same model (variants A and B, #842 scaling plan) for the friend's strategy on 5 LucidFlex 50K accounts (5 copies of the
  same trades, one per slot), JUDGED and HOLDOUT, no reserves.
- Reported against the "before" figure (no event, with the #842 ladder) and the old Lucid share of Plan E (5 × friend,
  ledger OS2: $29,282/yr).
- Information for the plan tables: a fall of more than 5% supersedes Plan E's Lucid share.

```
uv run python -m scripts.lucid_live_843_20261201 --friend | tee docs/jx_runs/lucid_live_843_friend_20261201.txt
```

## Addendum B (2026-12-02, before running it): late entries under the corrected model
- Information: #829's five streams with entries 1 and 2 minutes late (`P.book(bars, delay=d)`, as #829's robustness
  check), under variant A (#842 ladder), touch fills, JUDGED and HOLDOUT.
- Reported against the on-time figure ($13,259 / $13,096).

```
uv run python -m scripts.lucid_live_843_20261201 --delay | tee docs/jx_runs/lucid_live_843_delay_20261202.txt
```

## Addendum C (2026-12-02, information, before running it): stop slippage stress
- #829's five streams rebuilt with `exit_slippage_ticks` 1 (default) and 3, then anti-hedge as `P.book`. Lucid's real micro
  commission (#850 A), variant A, touch fills, JUDGED and HOLDOUT.
- The 1-tick row must reproduce #850 A ($13,926).

```
uv run python -m scripts.slip_843c_20261202 | tee docs/jx_runs/slip_843c_20261202.txt
```

## Addendum D (2026-12-02, information, before running it): Lucid price sensitivity
- The Lucid figures use $80.50 and an $80 reset (Jx's checkout, November). That may have been a promo.
- Re-price the fully corrected line (#843 A, #842 ladder, #850 A commissions, touch and through) at evaluation and reset
  prices of $100 and $115.

```
uv run python -m scripts.lucid_price_843d_20261202 | tee docs/jx_runs/lucid_price_843d_20261202.txt
```
