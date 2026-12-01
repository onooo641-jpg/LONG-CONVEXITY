# PREREG #823 (2026-12-01): #822's own strategies at DayTraders (up to 20 accounts)

**Why.**
- #822 passed on Lucid, which caps a household at 5 funded accounts.
- DayTraders allows bots and copiers, and only bans trading **for others**
  (help.daytraders.com 17704087, 22 Oct 2026). Its comparison page says "up to 20 accounts".
- DayTraders 150K Static qualified with the friend's strategy at Jx's tracked price of $90 + $5 activation (prop search 3,
  part 3).

**Question.** Do the 5 own strategies that passed #822's replay gate also earn money at DayTraders Static, one account each?

**Data, strategies, costs.**
- Exactly #822: cached trades from `scripts/own_portfolio_822_20261201.all_trades()`.
- Strategies: silver_bullet, turtle_soup, ob_retest, breaker_retest, sfp_reversal.
- $900 risk; anti-hedge across Jx's accounts.

**Products** (`scripts/prop_search3_p2_20261126.dt_static`, unchanged):
- DayTraders 150K Static, $90 + $5;
- DayTraders 100K Static, $75 + $5.
- Prices are from Jx's tracker on 2026-11-27, third-party until he sees the checkout.

**Decision-time table.** As #822: entries and exits by each strategy's own rules; the anti-hedge filter at the entry minute;
selection on SEARCH 2016–2020 only (real > 0 **and** coin-flip median > 0, per product).

**Windows.** SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10. Judged on 2021-01..2026-10.

**PASS (#823) for P-own at DayTraders 150K Static** needs all of:
- ≥ 3 strategies selected;
- net ≥ $5,000/yr;
- cash on hand ≤ $10,000;
- HOLDOUT net > 0.

The 100K product is reported, not judged.

**Also reported.** Plan F = plan D of `docs/jx_runs/plan_822_20261201.txt` (Topstep 5 × friend + Lucid 5 own) plus P-own at
DayTraders 150K, with the anti-hedge filter across every account.

```
uv run python -m scripts.own_dt_823_20261201 | tee docs/jx_runs/own_dt_823_20261201.txt
```

## Result (2026-12-01; re-run identical): FAIL
- **No strategy was selected on SEARCH at either product.** Coin-flip medians are negative for all of them, from −$1.5K to
  −$7.6K.
  - DayTraders Static's rules (static drawdown, $300 minimum winning days, payout caps) do not pay random trades the way
    Lucid's end-of-day rules do.
- **The friend's strategy still earns at 150K** (holdout real +$32K; its coin flip is only +$1.6K, so most of that is the
  strategy's own recent edge).
- **Conclusion:** own-strategy accounts belong at Lucid only (5 per household). More capacity has to come from firms whose
  rules pay coin flips. Prop search 2/3 lists them: LucidDirect, TTP Instant and DayTraders S2F at sale prices; the promo watch
  covers this.
