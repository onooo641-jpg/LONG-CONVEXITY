# PREREG 2026-11-29: Topstep Live call-up risk (the bot cannot trade Live Funded)

**Question.** Topstep can move an Express Funded (XFA) trader to a Live Funded Account. The bot cannot trade Live, because there is no
API there (Topstep support, 2026-09-10 and 2026-11-29). Support's AI agent could not say whether a call-up can be declined. How much
of the Topstep income survives if every XFA ends at a call-up after N payouts?

**Model.**
- Corrected real-time model and product: "Topstep 50K Consistency path" (`docs/AUDIT_PRE_LIVE_20261126.md`).
- Friend's NQ trades at $900 risk, 2016-01..2026-10.
- `XFARules.max_payouts_per_xfa = N` for N = 1, 2, 3, 5, plus None (the baseline).
- After the N-th payout the XFA ends; the model buys a new Combine, the same treatment as Lucid's 5-payout limit.
- **Live-account income is counted as $0** (worst case: the account is closed or traded by hand for nothing). Any real Live payouts
  would be extra.
- **Coin flip:** 200 runs, seed 1, `radar_price.flip`.

**Report per N:** real net, net per year, payouts, worst dip, coin-flip median and share positive.

**Decision rule (set now):** if the plan still holds a call-up after N = 3 payouts (net ≥ 50% of baseline **and** coin-flip
median ≥ $5,000), the call-up is a manageable risk. If not, the plan depends on Topstep's answer to "can a call-up be declined".

```
uv run python -m scripts.topstep_callup_20261129 | tee docs/jx_runs/topstep_callup_20261129.txt
```
