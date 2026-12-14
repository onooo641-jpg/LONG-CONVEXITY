# PREREG ROTATEZ (2026-12-14): Z on 5 LucidFlex 50K accounts, trades rotated across the accounts

**Question (Jx, 2026-12-14).** Instead of 5 accounts all taking every Z trade (copies, SCALEZ), give trade 1 to account 1,
trade 2 to account 2, …, trade 6 back to account 1, and take payouts per account. Profit, cash and payout count compared
with 5 copies and with 1 account.

**Rules gate.** Entry "LucidFlex 50K (friend's strategy)", 0 unknown (`uv run python -m scripts.rule_gate`). Rotation
puts each trade on one account only, so it is a lighter use than the copier Lucid permits ("trade copiers are
permitted", 11404728). No opposite positions across accounts: every account trades the same side of the same signal.
Limits as SCALEZ: 5 funded per household, 10 evaluations. Inactivity: Lucid deletes an account after 30 calendar days
with no trade (11404632). Rotation spreads each account's trades out, so this is measured (below).

**Data and model.** Same as SCALEZ: the ZLEVERS R1300 book (Z, $1,300 risk, Lucid DLL on open loss, recost "A",
FX, one CrossTrade subscription $588/yr), `L.plan(..., reserve=False, trigger=True, live_income=True)`, worse of
on-time and 1-minute-late entries, windows SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10 (headline).

**Exact rule (rotation).** Within each window, sort the capped book by `entry_ts`. Fill j (0-based) goes to account
j mod 5. Each account's trades form its own stream; `L.plan([s0, s1, s2, s3, s4], False, True, True)` runs the
evaluation / funded / payout / bust / re-buy cycle per account, and the move-to-live trigger as in every multi-account
figure. All accounts start on the first day of the window.

**When each input is known.** Account choice for a trade: from the count of earlier fills only, known when the order
is sent. An unfilled order does not use a turn: the next signal goes to the same account. Since Z sends at most one
order at a time, the bot knows whether the last order filled before sending the next one. Exits, busts and payouts are
decided by `L.plan` day by day, as in SCALEZ. Nothing is chosen by a later outcome.

**Inactivity.** For each window, account and late flag: the longest calendar gap between the account's consecutive
entries, including from the window start to its first entry. Count gaps > 18 days (the bot's alert, where Jx places one
micro trade by hand) and > 30 days (account deleted if nothing is done). They are reported, not priced: the hand trade
costs about $1–5.

**Comparison in the same run.** n = 5 copies and n = 1 must reproduce SCALEZ (n=1 $1,325 / $2,981 / $5,794, cash
$2,402; n=5 $8,979 / $17,257 / $31,321, cash $12,012); otherwise the run is void.

**Report.** Per variant (1 account, 5 copies, 5 rotated): $/yr per window, worst cash 2016–26, HOLDOUT $/yr per $ of
cash, payouts per year (HOLDOUT), and the inactivity counts for rotated.

**Decision rule.**
- Rotation is recommended over 5 copies only if its HOLDOUT $/yr is ≥ 5 copies' HOLDOUT $/yr.
- Otherwise, compare it with copies at equal cash, n = floor(rotated cash ÷ $2,402) copies, using the SCALEZ row for
  that n.
- Rotation is "better per dollar" only if it beats that row in HOLDOUT $/yr and in at least one of the other two
  windows.

Re-run once; the output must be identical.
