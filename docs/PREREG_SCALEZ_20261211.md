# PREREG SCALEZ (2026-12-11): Z on 1 to 5 LucidFlex 50K accounts: profit and cash per account added

**Question (Jx: "research how to make more profit").** On one account every lever is tested. The remaining lever is
more accounts. For 1, 2, 3, 4 and 5 LucidFlex 50K accounts all running Z at $1,300 (copies, same trades): what is
the $/yr, the worst cash needed, and the gain per extra account? This lets Jx size the plan to the cash he has.

**Rules.** Rules-gate entry "LucidFlex 50K (friend's strategy)" (0 unknown). Copies are allowed ("trade copiers are
permitted", 11404728). Limits are 5 funded per household and 10 evaluations. The first account to reach payout 5
moves every funded account with ≥ 1 payout live and closes the rest (modelled by `L.plan`, #843).

**Model.** ZLEVERS cell R1300 pipeline, with n copies of the book: `L.plan([book] * n, False, True, True)`. Worse of
on-time and 1-minute-late entries. $/yr after FX and one CrossTrade subscription ($588/yr; one login serves every
account, BUDGETZ addendum A). Cash = worst need. Windows: SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10
(headline). n = 1 must reproduce ZLEVERS R1300 ($1,325 / $2,981 / $5,794, cash $2,402); otherwise the run is void.

**Decisions and when inputs are known.** As ZLEVERS. All accounts start on the first day of each window (as every
multi-account figure in the repo). Staggered starts are not tested here.

**Report (no pass/fail; a sizing table).** Per n: $/yr per window, worst cash, $/yr per $ of cash (HOLDOUT), and the
marginal HOLDOUT $/yr of account n. Recommendation rule: the largest n whose worst cash fits Jx's budget. Re-run once;
the output must be identical.
