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

## Result (2026-11-29; `docs/jx_runs/topstep_callup_20261129.txt`, re-run identical)

| Call-up after | Net 2016–26 | Per year | Share of baseline | Coin-flip median (positive) |
|---|---|---|---|---|
| never (baseline) | $39,949 | $3,688 | 100% | $7,699 (78%) |
| 5 payouts | $32,065 | $2,960 | 80% | $7,464 (78%) |
| **3 payouts** | **$27,358** | **$2,525** | **68%** | **$5,989 (76%)** |
| 2 payouts | $23,176 | $2,139 | 58% | $2,187 (64%) |
| 1 payout | $7,808 | $721 | 20% | −$4,366 (10%) |

**Verdict (pre-registered rule): MANAGEABLE.** At N = 3, net is 68% of baseline (bar 50%) and the coin-flip median is $5,989 (bar
$5,000). The worst dip is unchanged.
- **Below 3 payouts the structure weakens fast:** after 1 payout the plan is no longer structural.
- **Action:** watch for Topstep's call-up rule in practice. If call-ups come after the 1st or 2nd payout, re-plan by shifting
  accounts to Lucid, which is already modelled with its 5-payout move to live.

## Addendum 1 (2026-11-29, before running): trader-level count
**New facts.** These are Topstep help-centre wording seen through search snippets; the full pages are being fetched by job
`utopsteplive`.
- "Most traders are moved to a Live Funded Account **between their 3rd and 5th payout**." The call-up is discretionary.
- A call-up **cannot be declined**: the trader either switches to Live or closes the Express account.
- **All Express Funded Accounts are closed** at a call-up.
- After losing a Live account, a trader must pass a Combine and show consistency in an XFA again before another call-up.

So the count is most likely **per trader**, not per XFA.

**Model change (mechanical; default reproduces every earlier figure, checked identical):**
- New field `XFARules.max_payouts_per_cycle`.
- After that many payouts **in total since the last call-up**, across successive XFAs, the XFA ends and the counter resets.
- Live income still counts as $0, and a new Combine is bought.

**Run:** the same product and coin flip, with `max_payouts_per_cycle` = 3, 4 and 5 (one account at a time).
**Decision rule (unchanged):** the call-up risk is manageable if, at **3**, net ≥ 50% of baseline **and** the coin-flip median
≥ $5,000.
**Not modelled:** several Topstep accounts at once. A call-up closes them all together, so with k accounts the 3–5 payouts arrive
about k times faster. Scaling Topstep beyond one account at a time is therefore not supported by this model.

## Result of addendum 1 (trader-level count; re-run identical)
| Call-up after (trader total) | Net | Share of baseline | Coin-flip median (positive) |
|---|---|---|---|
| 5 payouts | $27,320 | 68% | $3,438 (70%) |
| 4 payouts | $23,479 | 59% | $2,735 (64%) |
| **3 payouts** | **$19,303** | **48%** | **$1,896 (63%)** |

**Verdict under the registered rule: NOT MANAGEABLE at 3 trader-level payouts** (48% < 50%; coin flip $1,896 < $5,000). Even at 5 payouts
the coin flip ($3,438) misses the $5,000 bar.

## Addendum 2 (2026-11-29, before running): the official page, fetched in full, uses dollars, not a payout count
The current Topstep page "Live Funded Account Call Up and Call Down Process" (`data/public/topstep_live_pages.json`, job
`utopsteplive`, fetched 2026-11-29) says:
- "Traders with Topstep **average over $40k in lifetime payouts** before being called up to our Live program."
- "100% of traders called to our Live program have taken a payout."
- The review covers the whole trading profile; all transitions are discretionary.
- "Can I decline ... and stay in my XFA? **No.**"
- "When the call-up comes, **all Express Funded Accounts close**."
- **Shoulder Tap:** a Live trader can be moved back to a simulated XFA that follows the standard XFA rules and pays out. The bot
  could trade it again.
- **Live starting balance:** 20% of the cumulative XFA balance, capped at the account size, with a minimum of $10,000.

The "3rd–5th payout" sentence from the search snippets is **not on the current page**; it was probably older wording.

**Run:** trader-level call-up when the trader's cash payouts since the last call-up reach **$10K, $20K or $40K** (new field
`max_payout_usd_per_cycle`; the default reproduces earlier figures). Live income is still $0.
**Decision rule (same bars, applied to the $40K case, i.e. the stated average):** net ≥ 50% of baseline **and** coin-flip median
≥ $5,000. The $10K and $20K cases are stress cases, reported for information.

## Result of addendum 2 (re-run identical)
| Call-up when the trader's cash payouts reach | Net | Share of baseline | Coin-flip median (positive) |
|---|---|---|---|
| **$40,000 (the official average)** | **$39,851** | **100%** | **$7,699 (78%)** |
| $20,000 (stress) | $24,822 | 62% | $6,692 (78%) |
| $10,000 (stress) | $27,016 | 68% | $5,238 (74%) |

**Verdict: MANAGEABLE.** At the stated $40K average, the call-up barely touches the plan: one account pays about $40K over 10 years, so
a call-up comes near the end, if at all. Even at $10K or $20K, net stays ≥ 62% and the coin flip stays ≥ $5,000. The $10K case beats
$20K because of path dependence (the timing of restarts).

**How to read it:**
- The payout-**count** stress (addendum 1: trader-level 3 payouts → not manageable) used wording that is no longer on Topstep's page.
- The current official wording is dollar-based, and on it the risk is small for this plan, which takes about $3.7K/yr per account.
- **Remaining caveats:**
  - Call-ups are discretionary, and "average" is not a minimum.
  - Several accounts at once reach the dollar level faster (k accounts ≈ k × the speed).
  - Live income is counted as $0 here. If called up, Live can be traded by hand, starting with at least $10K seeded.
  - A Shoulder Tap returns the trader to an XFA that the bot can trade.
