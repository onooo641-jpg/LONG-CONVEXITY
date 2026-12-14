# PREREG ROTATEZ2 (2026-12-14): other ways to route Z's trades across 5 LucidFlex 50K accounts

**Question (Jx, 2026-12-14).** ROTATEZ tested strict round-robin and it failed. Jx was told rotation has a mathematical
advantage and asked for other rotation variants. Does any routing rule beat 5 copies (every trade on all 5), either in
$/yr or in $/yr per $ of cash?

**Rules gate.** As ROTATEZ: "LucidFlex 50K (friend's strategy)", 0 unknown. Every variant trades the same side of the
same signal on every account that takes it, so there is no hedging across accounts (banned, 11404734). Inactivity
(30 days, 11404632) is measured for every variant. Lucid's limits are 5 funded per household and 10 evaluations.

**Data and model.** As ROTATEZ and SCALEZ: the ZLEVERS R1300 book, recost "A", the DLL on open loss, FX, one CrossTrade
subscription, `L.plan(streams, False, True, True)`, and the worse of on-time and 1-minute-late entries. Windows:
SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10 (headline). All accounts start on the first day of the
window. Book overlaps checked: no Z trade opens before the previous one has closed (HOLDOUT, on time).

**Variants.** Fills are indexed j = 0, 1, … in entry order within the window; there are 5 accounts.
- `copies`: every fill on all 5 accounts (baseline, must equal SCALEZ n = 5).
- `RR1`: fill j goes to account j mod 5 (must equal ROTATEZ).
- `RR2`, `RR3`, `RR4`: fill j goes to m accounts, {j, j+1, …, j+m−1} mod 5, for m = 2, 3, 4.
- `LOSS`: stay on the current account after a win and move to the next account after a loss.
  Win means net_pnl > 0; a scratch counts as a loss.
- `WIN`: move to the next account after a win and stay after a loss.
- `DAY`: one account per trading day. The first fill on a new trading date moves to the next account; later fills that
  day stay on it.
- `LEAD`: send the fill to the account with the highest P&L since its last event, using closed trades only. Events are
  pass, bust, payout, funded bust and the 5th payout. This keeps trading the account closest to its next target.
- `LAG`: send the fill to the account with the lowest P&L since its last event, which spreads progress evenly.
- Ties in `LEAD` and `LAG` go to the lowest account number.

**When each input is known.**
- Account choice uses only fills that closed before the new fill's entry time:
  - outcomes for `LOSS` and `WIN`;
  - per-account P&L and events for `LEAD` and `LAG`, from `L.chain` run on that account's closed trades only;
  - the trading date for `DAY`.
- The move-to-live trigger is applied afterwards by `L.plan`, as in every multi-account figure. Routing does not
  look at it.
- An unfilled order does not change the routing.
- Exits, busts and payouts are decided day by day by `L.plan`. Nothing is chosen by a later outcome.

**Report.** Per variant:
- $/yr per window, worst cash 2016–26 and HOLDOUT $/yr per $ of cash;
- payouts per year (HOLDOUT);
- for single-account variants, the longest gap between one account's trades (count > 18 days, where the bot alerts
  and Jx places a hand trade; and > 30 days).

**Decision rule.** Nine variants are tested, so a win must hold in two windows.
- A variant **beats copies** only if both its HOLDOUT and its VALIDATE $/yr are ≥ copies'.
- A variant is **better per dollar** only if both of these hold:
  - its HOLDOUT $/yr per $ of cash is > copies' ratio;
  - it beats SCALEZ at equal cash, n = floor(cash ÷ $2,402) copies, in HOLDOUT and in at least one other window.
- A variant with any account-window gap > 30 days must be run with the bot's hand trade. That costs about $1–5 and is
  noted, not priced.
- Otherwise: keep copies.

**Validity.** `copies` must equal SCALEZ n = 5 ($8,979 / $17,257 / $31,321, cash $12,012) and `RR1` must equal ROTATEZ
($−134 / $2,058 / $3,674, cash $4,004); otherwise the run is void. Re-run once; the output must be identical.
