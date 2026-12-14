# PREREG ROTATEZ3 (2026-12-14): more multi-account variations on 5 LucidFlex 50K accounts

**Question (Jx, 2026-12-14: "other variations of the idea?").** ROTATEZ and ROTATEZ2 showed that splitting Z's trades
across accounts loses to copies. This batch keeps most accounts on every trade but makes the 5 accounts differ, so
they do not all bust together. Does any of these beat 5 copies, either in $/yr or in $/yr per $ of cash?

**Rules gate.** "LucidFlex 50K (friend's strategy)", 0 unknown.
- Lucid bans hedging across one's own accounts (11404734). Where Z and W run side by side, the anti-hedge filter
  (`marketmix.no_cross_hedge`, executable: decided at entry from positions open then) drops a trade opposite to an
  open position on another account.
- Inactivity: 30 days (11404632), measured where accounts can go idle.
- Lucid's limits are 5 funded accounts per household and 10 evaluations.

**Data and model.** As SCALEZ, ROTATEZ and ROTATEZ2: `C875._book(bars, kw, risk, late)`, recost "A", the DLL on open
loss, FX, one CrossTrade subscription, `L.plan(streams, False, True, True)`, and the worse of on-time and 1-minute-late
entries. Windows: SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10 (headline). W = `FRIEND_VARIANTS
["ltf_sweep#868W"]` at $1,300. These are strategy settings already fixed in the repo; no parameter is changed.

**Variants.**
- `copies`: Z $1,300 on all 5 accounts (baseline; must equal SCALEZ n = 5).
- `MIXRISK`: Z on all 5 at $900, $1,000, $1,100, $1,200 and $1,300, one size per account.
- `Z4W1`: Z on 4 accounts and W on 1, with the anti-hedge filter between the Z and W streams.
- `Z3W2`: Z on 3 and W on 2, with the same filter.
- `SEQ`: account 1 starts on day 1. Account k+1 starts trading on the first Z fill after account k's first evaluation
  pass (known on the pass date). All accounts trade every Z fill from their start.
- `EVALROT`: accounts in their funded or live phase take every fill. Accounts in evaluation take fills in rotation:
  each fill goes to the next evaluation account in turn.
- `FUNDROT`: the reverse. Evaluation accounts take every fill; funded and live accounts take fills in rotation.

**When each input is known.**
- Phase for `EVALROT` and `FUNDROT`, and the pass date for `SEQ`: from `L.chain` on each account's trades that closed
  before the new fill's entry. An account counts as funded after a `passed` or `payout` event and as in evaluation
  after a bust. The move-to-live trigger is applied by `L.plan` afterwards, as in every multi-account figure.
- Anti-hedge: from positions open at entry.
- Sizes and strategies: fixed in advance.
- Nothing is chosen by a later outcome.

**Report.** Per variant:
- $/yr per window, worst cash 2016–26, HOLDOUT $/yr per $ of cash, payouts per year (HOLDOUT);
- the longest gap between one account's trades, counted > 18 and > 30 days;
- the trades dropped by the anti-hedge filter.

**Decision rule.** Six variants are tested.
- A variant **beats copies** only if both its HOLDOUT and its VALIDATE $/yr are ≥ copies'.
- A variant is **better per dollar** only if both of these hold:
  - its HOLDOUT $/yr per $ of cash is > copies' ratio;
  - it beats SCALEZ at equal cash, n = floor(cash ÷ $2,402) copies, in HOLDOUT and in at least one other window.
- A gap > 30 days means the bot's hand trade is needed. That is noted, not priced.
- Otherwise: keep copies.

**Validity.** `copies` must equal SCALEZ n = 5 ($8,979 / $17,257 / $31,321, cash $12,012); otherwise the run is void.
Re-run once; the output must be identical.
