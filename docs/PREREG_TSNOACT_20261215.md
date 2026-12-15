# PREREG TSNOACT (2026-12-15): Z at Topstep 50K No-Activation-Fee path, 3.5% risk, with Monte Carlo

Jx asked: "noactivation 50k, 3.5% risk, this should be the best for topstep for his repo, with monte carlo".

## Question
For Z (the friend's GitHub strategy, default settings), on Topstep 50K, is the No Activation Fee path at
3.5% risk better than the Standard path and than $900 / $1,300 risk? What does a Monte Carlo say about the
spread of results and the cash needed?

## Facts (official, help.topstep.com article 14289835 "Topstep pricing and payment questions", cached 2026-12-01
in `data/public/help_sitemaps.json.gz`)
- 50K Standard: $49/month, $49 reset, $149 activation per XFA.
- 50K No Activation Fee: $95/month, $95 reset, $0 activation. (Repo's older $85 figure is superseded.)
- Optional DLL discount ($10/month off No-Activation) changes the rules; not modelled (info only, not run).
- API $14.50/month charged on top for both paths.

## Assumption
- "3.5% risk" = 3.5% of the $50,000 account = **$1,750 risk per trade**. Comparison cells: $900 (Z's default) and $1,300.

## Data and book
- Z book: `C875._book(C875._bars(), {}, risk, late=True)` (1 min late, the realistic fill), headline; on-time as context.
- Rules: `C892.TS_RULES` (Topstep 50K Consistency: $3,000 target, $2,000 trailing on open P&L, 50 micros cap).
  No-Activation = `dc.replace(TS_RULES, monthly=95, reset=95, activation=0)`. One account at a time, `Policy.LOCK_FIRST`.
- Windows: 2016-20, 2021-23 (validate), 2024-01..2026-10 (headline). Net = recycle net − API $14.50 × months.

## Decision timing (executable replay)
`recycle()` replays trades in exit order; each trade's size is set at entry from the risk setting only; busts,
resets, passes and payouts use only P&L up to that trade (open-P&L breach via `mae_usd`). No selection by outcome.

## Monte Carlo (pre-set)
- Day bootstrap: the window's trading days with trades are resampled with replacement (whole days kept intact) and laid on
  the real calendar of trade days in order (timestamps shifted). 1,000 runs, seed 1, per path × risk, windows 2024-26 and 2016-26.
- Report: P5/P25/P50/P75/P95 net/yr, chance net > 0, cash needed (deepest cumulative hole incl. API) P50/P90/P99.
- Coin flip (CLAUDE.md): 200 runs, seed 1, `radar_price.flip`, median and share ≥ real.

## Risk sweep (info, answers "is 3.5% the best")
Real replay at $700..$2,000 step $100, both paths. "Best risk" is the one with the highest 2021-23 net/yr (validate);
its 2024-26 figure is then read. Not chosen on 2024-26.

## Pass criteria
3.5% No-Activation counts as "best" only if: (a) its 2024-26 net/yr beats Standard at $1,750 and No-Activation at $900 and
$1,300; (b) 2021-23 ≥ 0; (c) MC median 2024-26 > 0 and chance > 0 ≥ 60%; (d) the coin-flip share ≥ real < 5% or, if
not, it is reported as "structure, not edge" (as TSSTATS). Failing any → report which.
