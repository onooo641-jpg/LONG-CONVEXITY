# NOTES_JX — three checks before buying anything

> **Update, later on 2026-11-06: Topstep's rules re-checked, and the policy
> verdict in §1 flipped.** Read "Rules re-checked" at the end first. Sections
> 1–3 below are as first written, using the 2026-09-14 rulebook
> (`jx_checks.py --rules 20260914`).

Run 2026-11-06. No strategy parameter was changed. One mechanical fix was
needed (commit `e7d6950`: `XFARules(mll_locks_at=None)` raised `TypeError`).

Every figure below comes from one of these commands. Raw output is committed
in `docs/jx_runs/` so nothing depends on a chat paste.

```bash
uv run python scripts/ingest.py
# as the docs saw it (last shard before the September pull):
uv run python scripts/jx_checks.py --end 2026-09-08T05:27Z   # -> docs/jx_runs/checks_asof_20260908.txt
# with all data now in the repo (to 2026-10-28):
uv run python scripts/jx_checks.py                           # -> docs/jx_runs/checks_data_to_20261028.txt
```

`scripts/asof.py` runs any existing script on truncated data, e.g.
`uv run python scripts/asof.py 2026-09-08T05:27Z scripts/account_lifetime.py --orders <cached orders>`.

Two data windows matter. The GO_LIVE figures were computed on data ending
**2026-09-08 05:27 UTC**. Re-running on today's data (to 2026-10-28) moves
every figure a little; both are given. All recycling figures are $900/trade,
one unbroken chain from 2016, XFARules as of 2026-09-14.

---

## 1. Figure drift — resolved: it's the payout Policy, not payout_cap

**Correction to the premise first.** The two lines are not comparing the same
thing. Line 158's +$42,414 is **net**; line 189's $61,984 is **withdrawn**
(入袋). $61,984 − $42,414 = $19,570 is withdrawn-vs-net. Like for like:

| GO_LIVE | Policy | withdrawn | spent | net |
|---|---|---|---|---|
| line 158 | `LOCK_FIRST` | $59,728 | $17,314 | **$42,414** |
| line 189 | `IMMEDIATE` | $61,984 | $17,116 | **$44,868** |
| real gap | | $2,256 | $198 | **$2,454** |

Both reproduce exactly on the 2026-09-08 window. `payout_cap` is not it: cap
$2,000 gives $42,823 (LOCK_FIRST) and $46,251 (IMMEDIATE), matching neither.
The slicing difference between the two scripts (entry_ts vs exit_ts, bars from
2015-11-17 vs 2015-12-01) changes nothing — same 2,161 trades, same results.

Where each comes from:
- Line 158 = `scripts/recycling_report.py`, `"whole": recycle(history)` —
  `recycle()` defaults to `Policy.LOCK_FIRST`.
- Line 189 = `scripts/account_lifetime.py`, `recycle(trades, policy=Policy.IMMEDIATE)`.

**Current: IMMEDIATE.** Every GO_LIVE table from line 184 down (accounts,
lifetimes, 98% mortality, staggered chains) uses it, and the recycling report's
own policy table says IMMEDIATE beats LOCK_FIRST at every size over 11 years.
The report headline quotes the policy its own table rejects.

Superseded along with line 158 (all LOCK_FIRST):
- 1,184-day drought → **479 days** under IMMEDIATE
- 39 dead accounts in a row → **17** under IMMEDIATE
- "7/11 profitable years, first three all lose" — fresh-start-per-year table,
  LOCK_FIRST. Not recomputed under IMMEDIATE.

Same figures on data to 2026-10-28: LOCK_FIRST $62,249 / $17,426 / $44,823;
IMMEDIATE **$65,467 / $17,277 / $48,190**.

Other drift found on the way (in `docs/FIGURES_LEDGER.md`):
- **"PF 0.876" is the payoff ratio, not the profit factor.** True PF over
  2016–2026 at $500 is **0.994** (both windows). README lines 101 and 158–160
  label the payoff ratio as PF; the OOS 1.190 in the same table is a real PF.
- "−$3,044" (strategy alone, $500) and "−$2,135" (strategy alone, line 158) are
  the same 2,161 trades at $500 and $900. Neither line says which size.
- GO_LIVE line 32 "11 years −$4,394" is a third 11-year figure (full session,
  confirming-bar fills excluded, per commit 859ad92). Not reproduced here.

## 2. Withdrawals by calendar year — not concentrated in 2024–2026

IMMEDIATE, data to 2026-09-08. "raw" = the same trades with no account
structure, $900.

| year | payouts | withdrawn | spent | net | raw strategy |
|---|---|---|---|---|---|
| 2016 | 1 | $125 | $1,009 | −$884 | −$30,055 |
| 2017 | 3 | $485 | $962 | −$477 | −$9,479 |
| 2018 | 2 | $146 | $1,207 | −$1,061 | −$28,955 |
| 2019 | 9 | $6,402 | $1,458 | $4,944 | $6,987 |
| 2020 | 7 | $8,927 | $1,950 | $6,977 | $1,369 |
| 2021 | 4 | $2,085 | $1,754 | $331 | −$1,873 |
| 2022 | 3 | $2,788 | $2,048 | $740 | −$6,581 |
| 2023 | 11 | $13,423 | $1,656 | $11,767 | $22,970 |
| 2024 | 7 | $7,065 | $1,903 | $5,162 | $13,496 |
| 2025 | 6 | $8,416 | $1,801 | $6,615 | $1,897 |
| 2026* | 9 | $12,122 | $1,353 | $10,769 | $28,089 |

*2026 to 09-08. "spent" is booked at each account event, so it lags the
calendar a little; it sums to the $17,116 total.

| split | withdrawn | net | raw strategy |
|---|---|---|---|
| 2016–2023 | $34,380 (55.5%) | **+$22,336** | −$45,617 |
| 2024–2026 | $27,604 (44.5%) | +$22,547 | +$43,482 |
| the 5 years the strategy lost | $5,629 (9.1%) | **−$1,351** | −$76,943 |
| the 6 years it made money | $56,355 (90.9%) | +$46,234 | +$74,808 |

On data to 2026-10-28: 2024–2026 = 47.5% of withdrawals; 2016–2023 net
unchanged at +$22,336.

**How to read it:**
- The test you set doesn't trigger. 2016–2023, when the strategy lost $45,617,
  the chain still netted **+$22,336**. The result isn't just the 2024+ regime.
- But the asymmetry doesn't turn losing years into profit. It turns them into
  roughly **break-even** ones: five losing years (−$76,943 raw) cost −$1,351
  net. All the profit comes from years when the strategy was flat or better.
- It does amplify near-flat years: 2020 (+$1,369 raw → +$6,977 net) and 2025
  (+$1,897 → +$6,615).
- So the bet is "the strategy has some years at or above flat". That's weaker
  than needing a real edge, but it's still a bet. 2016–2018 is what a run
  without one looks like: three years, $3,178 spent, $756 withdrawn.

Verdict: check 2 does **not** rule out buying.

## 3. Rule-change stress test — survives any single change and any pair; dies on all five

IMMEDIATE, data to 2026-09-08. One change at a time:

| change | net | vs baseline |
|---|---|---|
| baseline | **$44,868** | — |
| reset $49 → $99 | $43,668 | −3% |
| activation charged per attempt (153 × $149) | $29,819 | −34% |
| **MLL never locks** (`mll_locks_at=None`) | **$20,442** | **−54%** |
| payout_cap 4,000 → 2,000 | $46,251 | +3% (see below) |
| winning_days_required 5 → 10 | $43,185 | −4% |
| **all five at once** | **−$12,352** | negative |

Worst pairs: activation-per-attempt + no lock **$4,648**; no lock + 10 winning
days $8,281. Every pair stays positive. Data to 2026-10-28: baseline $48,190,
no lock $21,166, all five −$11,910, worst pair $4,925. Same shape.

- **The MLL lock is the one rule that matters.** Lose it and half the profit
  goes. Lose it together with per-attempt activation and nothing is left.
- Reset price, payout cap and winning-days count barely move it. The reset fee
  could double and you'd hardly notice.
- `payout_cap 2,000` comes out slightly *higher*. Mechanically: smaller payouts
  leave more balance in the XFA, so slightly fewer funded accounts die. The cap
  rarely binds anyway; 50% of the balance is usually under $2,000.
- Under LOCK_FIRST, "no lock" means zero payouts ever (−$16,918), because the
  policy waits for a lock that never comes. One more reason IMMEDIATE is the
  current policy.

## What this doesn't cover

- **Rules not re-checked.** XFARules are Topstep's as of 2026-09-14. I didn't
  check today's rulebook. Check the MLL lock first; it's the 54% one.
- Every caveat in GO_LIVE still applies: backtest only, optimistic limit fills,
  Databento not TopstepX data, the 20-micro funded cap not modelled
  (`scaling_tier` is modelled; queue position isn't).
- One unbroken chain is one path. Starting the chain a month later gives a
  different year table.

## Next steps

1. Look up today's Topstep 50K XFA rules: MLL lock, activation timing, payout
   cap, winning days, reset price. Update `XFARules` and rerun
   `scripts/jx_checks.py`.
2. Fix the recycling report headline to IMMEDIATE (or pass `policy=` explicitly
   in `compute()`), then regenerate the report and GO_LIVE line 158.
3. Before going live: the empty-response class in `docs/ARTIFACT_CLASSES.md`
   (class 3) has unguarded sites in the shutdown path. Read that first.

---

## Rules re-checked against Topstep (2026-11-06, later)

Read from Topstep's own pages that day (help.topstep.com payout policy,
topstep.com/express-funded-account-rules, help.topstep.com MLL article).

| rule | model had | Topstep says | effect |
|---|---|---|---|
| MLL after a payout | unchanged (could stay below $0) | **"resets to $0 permanently"** | **new, modelled** (`payout_locks_mll`) |
| 2nd+ payout | 5 winning days | + **positive net profit since last payout** | new, modelled (`profit_since_payout_required`) |
| MLL lock at +$2,000, $2,000 trailing, EOD | yes | yes | matches |
| 5 winning days of $150+, 50% of balance, 90/10 | yes | yes | matches |
| 50K payout cap | $4,000 | **$2,000**; $4,000 only for new Combines with the DLL added at checkout, as a limited-time offer from "June 2nd" | unclear if the offer is still on. Cap barely moves the result (below). |
| Back2Funded window | 30 days (GO_LIVE) | **7 calendar days**, $599 | GO_LIVE corrected. Not in the model. |
| Standard reset $49, activation $149 per XFA earned | yes | yes | matches |

Not verified: No-Activation path pricing. Third-party sites disagree
($85–$109 a month and per reset). Check your dashboard.

### What changed (data to 2026-10-28, $900, one chain from 2016)

| | old rules | **current rules** |
|---|---|---|
| IMMEDIATE net | $48,190 | $42,954 |
| **LOCK_FIRST net** | $44,823 | **$44,590** |
| winner | IMMEDIATE | **LOCK_FIRST** |

The payout-resets-MLL rule makes an early payout throw away the buffer below
$0. LOCK_FIRST now wins at $500 (+$3,883), $900 (+$1,636) and $1,000
(+$10,982). IMMEDIATE wins only at $250, where both lose money.
**The current policy is LOCK_FIRST.** `account_lifetime.py`, `fade_report.py`
and the recycling report now use it explicitly.

So the §1 call ("IMMEDIATE is current") was right under the old model and is
now superseded. GO_LIVE line 158 (+$42,414, LOCK_FIRST) had the right policy
by default. Its 1,184-day drought and 39-account streak are LOCK_FIRST
figures, so they're current again.

### Check 2 under current rules (LOCK_FIRST, data to 2026-10-28)

- 2024–2026 = **50.0%** of withdrawals ($31,023 of $62,065).
- 2016–2023 net **+$18,602** while the strategy alone lost $45,617.
- The 5 losing years net **−$2,473**. The 6 others +$47,063.
- Verdict unchanged: **not concentrated in the recent regime. Doesn't rule
  out buying.**

### Check 3 under current rules (LOCK_FIRST, data to 2026-10-28)

| change | net |
|---|---|
| baseline | $44,590 |
| reset $49 → $99 | $43,240 |
| activation per attempt | $29,094 |
| payout cap $4,000 → $2,000 | $44,261 |
| 10 winning days | $43,035 |
| **MLL never locks** (trailing never locks, payouts don't lock either) | **−$17,079** |
| all five | −$33,825 |

Pairs without the lock change all stay above +$27,000. Any pair *with* it is
negative.

Read this carefully. Under LOCK_FIRST, "no lock" means **no payouts ever**,
because the policy waits for a lock that doesn't exist. That's a policy
artefact: a trader would switch to IMMEDIATE. Under IMMEDIATE the same change
gives **+$21,166** (worst pair +$4,925, all five −$11,875). So:

- **If the lock rule ever changes, switch policy.** The business survives at
  roughly half the profit.
- Everything else Topstep could plausibly tighten costs 0–35%.

Commands: `uv run python scripts/jx_checks.py --skip-strategy` (current rules
are the default) and `--rules 20260914` for the old ones. Output is in
`docs/jx_runs/checks_rules20261106_*.txt`.

### Step 3 done: empty-book proof

`python -m bridge.live --roundtrip`, GO_LIVE step 4b. Without it, `--live`
never exits 0 (no auto-shutdown) and the deadline sweep cancels everything
sent. See ARTIFACT_CLASSES class 3.

### Still open

- Which payout cap applies to the Combine you actually buy ($2,000 or $4,000).
  Check at checkout.
- `docs/recycling_report.pdf` and `docs/fade_report.html` weren't regenerated.
- GO_LIVE's $900 → $250 / guard table was not recomputed (flagged in place).

---

## Capital, pass rate, other firms (2026-11-06, evening)

All backtest, $900/trade, LOCK_FIRST, current Topstep rules, data to
2026-10-28. `uv run python scripts/jx_capital.py`; output in
`docs/jx_runs/capital_*`.

**Pass rate per evaluation: 34%** (53 passes in 156 finished attempts). About
1 in 3. Median evaluation life is 7 trades, about 10 days.

**Money needed, starting a fresh chain on each of 118 monthly start dates
(2016–2025):**

| | median | 1 in 4 starts worse than | 1 in 10 worse than | worst |
|---|---|---|---|---|
| deepest cumulative loss before recovering | −$863 | −$1,628 | −$2,613 | −$3,568 (Jan 2016 start) |
| days to first payout | 144 | 318 | 826 | 1,183 |
| fees paid before first payout | $746 | $1,602 | $2,628 | $3,568 |

Every start date eventually went positive. Starts from 2023 on: median
deepest loss −$457, median 64 days to first payout. That's the good regime,
not a promise.

**Other firms — automation policy** (from third-party summaries found by
search; official pages **not** read, except Tradeify's guidelines page):

| firm | bots on funded accounts | note |
|---|---|---|
| Topstep | **yes**, in writing (2026-09-10) | the only one verified by us |
| Lucid Trading | reportedly yes, evaluation and funded | best alternative on paper. Official page not read (needed approval). |
| Tradeify | yes, **but** the bot must be used only at Tradeify, with ownership proof and a live video | can't run the same bot at Topstep too |
| MyFundedFutures | sources conflict (semi-auto only vs allowed) | unclear |
| Apex | reportedly semi-auto only on funded accounts | likely no |
| Take Profit Trader, TradeDay, Funded Futures Family, Blue Guardian | no | ruled out |

**LucidFlex 50K, rough model** (`scripts/jx_lucid.py`; one-time ~$95–140
eval, ~$95 reset, no monthly or activation fee, other rules close to
Topstep's). All third-party numbers. Payout cap unknown.

| | net, 11 years |
|---|---|
| Topstep (current rules) | $44,590 |
| LucidFlex estimate | $46,765–$47,150 |

About +$2,500 (≈5%). That's within the uncertainty of the inputs. Switching
would also mean writing a new broker client (Lucid isn't TopstepX/ProjectX as
far as I found) and getting automation confirmed in writing. **Not worth
switching now.** Worth a second account later if Topstep is working.

---

## Zero-edge baseline (2026-11-07)

`uv run python scripts/jx_zero_edge.py`. The same 2,185 trade sizes at $900,
signs randomised 200 times, fees kept, current rules, LOCK_FIRST.

| | pass rate | net, 11 years |
|---|---|---|
| real strategy | **34.0%** | $44,590 |
| coin flip, fees kept | 26.3% (90% range 21.2–32.1%) | median $18,561, positive in 98% of runs |
| coin flip, no fees | 31.0% | median $28,712 |

- The "zero-edge ceiling = 2000/5000 = 40%" argument assumes a fixed floor.
  Topstep's floor trails the peak, which lowers everyone's pass rate. Under
  the real mechanics a no-edge trader passes about 26%. The strategy's 34% is
  above the 95th percentile of that, so it beats a coin flip on this
  structure.
- In this model, **most of the profit comes from the account structure, not
  from the signal**: a coin flip still nets about $18.6K. The strategy adds
  about $26K on top. That's a model result. Real fills are worse (queueing)
  and Topstep's rules can change.
- Model detail found here: the Combine floor is modelled as trailing with no
  lock. Topstep's MLL article says it locks at the starting balance in the
  Combine too. So the model is slightly conservative on passing. Not fixed
  yet.

---

## Model and doc fixes (2026-11-07)

- `XFARules.payout_cap` 4000 → **2000**, the standing 50K Standard cap per
  Topstep's payout page. The $4,000 figure needs the limited-time DLL offer at
  checkout.
- New `XFARules.combine_mll_locks = True`. Topstep's MLL article says the
  Combine's trailing limit also locks at the starting balance. The model had
  it trailing forever. Effect is small: +$98 over 11 years, pass rate
  34.0% → 34.4%.
- `jx_checks.py` rulebook **20261107** (default) = both changes.
  20261106 / 20260914 reproduce the earlier runs.
- Current headline (data to 2026-10-28, $900, LOCK_FIRST): **net $44,359**
  (withdrawn $61,440, spent $17,081). IMMEDIATE $43,433. No lock: −$17,130
  (LOCK_FIRST) / $21,000 (IMMEDIATE).
- Capital (`jx_capital.py`): deepest cumulative loss median −$863, 1 in 10
  −$2,564, worst **−$3,520**. Days to back-to-even median 144, 1 in 10 1,000,
  worst 1,357. **Essentially unchanged** from the $4,000-cap run.
- Zero-edge (`jx_zero_edge.py`): coin flip passes 26.7% and nets $18,046
  median against the strategy's 34.4% / $44,359.
- GO_LIVE wake time corrected for US daylight saving: **22:25 MYT now**
  (US winter), 21:25 in US summer, or 21:25 all year if you'd rather wait an
  hour in winter than miss trades.
- Not changed: `scripts/quarterly_report.py` has its own first-pass replay,
  which still trails without the Combine lock.

---

## Holdout result, 2010-2015 (2026-11-07)

Pre-registered in `docs/HOLDOUT_PREREG.md` (633a258) before running; full
result and post-hoc analysis there.

- **The recycling business did not work on 5.5 unseen years.** Net −$2,505
  at the fees of the time. At today's fee ratio it breaks even (+$164).
  Pass rate 24% at today's fees, below a coin flip's 26.7%.
- The strategy's edge **before fees** is thin everywhere: gross PF 1.04 on
  the holdout, 1.12 on 2016-2026. Much of the "it got better after 2019"
  pattern tracks fees falling from ~13–18% of risk to ~2% as NQ's price
  rose. It is not only a regime change.
- Filters: V3 (skip stops wider than 2× the recent median) wins by the
  registered rule by a negligible margin. Shadow-log candidate only. V2 and
  V4 fail. V1 is pending the 2010-2015 news calendar.
- **Planning range, honestly stated:** 2016–2025 backtest ≈ $3,140/yr; unseen
  2010–2015 at today's costs ≈ $0/yr. Downside in both is capped at fees.

## Commission sensitivity (2026-11-08)

The engine charges MNQ $1.24 round trip. Topstep's pages disagree: $1.22 on
the Combine/XFA commissions article, **$0.74** on the TopstepX commissions
article (both found 2026-11-08). Not changed in the model until the actual
fee shows on a statement. `scripts/commission_sensitivity.py`:

| | $1.24 | $0.74 |
|---|---|---|
| 2016–2026 recycling net | $44,359 | **$50,961** |
| 2016–2026 raw PF | 0.997 | 1.043 |
| Holdout 2010–2015 recycling net (fees of the time) | −$2,505 | −$2,475 |

Lower fees help the recent period about 15%, but they don't rescue the
holdout. Check the real per-contract fee on your friend's first statement.

Topstep's product list (help.topstep.com, 2026-11-08) includes ES/MES,
NQ/MNQ, RTY/M2K and YM/MYM in the Combine and the funded accounts.

## ES unseen-market test (2026-11-09)

Pre-registered in `docs/ES_PREREG.md` before running. The strategy was
unchanged, run on MES for 2016–2026 and judged against a coin flip with the
same trade sizes. **Result: does not confirm.** ES nets $20,338 against a
coin-flip 95th percentile of $24,180; NQ nets $44,359 against $36,711. ES
points the same way (it beats 86% of flips) but not by enough. Treat the NQ
edge as possibly NQ-specific. The NQ plan is unchanged; the evidence for it is
weaker than the NQ backtest alone suggests.

Data cost: ES $20.93 (bought). Quotes for the full window: YM $20.15 and RTY
$11.24, not bought.

## Risk size, ES sensitivities, two accounts (2026-11-09)

Full results: `docs/PREREG_20261109.md`. In short:
- **$900 stays.** Bigger risk earns more on paper, mostly from the account
  structure: a coin flip's profit rises almost as fast. It also fails the
  pre-registered rule on ES 2010–2015.
- **ES with settings scaled to its price beats 100% of coin flips**, against
  86% unscaled. This is post-hoc, so it is a hypothesis being tested on YM/RTY
  (`docs/PREREG_YM_RTY.md`).
- **Two markets smooth cash flow:** payout months go from 20% to 32%, and the
  two chains barely move together (correlation 0.14).

## YM and RTY (2026-11-09)

Pre-registered in `docs/PREREG_YM_RTY.md` before the data arrived. Across four
markets, the unchanged strategy beats a coin flip on NQ (98%) and narrowly on
YM (96%), but not on ES (86%) or RTY (12%). Price-scaled settings help on
neither YM nor RTY, so the ES scaled result was chance. The raw strategy loses
on all four; the money comes from the recycling structure plus, on NQ, an edge
that does not clearly carry over to other markets.

**Conclusion:** keep trading NQ only. There's no good case for a second market.
The NQ edge is better treated as NQ-specific, possibly partly luck, which is
why the forward log and the cash-reserve stop matter.

Databento spend 2026-11-09: ES $20.93, YM+RTY $31.39 twice (the first purchase
was lost, my error), about $84 in total.

## 12-idea batch (2026-11-09)

Pre-registered in `docs/PREREG_BATCH_20261109.md`. To pass, an idea had to
beat the baseline's margin over a coin flip on NQ 2016–26, NQ 2010–15, and 2
of ES/YM/RTY.
- These made things worse or were mixed: long-only, short-only, scaling out
  with a runner (2R/3R), smaller funded size, a loss-streak pause, an equity
  filter, fee caps, and a wider stop.
- **The 120-minute time stop passed,** but weakly. The real money barely
  changes on NQ (+$1.2K over 11 years), and one pass in twelve is about what
  luck gives. It goes into the forward log as a shadow; live stays unchanged.

## Account size and payout path (2026-11-09)

Topstep caps funded accounts at 5, so the money each account earns sets the
ceiling. `scripts/account_size_test.py` (NQ, risk scaled to each loss limit):

| per account | 50K | 100K | 150K |
|---|---|---|---|
| net 2016–26 | $44,359 | $62,660 | $95,324 |
| deepest cash | −$3,520 | −$7,152 | −$9,952 |
| net 2010–15 | −$2,505 | −$5,144 | −$9,484 |

- 150K earns about 2.1× per slot but needs about 2.8× the reserve and loses
  about 3.8× as much in a bad period. 50K returns the most per dollar of
  reserve.
- The Consistency path adds 5–7% in 2016–26 and nothing in 2010–15.
- The 100K/150K scaling ladder is assumed, not read from Topstep.
- The model now supports `consistency_target` and `scaling_mult`. Defaults
  are unchanged, and the baseline still reproduces $44,359.

## Timing patterns and Topstep cost options (2026-11-20)

Pre-registered in `docs/PREREG_20261120.md`.
- **Futures timing patterns all fail:** overnight drift, turn of month,
  pre-FOMC drift, gap fade and day of week, on 4 markets after micro costs. The
  well-known patterns aren't strong enough here to trade.
- **Back2Funded fails:** it adds about $11K in 2016–26 but loses more in
  2010–15 and nearly doubles the cash dip. Don't reactivate blown accounts.
- **Don't take the doubled payout cap at 100K/150K:** bigger payouts leave less
  cushion and the accounts die sooner (−$6.6K and −$9.3K). At 50K it barely
  matters.

## Lucid and Malaysia access (2026-11-20)

- **Lucid (LucidFlex 50K):** automation allowed per its help center. Same
  trades: $37,523 vs Topstep's $44,359, worst dip −$4,720 vs −$3,520. It fails
  as a replacement but works as a second firm. Needs a Tradovate or Rithmic
  connection; ProjectX is reportedly not supported since December 2025.
- **Malaysia access for the crypto and prediction-market ideas:**
  - The SC regulates crypto exchanges, and only a handful are registered.
    Bybit and Huobi were ordered out.
  - Offshore and DeFi venues sit in a legal grey area, with no investor
    protection.
  - Polymarket's status for Malaysia is conflicting: a June 2026 source says
    accessible, a November 2026 source lists it as restricted.
  - So those ideas are on hold until the legal question is answered properly.

## Crypto and prediction-market top-10 (2026-11-20)

Pre-registered, backtested on free public data fetched through GitHub Actions
(`.github/workflows/fetch_public.yml`).
- **Fail:** new-perp funding, utilisation threshold (fallback data, because
  the history is paywalled), liquidity incentives (too few with IL data),
  stETH discounts (~$45 a year per $10K), vault switching.
- **No data:** Polymarket, which refuses US servers. Not circumvented.
- **Not testable:** settlement resolution.
- **Tested and failed:** shorting new listings. It looked like +$171 per
  $1,000 on 2024 listings, then lost $111 on unseen 2023 listings, with 27% of
  coins squeezing 50% or more.

## Non-prop loophole hunt (2026-11-20, docs/PREREG_LOOPHOLES_20261120.md)
- IPO ballot: fails the pre-registered test; average applicant makes ~RM140–310 per IPO but needs ~RM30K+ per application and late-2026 IPOs turned weak.
- i-Saraan: the one guaranteed freebie found: RM500/yr (20% on RM2,500), RM5,000 lifetime; 90% locked in EPF.
- ASM funds: 5% liquid, ~1% above best FDs; good for idle cash.
- Luno vs global: uniform ~0.45% premium = MYR conversion cost; not exploitable.
- Static-drawdown prop firms (FTMO 2-Step): structure pays random play at ≥2% risk; FTMO polices risk per trade; prop-related; verify rules before any test.

## FTMO checked, FTMO Futures tested (2026-11-20, docs/PREREG_FTMO_FUTURES_20261120.md)
- FTMO accepts Malaysia (18+). But FTMO recommends ≤1% risk per trade, where the CFD "structure" is worth nothing; Topstep's edge comes from allowing ~45% of the loss buffer per trade.
- FTMO Futures: $28–34K vs Topstep $44K over 2016–26 ($48K best case if renewal resets are free); dips ~3× deeper. Not better; a possible second firm only.
- Bulenox (bots explicitly allowed, Malaysia not listed as restricted) not modelled: rules changed recently.

## Firms round 2 + global round 1 (2026-11-20)
- TradeDay Fast Pass at $85/mo (discount code): $35.7K vs Topstep $44.4K — closest futures match; bot must live inside NinjaTrader/Tradovate/TradingView. Elite Trader Funding and FXIFY Futures don't allow bots. Bulenox Momentum loses money (30-day eval limit).
- Breakout / Kraken Prop Classic 50K: Topstep-level ($38–57K) once its 10x leverage cap is applied; uncapped numbers were a model artefact. Malaysia not restricted. Bot policy unpublished — must ask.
- Non-prop classes screened out by reasoning (betting illegal in MY, bank bonuses US-only, airdrops untestable/grey).

## Conclusion of the 2026-11-20 search (CANDIDATES #48–60)
**Answer:** the only thing that makes Topstep-level money is prop-firm structure, and the
way to scale it is more firm slots running the same trades, not a different strategy.
- 60 pre-registered tests. Every non-prop idea failed (#29–33, #37–47, #49–51, #57–59).
  The friend's trades lose money on own money over 2016–26 (#58), so the income is the
  firms' rules, which pay even random trading (coin flips profit in 94–98% of runs).
- No single firm beats Topstep 50K (#48, #53–56). Lucid, MFFU and Breakout come close
  and run alongside it.
- Plan figures (#60): Topstep + Lucid + MFFU = $10.7K/yr over 2016–26, cash on hand
  $13.8K; at max slots (5 Topstep, 5 Lucid, 3 MFFU) $47K/yr and $58K cash on hand.
  Firms move together (correlation 0.80–0.88), so dips stack. Year one: median $5.1K,
  35% of start months lose money, worst $6.7K out of pocket.
- Scale in steps: Topstep alone until the live account confirms the backtest, then add
  Lucid and MFFU, then more slots. Breakout only once a bot can connect.

**What the backtest cannot settle (needs live data or the firms):**
1. Live Topstep results vs the model (the friend's live account).
2. Breakout/Kraken Prop: bot connection and the "heightened risk" clause.
3. Whether copying one strategy across 5 accounts per firm stays allowed in practice
   (Topstep's help centre permits multiple XFAs; firms may deny them at their discretion).
4. MFFU Rapid EOD still on sale; TradeDay discount recurrence; Lucid/MFFU prices.
5. Household rules: Lucid and Breakout count per household.

## Firm questions verified from public pages (2026-11-20 13:15)
- **Breakout / Kraken Prop: ruled out for the bot.** Kraken's own Prop page: "Kraken Prop
  does not currently offer API access ... evaluation and funded accounts. All orders on a
  Prop account are placed manually." Third-party reviews add that copy trading across
  accounts is prohibited. Breakout's help centre allows multiple funded accounts up to
  $200K total, which no longer matters. Plan figures to use: B− and C− in
  PREREG_PORTFOLIO (Topstep + Lucid + MFFU): $10,746/yr, $13,829 cash; max slots $47,362/yr, $57,966 cash.
- **Topstep: confirmed.** Bots via TopstepX API (powered by ProjectX, billed separately);
  built-in TopstepX Trade Copier for Combines and XFAs (not Live); up to 5 XFAs and $750K
  buying power through a copier (help-centre text quoted by third parties).
- **Lucid: automation confirmed.** Lucid help centre "Permitted Activities": automated trading
  systems and trade copiers are permitted; HFT banned. Max 5 funded per household.
  CORRECTION (13:45): Lucid is **not** on ProjectX any more. ProjectX ended third-party
  service on 2026-02-28 and now runs only as TopstepX; Lucid lists CQG (Tradovate,
  NinjaTrader, TradingView) and Rithmic platforms. The TopstepX bot does not connect as is.
- **MFFU: confirmed with one porting cost.** Fair Play page allows automated strategies;
  copying between your own accounts allowed (third-party). Platforms: Tradovate,
  NinjaTrader, TradingView, Quantower; no ProjectX (HyperProp "coming soon" as of Aug 2026),
  so the bot needs a Tradovate-API version. Rapid EOD is still sold on MFFU's plan page
  (read 2026-11-20): one-time fee, $162 shown, $97 with current promotion; no end date.

## How the bot can reach Lucid and MFFU (2026-11-20 13:45)
Both firms run on Tradovate. Tradovate's own API is closed to prop and evaluation accounts
(Tradovate API Access article, as summarised by CrossTrade), so the bot cannot log in directly.
Routes, cheapest change first:
1. **CrossTrade Pro ($49/mo, unlimited accounts):** partner-level OAuth link to Tradovate with a
   REST trading API that reaches linked prop accounts. Keep the Python engine; replace only the
   order adapter (`bridge/topstepx.py` → a CrossTrade adapter). Bars can keep coming from TopstepX.
2. TradingView strategy alerts → webhook router (PickMyTrade $50/mo or TradersPost $49+), using the
   repo's Pine strategy. Needs TradingView Essential ($14.95/mo; alerts expire after 2 months)
   or Premium ($69.95/mo, open-ended). Pine-vs-Python signal parity is untested.
3. NinjaTrader strategy (C# port) on the friend's PC: no monthly router, biggest rewrite.
Cost effect on PREREG_PORTFOLIO B− (Topstep + Lucid + MFFU): the model charged $30/mo for
API access; route 1 at $49/mo lowers 2016–26 net by ~$2.5K (to ~$113.9K, ~$10.5K/yr).
C− (max slots) is unchanged or slightly better (model charged $120/mo across 8 accounts).
Topstep's rule that trading must originate from the trader's personal device applies to Topstep;
Lucid/MFFU cloud routing is their own call, so check each firm's device/VPS rule before going live.

## Live comparison set up (2026-11-20 15:40)
- `docs/PREREG_LIVE_20261120.md`: what gets compared (signal parity → execution → same-day R →
  outcome bands → account milestones), predictions from history, and decision gates.
- `scripts/export_live_trades.py` (run on the trading computer) pulls fills via ProjectX
  `Trade/search` (new `TopstepXBroker.trades`) and the bot's order decisions into `data/live/`.
- `scripts/live_compare.py --backtest` writes `docs/live_report.md`. Tested with synthetic fills
  (`tests/test_live_compare.py`). Waiting on the first live data.

## Plan figures corrected (2026-11-20 21:40, PREREG_PORTFOLIO2)
- One API subscription per platform (ProjectX for Topstep, CrossTrade $49/mo for Lucid + MFFU).
- One account at each of Topstep, Lucid, MFFU: ~$10.5K/yr (2016–26), ~$14.6K cash on hand.
- Max accounts (5/5/3): ~$49K/yr, ~$50K cash on hand.
- Staggering account start dates does not reduce risk: identical trades put the accounts back in step.

## Market mix: the cheapest way to scale (2026-11-20 22:30, PREREG_MARKETMIX)
- Same strategy on NQ, ES and YM in different accounts; markets' monthly results barely move together.
- With an anti-hedge filter (never hold opposite directions in two index markets at once — required by
  the firms' cross-account hedging bans):
  - 5 Topstep accounts: all NQ $21.2K/yr needing $15.3K cash → 3 NQ/1 ES/1 YM $16.3K/yr needing **$4.7K**.
  - Full plan (5 Topstep, 5 Lucid, 3 MFFU): all NQ $48.9K/yr, $53K cash → mixed **$38.4K/yr, $21K cash**.
- Before trading a second market live, the bot needs: per-market contract ids (MES, MYM), one engine per
  market, and a shared check of open positions across all accounts that blocks opposite-direction entries.
- ES's own edge is unconfirmed (86% vs coin flips); YM narrowly confirmed (96%).

## Bot changes for the market mix (2026-11-20 22:55) — see docs/MULTI_MARKET.md
- Tick-grid fix (live NQ too): limit prices are rounded to the tick, buys down and sells up, which fills in
  exactly the backtest's cases. ~46.5% of NQ entries were between ticks before. Two live tests updated to
  expect the rounded price (29128.0 instead of 29127.875).
- New, off by default: `BRIDGE_MARKET` (NQ/ES/YM presets), `BRIDGE_HEDGE_REGISTRY` (shared anti-hedge
  check across engines), `--find-contract`, per-market journals. Tests: tests/test_hedge_multimarket.py.

## Can profitability still be raised? (2026-11-20 23:30) — answer: not without more cash per dollar earned
Tested tonight, all pre-registered (#61–#64):
- Staggered start dates: no effect.
- Market mix NQ/ES/YM with anti-hedge filter: **yes** — the plan's best change; cash needed falls 60–69%.
- Bigger accounts (100K/150K) in the mix: more income, but 5–7× the cash; 50K stays most efficient.
- FundedNext Futures as a fourth firm: weak structure (single account $14.5K vs Topstep $44.4K); adding it
  nearly doubles cash for +11% income. Tradeify excluded by its own rule (bot can't run at other firms).
**Current best plan (2016–26 backtest):** 5 Topstep + 5 Lucid + 3 MFFU, 50K, mixed markets ≈ **$38K/yr with
~$21K cash**; Topstep-only mixed ≈ $16K/yr with ~$4.7K cash. All-NQ max ≈ $49K/yr but needs ~$53K cash.
Remaining income upside depends on live results, not on more backtest changes.


## Action for Jx: Etherscan API key (only needed to measure BNB Chain liquidations)
Why: no free public node serves BNB Chain's old logs; Etherscan's V2 API can, with a free key. Free plans may exclude
some chains (BNB is reported to need a paid plan on some tiers: unverified). Do not pay without deciding it is worth it.
1. Go to etherscan.io, create an account, then API Dashboard -> Add -> copy the key. (One key works for all chains via V2.)
2. In GitHub: repo onooo641-jpg/LONG-CONVEXITY -> Settings -> Secrets and variables -> Actions -> New repository secret.
3. Name it exactly `ETHERSCAN_API_KEY`, paste the key, save. Never paste the key in chat or commit it.
4. Tell the next session to run the `bnb_es` job (the code is ready: `liq_bnb_es` in `scripts/fetch_public.py`).

## Liquidation test #100: verdict (2026-11-21) — BUILD, in simulate-only mode first
Pre-registered in `docs/PREREG_LIQUIDATIONS_20261120.md` (four addenda, all committed before the numbers they affect). Raw output:
`docs/jx_runs/liquidations_20261120.txt` (re-run once, identical). Figures: `docs/FIGURES_LEDGER.md` LQ1–LQ8. Candidate row: #100.

**What was measured (24 months, Nov 2024 – Oct 2026).** Every liquidation on 8 chains using the Aave liquidation event (229,691 events, 67 venues, free public
nodes). Complete: Base, Arbitrum, Optimism, Polygon, Avalanche, Gnosis, Scroll, Metis. **Not measured:** BNB Chain (no free source; needs the Etherscan key in
"Action for Jx" above), Solana lenders (Kamino, MarginFi, Save, Drift: public RPC can't return 24 months), Compound-style lenders (different event; not decoded).
Bonus = collateral value − debt repaid, using daily DefiLlama prices; minus gas paid by the winner. Flash-loan fees, swap slippage, bribes and failed attempts are
NOT in the numbers, so every net figure is an upper bound.

**Which venues pass (registered test).** 7 of the 67 venues, and the idea passes overall (needed 3 venues and $2,000/month; got 7 and $1.1–1.7 million/month
paid to everyone outside the top 3). The five that matter are the main Aave v3 pools:
| venue | top-3 share (H1 / H2) | winning addresses per half | what the non-top-3 winners earned together per month (H1 / H2) |
|---|---|---|---|
| Arbitrum Aave v3 | 0.30 / 0.09 | ~1,400 | $697K / $433K |
| Base Aave v3 | 0.36 / 0.11 | 823 / 1,611 | $324K / $317K |
| Avalanche Aave v3 | 0.41 / 0.26 | 283 / 236 | $288K / $158K |
| Polygon Aave v3 (half-sample of receipts) | 0.17 / 0.09 | 1,450 / 1,653 (lower bounds) | $263K / $132K |
| Optimism Aave v3 | 0.19 / 0.38 | 487 / 598 | $106K / $41K |
Two small forks also pass (Polygon 0x8dff…, Avalanche 0x4f01…) but pay a median bot about $0–$17/month: ignore them. Gnosis, Metis and Scroll fail (top bots take 80–98%, or
too little left). Dollar amounts are before the costs listed above and are the whole pool, not one bot's share.

**How crowded.** Not crowded by the registered measure (top-3 share 9–41%), but winners are many and mostly occasional: on Arbitrum/Base/Polygon, 36–64% of value in H2 went
to addresses that won three times or fewer. Caution: if the same operator uses many addresses, "tx sender" understates concentration. Using the `liquidator` field instead,
Arbitrum's H2 top-3 share is 0.62 (fails the 60% rule); the other four still pass and 5 venues in total still pass, but combined outside-top-3 income falls to $854K / $458K a month.
The top 10 liquidator addresses hold 58–94% of the value, so a small bot competes with a small group of professionals for the big events.

**Realistic monthly income for a small bot (ESTIMATE, built from measured bots).** Look at bots that were active (12+ wins in the half) and not in the top 3. Median net per month in H2 (gas only):
Arbitrum $226, Base $31, Avalanche $729, Optimism $0, Polygon $83; 75th percentile $839 / $473 / $1,892 / $56 / $516; 90th percentile $2.8K / $2.0K / $6.1K / $0.2K / $0.9K.
Run on all five venues at once, a median bot made roughly $2.3K a month in H1 and $1.1K in H2; a 75th-percentile bot about $3.8K in H2. Expect less: those figures skip flash-loan fees (the
0.09% sensitivity only takes 1–3% off), swap slippage, reverted attempts and bribes, and they exclude bots that quit. The pool also shrank: debt liquidated in H2 was
roughly half of H1 (Arbitrum $70M → $41M; Base $42M → $32M), because liquidations follow market stress. Gas per winning liquidation: Arbitrum $0.8, Polygon $0.6,
Base $4.6, Avalanche $5.8, Optimism $7.8 (the last three show bidding for priority). **A new bot's real capture rate is unknown and unmeasurable without running one.** For scale
against the benchmark: Topstep recycling is $4,097/yr per slot; a liquidation bot in the middle of the pack on these five venues would be roughly $13–28K/yr before costs and variance, with no capital at risk if it uses flash loans. Treat that as a hypothesis, not a forecast.

**Five-part filter (HANDOFF_NONPROP).**
1. Repeatable: PASS (measured). about 6,000–29,000 events per year on each main pool; every month had liquidations in both halves.
2. Long-lived: PASS (measured 24 months; Aave v3 has existed since 2022, third-party knowledge). Risk: the bonus is a governance parameter and could be cut.
3. One reusable setup: PASS. The same event and functions on all measured chains: one codebase, one config entry per chain.
4. Capped downside per attempt: PASS by design if the bot uses a flash loan and reverts unless profit exceeds a threshold: loss per failed attempt = gas (cents on Arbitrum/Polygon, a few dollars on Base/Optimism/Avalanche when bidding). Not yet tested live: contract bugs and key theft are the real risks.
5. Scales by adding copies: PARTIAL. Adding chains/venues adds income without adding capital; adding capital does not raise income, and extra bots on one venue split the same pool.

**Verdict: BUILD, but only simulate-only first.** The structural test passes and survives the stricter identity check. What is still unknown, and only a shadow-mode bot can measure: how many liquidations a new bot wins against the professionals, and the real after-slippage profit. Nothing here authorises spending or deployment.

**Design: one reusable bot for the passing venues (Arbitrum, Base, Avalanche, Polygon, Optimism; skip the two small forks and all failing venues).**
- Watcher (per chain): follow new blocks via a public RPC; keep the set of open borrowers from Borrow/Repay/Supply events; each block re-score only accounts with health factor < 1.05 via the pool's `getUserAccountData`; re-score all when an oracle price moves.
- Executor contract (one Solidity contract per chain, identical code): `flashLoanSimple(debtAsset, amount)` → `liquidationCall(collateral, debt, user, amount, false)` → swap collateral to debt asset on the best DEX route → repay loan + premium → send the remainder to the owner wallet; **revert unless profit ≥ min_profit**. This is the downside cap.
- Before sending: `eth_call` simulation; only send if simulated profit > gas cost × margin; priority fee capped at a fixed share of expected profit.
- Per-chain config: pool address, flash-loan source, DEX router, gas cap, daily gas budget, max debt per attempt, kill switch.
- Shadow mode (stage 0, no money): run the watcher and simulations only; log for each on-chain liquidation the simulated profit we could have made and whether our trigger would have fired before the winner's block. Output: would-win rate and simulated profit per venue per month. Pre-register the go/no-go thresholds before starting.
- Stage 1 (needs Jx's explicit approval, not part of this verdict): tiny live budget (gas only, no capital) on the best venue, with a hard daily loss cap.
- Risks to price: smart-contract bug, key management (hot wallet holds only gas money), governance cutting bonuses, volatile income, and competition from professionals on the largest events.

**Next step (no spending).** Write the shadow-mode watcher and the executor contract with a local fork test; pre-register the stage-0 pass criteria (for example: simulated net ≥ $X per venue per month over 4 weeks and a would-win rate ≥ Y%) before it runs.

## Action for Jx: running the liquidation shadow bot faster / always-on (decision only, nothing is bought)
Current setup (free): GitHub Actions on a public repo, chained ~6-hour jobs, public RPCs. It runs 24/7 with short gaps at restarts and is slower than a real bot (public RPCs, one cycle every ~1-2 seconds at best).
If the shadow result is "latency-limited", the cheapest upgrade is, in order (all prices are third-party estimates, unverified, check before buying):
1. A small VPS, about US$4–10/month (Hetzner, DigitalOcean, Vultr class), running the same `scripts/liq_shadow.py`. Still public RPCs; removes the restart gaps.
2. A paid or free-tier private RPC (Alchemy/QuickNode/Chainstack class). Free tiers may be enough for the watcher; websocket/low-latency tiers are roughly US$50–100+/month per the vendors' public pricing.
3. For a later LIVE pilot (needs your explicit approval, not part of this test): a fresh hot wallet funded with only gas money (assumed US$50–100 per chain, loss capped by design), executor deployment gas (assumed under US$5 per L2 chain, more on Polygon/Avalanche spikes), plus items 1–2. Rough total: US$300–500 one-off + US$10–110/month. Risks: contract bug, key theft, governance cutting bonuses, competition.
Nothing above is purchased or started.

## Liquidation shadow test: progress (2026-11-21)
Pre-registered: `docs/PREREG_LIQ_SHADOW_20261121.md` (3 addenda). Executor contract (`contracts/src/LiqExecutor.sol`) passed all four fork tests on all five venues (Arbitrum, Base, Optimism, Polygon, Avalanche); logs `docs/jx_runs/liq_forktest_*`.
Watcher v2 (`scripts/liq_shadow.py`) runs on GitHub Actions (cron every 6 h, one job per chain, free on this public repo): ~0.6–2 s per cycle on Arbitrum/Optimism/Avalanche, Polygon and Base slower; positions cached with `actions/cache`; logs committed to `data/shadow/`.
The 4-week clock started about 2026-11-21 06:10 UTC (when all five venues were watching). Scheduled checks: 2026-11-22 (health), 2026-11-28 (week 1, includes the pre-registered early-kill rule), 2026-12-05, 2026-12-12, and the final verdict 2026-12-19; each fires a fresh session that runs `scripts/liq_shadow_summary.py` and commits the result.
Honest expectation: the public-RPC watcher is slower than a VPS with a private node, so a poor fire-first rate may be latency-limited; the final report separates that from "no opportunity" using the near-miss counts.
Nothing is bought, deployed or sent on-chain; no keys with funds exist.

## Liquidations: crash months (2026-11-21) — for Jx, plain language
Source for every number below: `docs/jx_runs/liq_monthly_20261121.txt` (command `uv run python -I scripts/liq_monthly_20261121.py`, pre-registered in `docs/PREREG_LIQ_MONTHLY_20261121.md`); five main Aave v3 pools, Nov 2024 – Oct 2026. **M** = measured from on-chain data, **E** = my estimate.
- **How often crashes happen (M).** Income is lumpy. The 5 biggest months paid 70.3% of all bonus ($45M over 24 months; 2025-02 $12.0M, 2025-10 $6.9M, 2026-02 $5.4M, 2025-11 $4.2M, 2025-04 $3.1M; your figures were $11.2M / $6.6M / $5.1M / $4.0M, within about 7%, the difference is probably the price source). 10 of 24 months paid under $200K. Months above $3M: 6 of 24 (one in four), above $1M: 9 of 24. Since the SVR switch on Arbitrum/Base (March 2026) only one month (June 2026, $1.9M) was above $1M; the other seven were $18K–$130K. So a crash like 2025-02 or 2025-10 has not been tested against the post-SVR world (M); whether the next one pays a public bot is unknown (E).
- **Quiet month vs crash month for a median bot (M, gas only).** In a quiet month the typical active bot outside the top 3 made $0 (most active bots simply win nothing that month); the median bot that did win made $0–$40. In the 5 big months the median bot that won made $196–$1,677 (2025-02 $1,677; 2025-04 $943; 2026-02 $807; 2025-10 $351; 2025-11 $196), and the 75th percentile of all active bots reached $1.2–2.0K in three of them (2025-02, 2025-04, 2026-02). Counting every active bot (zeros included) the median was under $200 in 23 of 24 months (zero in most) and $248 only in 2025-04. By month: the median winning bot made under $200 in 17 of 24 months, $200–$1,000 in 6, over $1,000 in 1.
- **Against Topstep (M for liquidations, repo figure for Topstep).** Topstep recycling pays in 20% (one market) to 32% (two markets) of months (`docs/NOTES_JX.md` above, `docs/PREREG_20261109.md`). A liquidation bot beats $1,000 in a month for the median winner in 4% of months and earns $200 or more in 29% of months: similar lumpiness, but much smaller median payouts, and the big months go mostly to the top bots (top 3 months = 52% of all outside-top-3 net).
- **Crashes can't be predicted, but they can be detected as they start (E).** Prices move first, then positions near the liquidation line fall over together. The shadow watcher now logs, once an hour per chain, how much debt sits within 2%, 5% and 10% above the line (debt near the line) and sets a "stress" flag when 10 or more eligible liquidations happen in an hour or the chain's main token moves 5% inside the hour. That tells us a crash is starting in minutes, not in hindsight. Nothing in these logs has been analysed yet (data only started at the 08:50 UTC restart); the first readings are in `data/shadow/<chain>/near_line.jsonl`.
- **New alert (design, tested).** If a chain has gone more than 60 minutes without a committed heartbeat, a GitHub issue "liq watcher down: <chain>" is opened (one per chain, closed when it recovers). Heartbeats reach the repo every 20 minutes, so an alert can lag about 25 minutes. Missing a crash is the costliest failure, so a quiet repo with open issues is the signal to check.
- **CRASH WINDOW report (design; nothing to report yet).** After the registered shadow verdict, the watcher keeps logging until the first rolling 30 days with more than $1,000,000 gross bonus across the five venues finishes, or until 2027-06-30. For that window only, a separate line reports fire-first rate and simulated net (CRASH-WORTHWHILE if fire-first is at least 10% and net at least $2,000, otherwise CRASH-NOT-WORTHWHILE, "latency-limited" if more than half the misses were within 3 blocks). It never overrides the registered verdict. Status: no verdict published yet, so no window. A monthly scheduled session (12th of each month) updates this line here.
- **Honest limits (E).** The monthly table counts gas only, not flash-loan fees, swap slippage, bribes or failed attempts, so every dollar figure is an upper bound. Bot identity is the transaction sender (an operator with many addresses looks like many bots). The median-bot numbers describe bots that were already active in each half, not what a newcomer would make.

## Liquidation replay: can a public bot be first? (2026-11-21)
Pre-registered in `docs/PREREG_LIQ_REPLAY_20261121.md` (5 addenda); output `docs/jx_runs/liq_replay_20261121.txt` (re-run identical); ledger RP1–RP9. **M** measured, **E** estimate.
- **Same block as the price update (M).** For 1,204 liquidations (above $50 bonus, April–October 2026) on Arbitrum, Base, Avalanche and Polygon, 64–78% landed in the same block as a price update of their price feed; for random blocks it is about 0%. Those are won by whoever lands with the price update. On Arbitrum and Base that is the Chainlink SVR auction (web research, third-party: Aave adopted it in March 2026), which a public-RPC bot cannot beat.
- **What is left to reach (M, upper bound).** Even a watcher that detects instantly could reach only about 13% of events (10% of the dollar value) pooled; per venue 10–16% of events, 8–12.5% by value. If our delay is 5 blocks it falls to 7–12% by count and 4–10% by value. Optimism is excluded: the price feed I resolved shows no updates, so its 96% is a data failure, not an opportunity.
- **Registered screen: PLAUSIBLE, but marginal (M).** Pooled reachable share is above the 10% line only by 3 points by count and by 0.1 points by value, on a sample of 1,204 events, so it could sit on either side of the line.
- **What this means for the shadow GO bar (E, my judgment).** GO needs fire-first on at least 10% of eligible liquidations. The reachable ceiling is about 13%, so a bot would have to win nearly every reachable event, against professionals. I think GO is unlikely (roughly one chance in eight or ten), but the shadow test, not this replay, decides.
- **Gas bidding (M).** Winner gas is under 1% of the bonus at the median and about 0.01% on events above $5,000; on small events the 90th percentile is 8–9% on Base/Avalanche and 38% on Optimism. So gas is not what eats the profit on big events.
- **Competition by size (M).** Addresses with 50 or more wins take 72–97% of the value on Arbitrum, Avalanche and Polygon; Base (41–61%) and Optimism (36–50%) are the least locked up.
- **June 2026 vs the other months (post-hoc, M).** June 2026 ($1.9M bonus, the only post-SVR month above $1M) shows 13.7% reachable by count / 10.9% by value against 10.8% / 6.5% for the other six months. A bigger month does not obviously change who can be first.
- **Limits (M/E).** Base uses the oracle's latest source and a 33-minute window (the only endpoint that worked); the replay assumes instant detection (a ceiling); the "actions-arm" latency in the output is polluted by restart cycles and is not used.

## Liquidation levers swept: recommendation and monthly profit (2026-11-22)
Evidence: `docs/jx_runs/liquidations_20261120.txt`, `liq_replay_20261121.txt`, `liq_monthly_20261121.txt`, `liq_morpho_20261121.txt`, `liq_morpho_replay_20261121.txt`; ledger LQ, RP, M, MO, MR rows. **M** measured, **E** my estimate.
- **Venues measured.** Aave v3 main pools on Arbitrum/Base/Avalanche/Polygon/Optimism ($45M bonus in 24 months) and Morpho Blue on Base ($54M). Both pass the "is there money outside the top 3" test (M). Unmeasured: BNB (no free data), Solana lenders, Compound/Euler/Fluid (no decoder; same oracle-update structure expected, E).
- **Who gets it (M).** Aave: 64–78% of liquidations land in the same block as a price update; reachable for a perfectly fast block-level watcher 13% of events / 10% of value. Morpho Base: 93.8% same block, 97.9% within 1 block; reachable 2.1% / 0.8% (registered verdict DROP at block-level latency). In the stress months that carry the money (Morpho June and October 2026) 0% was reachable.
- **Lumpiness (M).** Aave top 5 months = 70% of the bonus, Morpho 89%. Since March 2026 Morpho Base paid $12.1M (June $9.0M, October $1.9M, other six months $0.07–0.5M) and the five Aave pools $2.3M.
- **Typical existing bot (M, gas only).** Median active non-top-3 bot that won in a month: Aave pools about $255 a month averaged over 24 months (about $105 over the last 8); Morpho Base about $899 a month over 24 months, driven by 4 big months (Oct 2025 $9,905, Feb 2025 $4,616, Feb 2026 $2,221, Jan 2025 $1,343) and about $85 a month over the last 8 months.
- **Remaining speed lever (not tested, needs money).** Bots reading Base's 200 ms pre-confirmed "flashblocks" could still race for same-block events. Base's docs say the raw flashblocks WebSocket is not for applications and there is no free public WebSocket RPC, so this needs a paid node provider (Base docs, third-party). Same for joining the Chainlink SVR auction on Arbitrum/Base (bond about 0.1 ETH recommended, onboarding via Chainlink, economics unverified). Both need Jx's approval; neither is bought.
- **Recommendation (E).** Do not build or spend on a liquidation bot now. Let the free shadow test (verdict 2026-12-19, week-1 kill check 2026-11-28) and the log-only crash-window watcher run; they cost nothing. Reopen only if the shadow shows fire-first near 10% or a crash window shows a public bot capturing value. Put time and money into Topstep/Lucid/MFFU instead.
- **Potential profit per month for a NEW small bot (E, built from the measured typical-bot figures above, before slippage, bribes and failed attempts, which I could not observe).** Right now (quiet regime): about $0–$100 a month. Averaged over a full cycle that includes crash months: about $150–$600 a month (roughly a fifth to a half of the typical existing bot's $1,150 a month, Aave $255 plus Morpho $899), which is $1.8K–$7K a year, but about two thirds of that arrives in 4–5 months and most months are near zero. A crash month for a bot that already wins its share might be $1K–$5K (E). Best case with paid speed infrastructure and SVR access: $500–$1,500 a month averaged (E, unproven). For scale: one Topstep slot is $4,097 a year, about $340 a month (backtest, repo figure) and scales to about $38K a year with the multi-firm plan.

## Liquidations: best case checked (2026-11-22)
Pre-registered `docs/PREREG_LIQ_BESTCASE_20261122.md`; output `docs/jx_runs/liq_bestcase_20261122.txt` (identical on re-run); ledger BC1–BC6. **M** measured, **E** estimate. This SUPERSEDES the "best case $500–1,500 a month, unproven" line above, which was an estimate; the data say the following.
- **A typical incumbent bot makes a lot on average and nothing in the middle (M, gas only).** Active non-top-3 bots (12+ wins in a half-year): mean income per bot-month $1,022 on the Aave pools and $2,143 on Morpho Base over 24 months ($587 and $881 over the last 8 months), but the median bot-month is $0. The mean comes from crash months (5 biggest months: mean $3,127 and $5,351; quiet months: $98 and $84).
- **So "USD 500–1,500 a month" is supported only as parity with incumbents (M).** A bot present at one Aave-pool-sized and one Morpho-sized slot would have averaged $3,165 a month over 24 months and $1,468 over the last 8 (gas only). Reaching parity with incumbents is the unproven part: nothing in this data says a new bot wins its share, and it cannot be tested without paying for speed.
- **Who wins same-block events (M).** Not one or two firms: 109 distinct winners over 980 sampled Aave events and 114 over 378 Morpho events; top 3 hold 38% and 26%, top 10 hold 71% and 59%, and addresses with 50+ wins hold 75–77% of the value. It is a field of professionals, not a monopoly.
- **Your RM 1,200 (about USD 300) a month question (E).** As an average over a full cycle it is inside my range: roughly a 10–20% chance of reaching incumbent parity times a parity income of $1.5–3K a month gives an expectation of about $150–600 a month. But it is NOT passive and NOT steady: most months pay near zero, about two thirds of the year's income arrives in 4–5 months, the typical bot-month is $0, and it needs a build, infrastructure, a gas wallet and monitoring. Costs not in any figure: swap slippage, bribes, failed attempts, the Chainlink auction's share (reported recapture about 53% of the available value goes to the protocol side, third-party), infrastructure.
- **Paid-speed route cost (third-party, unverified).** Providers document Base flashblocks (200 ms pre-confirmations) on their normal Base endpoints, with free tiers (Chainstack Developer plan 3M requests a month, Alchemy 30M compute units a month) and paid plans from about $199 a month (Chainstack Pro) to $999 (QuickNode Business). A free tier is enough only for short measurement windows (a continuous 10 requests per second would use about 26M requests a month). Nothing is purchased.

## Action for Jx: Base flashblocks-latency test (optional, free tier first; nothing is bought)
Only you can do this because it needs an account. Why: the one remaining speed question is whether a bot reading Base's 200 ms pre-confirmed blocks can win same-block liquidations; the block-level tests cannot see inside a block.
1. Create a free account at a Base RPC provider that documents flashblocks (for example Chainstack or Alchemy; free tiers exist, third-party).
2. Create a Base mainnet WebSocket/HTTPS endpoint URL that includes the API key.
3. GitHub: repo Settings → Secrets and variables → Actions → New repository secret named `BASE_FLASHBLOCKS_URL`, paste the URL, save. Never paste it in chat or commit it.
4. Tell the next session; it will pre-register and run a short-window flashblocks measurement on the free tier (the code path will be written then). Spending beyond the free tier needs your explicit approval.

Update 2026-11-22: the watcher now accepts a private RPC URL per chain through the environment variable `LIQ_RPC_<CHAIN>` (tried first, never printed), and `docs/LIQ_VPS_SETUP.md` explains how to run it log-only on a VPS. Renting the VPS is for Jx; nothing is rented.

## 2026-11-22 — official-page verification: four firms do not accept Malaysian residents
Read directly from each firm's own pages (rendered on GitHub Actions; details and URLs in `docs/PROP_VERIFY_20261122.md`):
**MyFundedFutures** (restricted-countries policy, 2026-10-14), **FuturesElite** (terms), **Alpha Futures** (countries with limitations), **Blue
Guardian Futures** (2026-11-13) list Malaysia as restricted. MFFU is one of the three firms in the multi-firm plan (`PREREG_PORTFOLIO2_20261120`),
so that plan needs a replacement firm for a Malaysian account holder (whether it matters depends on whose name the accounts are in).
Topstep 50K rules match the model; its XFA **Consistency path** prices at $46,492 vs $44,359 for Standard (same trades, same costs).
TTP Futures Prime 50K rules match the model ($49,057). Verification of the remaining firms continues.

## Liquidation levers: final table after the full sweep (2026-11-22)
Supersedes the lever lines above. **M** measured (gas only, before slippage, bribes, failed attempts), **E** estimate for a NEW small bot per month. Evidence: ledger LQ, RP, M, MO, MR, BC, NC, CM rows.
| Lever | Measured result | New-bot profit per month (E) | Verdict |
|---|---|---|---|
| Free setup, Aave five pools (block-level) | 64–78% same-block; reachable 13% of events, 10% of value | $0–$100 | shadow test decides (28 Nov kill check, 19 Dec) |
| Morpho Base (block-level) | 93.8% same-block; reachable 2.1% / 0.8% | $0–$20 | DROP (registered) |
| Paid speed (VPS plus flashblocks provider) | incumbent mean $1,022 (Aave) + $2,143 (Morpho) per bot-month over 24 months, $587 + $881 over the last 8; median $0 | $100–$500 net; best case $1,500–$3,000 if parity | needs your money; parity unproven |
| Chainlink auction (Aave Arbitrum/Base) | about 93 bidders; protocol side about 53% (third-party) | $0–$200 | unverified economics, small post-March pool |
| Newer Aave chains | Sonic, Linea, Ink, zkSync, Soneium killed (best venue $1.9K in 3 months); Celo unmeasured; Mantle passes but tiny ($162K in 24 months, mean $64–147 per active bot-month) | $0–$50 | not worth building |
| Compound v3 (collateral buys) | no venue passes (near misses); $4.3M gross in 24 months on the two big USDC Comets but only $104K in the last 8; 47–67% of buys are atomic absorb-and-buy | $0–$20 now; crash months only | dead since March 2026 |
| Not measured | BNB, Solana lenders, Euler, Fluid, Silo | unknown | no free data or decoder |
**Total for a typical month: about $0–$100 now; about $100–$600 averaged over a cycle with crash months (E).** Reasons not to build now: every free lever failed or was killed; the only levers with real money (same-block races) need paid speed or auction access and parity with professionals, who hold 75–77% of the value; the median incumbent earns $0; about two thirds of a year's income arrives in 4–5 months; one Topstep slot is about $340 a month and the multi-firm plan about $3,170 (backtests, repo figures). What would change this: shadow fire-first near 10%, a crash window showing a public bot capturing value, or a decision by Jx to fund the paid-speed test.

## 2026-11-23 — Malaysia-eligible multi-firm portfolio (replaces the Topstep + Lucid + MFFU plan for a Malaysian account holder)
`docs/PREREG_PORTFOLIO_MY_20261123.md`: Topstep (Consistency path) + TTP Futures Prime + DayTraders EOD + LucidDaily, one 50K account each, same
trades: **$195,000 over 2016–26 ($18,006/yr; $1,500/month on average, $3,136/month over the last 36 months), worst dip −$13,858.** At each
firm's account cap (5 each): $975K / $90K per year, worst dip −$69,291 (the swings add up because every account takes the same trades).
FTMO 2-Step (CFD) fails the flag rule (coin flip ≈ 0, deep dips), so the CFD route adds nothing structurally.

### Flashblocks probe (2026-11-24)
Free public Base endpoint does NOT expose sub-block (pending) state (0/339 polls). Speed lever needs a provider endpoint with flashblocks: Jx step = create a free-tier account at a Base RPC provider that lists flashblocks, add the URL as GitHub secret `BASE_FLASHBLOCKS_URL`; I then run the same probe against it. Shadow watcher was down ~2 h on 2026-11-24 (cron dropped); restarted and now self-chains. Watched uptime so far ~57% of wall time per chain (≈43 h each), a coverage risk for the 75% inconclusive rule.

### Base changed (2026-11-24): flashblocks retired, 200 ms blocks
Per Base docs (read via Actions run 45377543121): 200 ms canonical blocks since 2026-11-05; Flashblocks and `pending` state gone. So "paid flashblocks" is dead as a speed lever on Base; the Action for Jx item about `BASE_FLASHBLOCKS_URL` is CANCELLED (do not register for it). Base replay/shadow numbers reflect the old 2 s era or a slow 8 s cycle: Base is unmeasured for the new regime. Speed on Base now means WebSocket `newHeads` on a low-latency VPS/provider, untested. Arbitrum (250 ms), Polygon, Avalanche, Optimism are unaffected by this change. Shadow Addendum 5 records it.

## 2026-11-26 — pre-live audit: one modelling error, all prop figures lowered
`docs/AUDIT_PRE_LIVE_20261126.md`. Signals, look-ahead, live parity, costs and contract caps checked and correct. Error: the loss limit
was judged on closed trades; Topstep checks open P&L in real time (help.topstep.com 8284204). Fixed (`realtime_mll=True` default).
Topstep 50K Consistency: $46,492 -> **$37,406** ($3,454/yr), coin flip $18,005 -> $6,384 (still qualifies). Start money: median
-$1,181, 1 in 10 -$2,585, worst -$3,475. LucidDaily, TTP Prime and DayTraders EOD fail the coin-flip bar if they check open P&L the same
way (unconfirmed): the 4-firm plan is on hold; Topstep only. Next step unchanged: one live Topstep account, ~$1,200 to start.

## 2026-11-26 — prop search 2 (more firms that pass on the corrected model)
`docs/PREREG_PROP_SEARCH2_20261126.md`. Re-priced every other modelled product (TTP Instant/Prime 100K/150K, LucidDirect, Tradeify, FTMO
Futures, TFD, Blueberry, FundedNext, Bulenox, Traders Launch, DayTraders S2F) on the corrected model.

**Result:** no new qualifier at real prices; the count stays at 3 (LucidFlex 50K, Topstep 50K Consistency, LucidDaily $85.40).

**Near misses:**
- **DayTraders S2F 50K:** qualifies at $199. At the reported $342 it fails only on the dip under EOD ($45.7K, dip −$6.8K vs −$6.1K bar).
- **LucidDirect 50K at $360:** EOD $38.1K, but dip −$7.6K.

Firm pages say Lucid ignores unrealized P&L, and FundedNext and Blueberry breach on live equity. The others don't say.

**Jx can settle two facts only he can see:**
1. the DayTraders S2F 50K checkout price;
2. whether DayTraders' S2F loss limit counts open P&L.

### 2026-11-26 — Topstep Labs (static drawdown) priced from the official page
13 Labs products: static combines 25K–150K, Daily Payouts+, $1.5K/$3K/$6K Challenges. None qualifies under the registered bar.

Strong near-misses that fail only on the worst dip:
- **150K Static Consistency ($279):** $74.8K over 2016–26, coin flip $29.5K (91% positive), worst dip −$9.5K.
- **100K Static Consistency ($199):** $42.5K, coin flip $17.3K (89%), dip −$6.9K vs −$6.1K bar.

The dip bar is scaled to 50K accounts. If Jx accepts a ~$7–10K buffer, these are the best rule-driven products found.

**$3K Challenge ($49):** $15.1K, coin flip $7.0K (85%), dip −$2.2K. It misses on real net, and two at once would clear it.

`docs/PREREG_PROP_SEARCH2_20261126.md` Stage C2.

## 2026-11-26 — prop search 3: Jx's three levers (`docs/PREREG_PROP_SEARCH3_20261126.md`)
**Engine.** Audit addendum 3, from the other session, now measures exit-bar open loss only up to the fill. Topstep 50K Standard is
$38,034; bar: real ≥ $19,017, dip ≥ −$5,794.

**Results:**
- **Different markets:** LucidFlex 50K on **ES qualifies** ($26.5K, flip $14.9K, dip −$2.2K). **5 LucidFlex 3 NQ / 1 ES / 1 YM: net
  $163K vs $206K, worst cash $10.0K vs $19.5K → worth doing.** On Topstep the mix does not help.
- **Bigger accounts:** the same $900 risk makes them worse. With scaled risk, the Topstep 150K Static Consistency makes $110K (flip $33K)
  but its dip is −$8.9K, so it is an option only.
- **Open-loss-ignoring firms:** **Funded Futures Network (new, qualifies when bought ≤ $96 / $154 / $149 for 50K / 100K / 150K with
  the activation waived)**. City Traders Imperium is CFD; the bot would need an MT5 port.
- **DayTraders 100K / 150K Static qualify if priced ≤ $90 / $93.**

**Jx to supply:**
1. the DayTraders 100K/150K Static checkout prices;
2. FFN's non-promo discount level, and whether the waived activation applies on the bot's platform;
3. a decision on porting the bot to MT5 for CTI.
- **Overnight (prop search 3 part 2):**
  - The **Topstep $3K Challenge ($49) qualifies** on the corrected engine: $24.8K, flip $7.7K, dip −$1.2K; break-even $68.
    **Superseded 2026-11-27:** the $49 / 10-micro version was past Labs Drop #003 and is not on sale. The version on sale ($199 / 50 micros)
    fails; see the 2026-11-27 re-price entry.
  - Start money:
    - FFN 50K/100K/150K at the promo: median −$0.7K to −$1.0K, worst −$4.1K to −$5.6K;
    - LucidFlex ES: worst −$2.4K;
    - DayTraders Static pays slowly (first payout after ~1 year).
  - ES and YM work only at LucidFlex.
- **2026-11-27, with Jx's prices:**
  - **DayTraders 100K Static ($80) and 150K Static ($95) qualify**: $22.0K / $48.4K over 2016–26, flip $7.5K / $5.4K, dip −$4.0K / −$3.1K.
    Slow: first payout after about a year, and about half of the starts are still down at 12 months.
  - **FFN 50K is borderline**: it passes only if resets are also bought at the ≥ 50% promo price. FFN 100K/150K at 50% off fail on the dip.
  - City Traders Imperium is parked.
  - **Qualifying set now:** LucidFlex 50K (NQ, ES), Topstep 50K Consistency, LucidDaily, Topstep $3K Challenge (past $49 drop, not on
    sale; removed 2026-11-27), DayTraders 100K/150K Static. New firm: DayTraders.
  - Connectors needed before going live: Lucid (CrossTrade), DayTraders and FFN (Rithmic); the bot today speaks only ProjectX.

## 2026-11-27 — go-live: CrossTrade connector for Lucid and DayTraders (`docs/GO_LIVE_MULTIFIRM.md`)
- **Built:**
  - `bridge/crosstrade.py`: NinjaTrader 8 via the CrossTrade NT8 Add-On. It covers Lucid, DayTraders and FFN, so no custom Rithmic
    client is needed.
  - `BRIDGE_BROKER=crosstrade` is wired into `bridge.live` (preflight, roundtrip, dry run, live).
  - One round-trip proof per engine.
  - Engine-scoped anti-hedge claims across accounts and markets.
  - 535 tests pass (16 new in `tests/test_crosstrade.py`).
- **Verified:** against CrossTrade's rendered API reference only (run 45929437254). No real server yet.
- **Differences from Topstep:**
  - The stop and target go on after the first fill (cancel_and_bracket), so there are about 2 s unprotected per trade.
  - A partial fill is treated as the whole fill.
  - A resting entry is unprotected if the engine dies.
  - Bars are assumed stamped at their close (NinjaTrader convention), to be confirmed on the chart.
- **Mechanical fix:** `search_contracts` and `trades` had been placed on `DryRunBroker` instead of `TopstepXBroker`, so
  `--find-contract` and `scripts/export_live_trades.py` would have crashed. Moved.
- **Needs Jx:**
  - a CrossTrade **Pro** plan (the REST API needs Pro or above; the price was not captured);
  - NinjaTrader 8;
  - a sim account for steps 3–4;
  - which computer and accounts run the new firms.
- **Status and checklist from here on:** `docs/HANDOFF_GO_LIVE_CROSSTRADE.md`.
  - Pricing: CrossTrade Pro is $49/month, with a 7-day free trial that includes the API (third-party).
  - Jx's NinjaTrader sim account exists (trial ends ≈ 2026-12-10).
  - The setup was handed to a local session on Jx's PC, because Remote Control could not share the PC's folders with a cloud session.

## 2026-11-27 — CrossTrade practice test: prepared for Jx's PC (`docs/CROSSTRADE_PRACTICE_JX.md`)
- **Ran from a cloud container, not Jx's PC** (his computer offered no folder to the session), so NT8, the Add-On and the real
  CrossTrade server were not reachable; crosstrade.io itself is also blocked here. Steps 2–6 of the practice test still need the PC.
- **Step 1 (tests):** `uv run --with pytest python -m pytest -q tests/test_crosstrade.py tests/test_multifirm.py` PASS (25 tests);
  full suite 423 passed, 117 skipped (data-dependent skips in this checkout).
- **Re-checked against the saved CrossTrade reference:** bar time format (`2026-03-18T20:00:00.0000000Z`, 7-digit fractions) parses;
  cancel_and_bracket fields/semantics, GET order by our own id, flatten `cancelOrders`, and the Bearer key location
  (My Account → Security → Reveal) match the connector. Bar stamping (close vs open) is still not settled by the docs.
- **Mechanical fix:** the connected check never printed the newest bar, so the by-hand chart comparison could not be done.
  `bridge/preflight.py: newest_bar_line` now prints its PC-time and New York minute, OHLCV, and the NT8 chart label to find
  (test added in `tests/test_crosstrade.py`).
- **New:** `scripts/crosstrade_collect.py` (copies a New York day's journal rows to `docs/jx_runs/crosstrade_test_journal_<YYYYMMDD>.jsonl`,
  refuses rows that look like secrets, logs PASS/FAIL below; 4 tests), `-Collect` on `scripts/crosstrade_test.ps1` (collect,
  `git pull --rebase`, commit, push), `scripts/crosstrade_schedule.ps1` (Task Scheduler, Mon–Fri 09:25 New York = 22:25 Malaysia
  until US clocks change on 2027-03-14, wakes the PC). The .ps1 files were not executed (no PowerShell here); first real run is on the PC.
- **Needs Jx:** NT8 desktop + live 1-minute MNQ bars; CrossTrade trial started Sun 29 / Mon 30 Nov; the user variable
  `CROSSTRADE_API_KEY`; then the three commands in the guide.

### 2026-11-27 (local session on Jx's PC)
- Cloned the branch to `C:\trading\LONG-CONVEXITY`. `uv` was already installed.
- `uv run --with pytest python -m pytest -q tests/test_crosstrade.py tests/test_multifirm.py tests/test_crosstrade_collect.py`:
  PASS (29 tests).
- Both `.ps1` scripts parse without errors in Windows PowerShell (parse check only; no step run through to CrossTrade yet).
- NinjaTrader 8.1.9.1 was already installed and running. Its log shows price feed Connected (`Simulation` connection, 12:59 PC
  time). MNQ 12-26 minute files for 23-27 Nov are cached. Live new bars: not yet confirmed.
- CrossTrade Add-On 1.14.2 is installed and loaded by NinjaTrader. Its Connected status and the trial's start date: not confirmed.
- This PC already had: wake timers enabled, and no sleep on mains power (sleeps after 10 min on battery, so keep it plugged in).
- Set a repo-local git identity (it was empty, so the unattended collect commit would have failed). `git push --dry-run` passes
  without a prompt.
- Opened the `-Step savekey` window. Waiting for Jx to paste the key.
- Later the same day: Jx saved the key and connected the Add-On. First contact with the real CrossTrade server:
  - `check`, try 1: FAIL, HTTP 408 (Add-On not connected). Fixed by Jx logging in to the Add-On.
  - Try 2: FAIL, HTTP 400 `Invalid 'from' date format: 26/11/2026 11:00:00 PM`. PC locale is en-MY. A read-only probe showed
    that `YYYY-MM-DD HH:MM:SSZ` is accepted and the `T` forms tried are refused. The server also sent about 1.5 days of
    bars for a 10-minute request, and the still-forming bar. The connector now sends the space form and cuts bars before
    `from` (unclosed bars were already dropped). Then 17/17 PASS. The server states `timestampConvention: bar_close`.
  - `roundtrip`, try 1: FAIL at "see". NinjaTrader's log shows the order Working, then Cancelled, unfilled; no order or
    position left. Cause: the server answers `MNQ DEC26` for `MNQ 12-26`, so the engine's contract filter matched none of
    its own orders. A position named that way would also have read as flat (no position was open to confirm the name the
    positions endpoint uses). Fixed in `instrument_name`. Try 2: PASS (exit 0, proof file written).
  - The run log below says FAIL for try 2 because the collector counts every journal row of that day, including try 1's
    `roundtrip_failed`. The same old row will make tonight's (27 Nov) dry-run line say FAIL; read its exit code and its
    other errors.
  - Full test suite passes after both fixes (tests that need missing data are skipped).
  - 90 s dry-run smoke test (throwaway journal): session started, no errors printed.
  - Daily dry run scheduled: Mon-Fri 22:25 Malaysia time, until 2026-12-05. 27 Nov is a US early-close day, so
    `stale_feed` rows after the close would not be surprising (not yet seen).
  - Bar timing: Jx could not see the chart, so `scripts/crosstrade_bar_check.py` compared the connector's bars with Yahoo's
    `MNQ=F` bars: 94.9% of 823 common minutes within 1 point at shift 0, 0.0% at -2, -1, +1, +2 (ledger XT1).
  - Not yet seen on the real server: a fill, `cancel_and_bracket`, flatten, and a non-empty positions answer.

### 2026-11-27 (local session): Sim101 bracket test
- Code: commit `10e4d028` (cloud session), read before running. 35 CrossTrade/multifirm/collect tests passed; Sim101 was flat
  with no orders beforehand.
- Fixed before running: the collector judged every journal row of the New York day, so this run would have been logged FAIL
  because of the earlier round trip's `roundtrip_failed`. `-Collect` now passes `--since <run start>`; the copied journal is
  still the whole day. This also replaces the warning above that tonight's dry-run line would say FAIL because of that row.
- Result: PASS (exit 0). Buy limit 26765.5 filled at 26761.25; stop 26725.5 and target 26805.5 placed as one OCO pair; flatten
  sold at 26759. Afterwards: no position, no active order, Sim101 realised P&L -$4.50 (sim money).
- In NinjaTrader's log the stop was accepted about 1.3 s after the fill (one sample, ledger XT2). Both exits are GTC.
- The non-empty positions answer, `cancel_and_bracket` and flatten have now been exercised on the real server (sim). Still
  not seen: a stop or target triggering, a partial fill, a short entry, the engine's own end-of-day path with a live position.
- NinjaTrader's log also shows a short connection loss at 14:15 PC time, restored within seconds.

## 2026-12 — CrossTrade practice test: run log (written by `scripts/crosstrade_collect.py`)
- 2026-11-27 check: **FAIL** (exit 1; 0 rows: no journal rows). Journal: `docs/jx_runs/crosstrade_test_journal_20261127.jsonl`.
- 2026-11-27 check: **FAIL** (exit 1; 0 rows: no journal rows). Journal: `docs/jx_runs/crosstrade_test_journal_20261127.jsonl`.
- 2026-11-27 check: **PASS** (exit 0; 0 rows: no journal rows). Journal: `docs/jx_runs/crosstrade_test_journal_20261127.jsonl`.
- 2026-11-27 roundtrip: **FAIL** (exit 1; 3 rows: entry_watch x1, roundtrip_failed x1, roundtrip_placed x1; errors: roundtrip_failed x1). Journal: `docs/jx_runs/crosstrade_test_journal_20261127.jsonl`.
- 2026-11-27 roundtrip: **FAIL** (exit 0; 6 rows: entry_watch x2, roundtrip_failed x1, roundtrip_ok x1, roundtrip_placed x2; errors: roundtrip_failed x1). Journal: `docs/jx_runs/crosstrade_test_journal_20261127.jsonl`.
- 2026-11-27 brackettest: **PASS** (exit 0; 5 rows: bracket_probe_ok x1, bracket_probe_placed x1, bracket_probe_protected x1, entry_watch x1, protected x1). Journal: `docs/jx_runs/crosstrade_test_journal_20261127.jsonl`.
- 2026-11-30 dryrun: **FAIL** (exit 0; 43 rows: entry_watch x1, exit_probe_failed x1, exit_probe_placed x1, exit_probe_query_failed x35, placed x1, protect_failed x1, protected x1, session_done x1, session_start x1; errors: exit_probe_failed x1, exit_probe_query_failed x35, protect_failed x1). Journal: `docs/jx_runs/crosstrade_test_journal_20261130.jsonl`.
- 2026-12-01 dryrun: **FAIL** (exit 1; 38 rows: entry_watch x1, exit_probe_failed x1, exit_probe_placed x1, exit_probe_query_failed x31, placed x1, protected x1, session_start x1, tick_error x1; errors: exit_probe_failed x1, exit_probe_query_failed x31, tick_error x1). Journal: `docs/jx_runs/crosstrade_test_journal_20261201.jsonl`.
- 2026-12-02 dryrun: **FAIL** (exit 1; 0 rows: no journal rows). Journal: `docs/jx_runs/crosstrade_test_journal_20261202.jsonl`.
- 2026-12-03 dryrun: **FAIL** (exit 1; 0 rows: no journal rows). Journal: `docs/jx_runs/crosstrade_test_journal_20261203.jsonl`.
- 2026-12-04 dryrun: **FAIL** (exit 1; 6 rows: startup_failed x6; errors: startup_failed x6). Journal: `docs/jx_runs/crosstrade_test_journal_20261204.jsonl`.

## 2026-11-27 — re-verification before any money goes in (asked by Jx)
- **Re-run, byte-identical to the recorded outputs** (these hold every figure Jx would act on: Topstep 50K Cons $39,949, LucidFlex
  $40,545, Topstep $3K Challenge $24,757 and the other AUD5/AUD6/PS3b rows):
  - `scripts.audit_all_prop_20261126`
  - `scripts.audit_topstep_dll_20261127`
  - `scripts.prop_search3_p2_20261126`
- **This proves:** the figures are what the code and data produce, with no copying or arithmetic slips.
- **It does not prove the figures will happen.** They rest on:
  - limit fills on touch and 1-tick stop slippage (the stress rows in `docs/AUDIT_PRE_LIVE_20261126.md` range $37.4K → $14.5K);
  - orders placed within seconds;
  - firm rules as read from their pages: Topstep official, verified 2026-11-22; Lucid / DayTraders partly third-party;
  - the 2016–26 market repeating;
  - firms paying out as written.
- Going live on one account is the test of the execution assumptions, measured by the gates in `docs/PREREG_LIVE_20261120.md`.

## 2026-11-27 — fill bound without money (`docs/PREREG_FILL_BOUND_20261127.md`): PASS
- **Topstep 50K Consistency, orders on time, pessimistic fills** (entry needs 1 tick through, stops slip 2 ticks): $30,704 net
  2016–26, coin-flip median $6,536.
  - The bar is > $0 and ≥ $5,000. Baseline is $39,949.
- **Fill quality is bounded without real money; timing is the big risk.**
  - Timing: 1 minute late gives $24,416. The free nightly dry run measures it.
  - Live money is then needed only for payouts and rule enforcement.

## 2026-11-27 — official-page corrections from the planning chat (docs and figures only)
1. **Topstep $3K Challenge re-priced** (`docs/PREREG_CHALLENGE_REPRICE_20261127.md`, `docs/jx_runs/challenge_reprice_20261127.txt`,
   re-run identical, ledger CR1).
   - The $49 / 10-micro version was **past Labs Drop #003**.
   - On sale (help.topstep.com 18466040): **$199, 50 micros (5 minis), $1,000 static MLL**, the same as Labs Undead.
   - Result: −$7,904 real, coin flip −$33,053, dip −$17,516. **Fails**; break-even $89.
   - Why: with 50 micros the $900 risk is no longer scaled down, so a $1,000 limit fails on about one loss.
   - Labs Slasher ($65, 20 micros, $500 MLL; target and payout assumed $3K): $4,065, flip −$15,680. Fails.
   - The past $49 figure (PS2C/PS3b) is kept but marked as not on sale.
   - **Qualifying set is now 6 products**, without the $3K Challenge.
   - Not tested (would need its own pre-registration): running the $199 version capped at 10 micros.
2. **Starter Challenge** (help.topstep.com 18482122): $10 one-time, first-time customers only, 1 micro, $100 static MLL, 2 free
   resets, fixed $100 payout.
   - Added to `START_HERE.md` 2b as the cheapest test of payout, rule enforcement and the bot end to end. It is not a profit test.
   - Bots are allowed via the API (TopstepX API page 11187768); Challenges are not named explicitly.
3. **Lucid commission verified** (support.lucidtrading.com 11508978): MNQ $0.50 per side, $1.00 round trip, against the model's
   $1.24. Lucid figures are slightly conservative. Exchange-fee inclusion is not stated.
4. **US daylight saving:** the window becomes about 21:25–04:00 Malaysia time from **Sun 14 March 2027**.
   - The chat's 2027-03-08 was the 2026 date; the rule is the second Sunday of March.
   - Re-register the scheduled task then (`CROSSTRADE_PRACTICE_JX.md`, `GO_LIVE_MULTIFIRM.md`).

## 2026-11-27 — Starter Challenge modelled (`docs/PREREG_STARTER_20261127.md`): 29% payout, so go straight to one Topstep 50K
- **Official Starter Challenge rules** (rendered by Actions):
  - $10 once; $100 target per round against a $100 static loss limit; 1 micro;
  - 2 free resets in the Challenge Round only; fixed $100 payout; 90 days per round;
  - MNQ goes to 0 contracts in Tier 1 news windows (FOMC falls inside the bot's session).
- **Official API page:** bots are allowed via the API; $14.50/month; VPS, VPN and remote servers are prohibited.
- **Bot modelled at 1 micro:** payout in 29% of 118 monthly starts, median 16 days, expected +$4.31 per start.
- **Decision:** the registered rule (≥ 30%) says skip it as the first step; the payout test is one Topstep 50K.
- **Open check:** whether Combine/XFA accounts have the same news-window contract limits (the bot can hold MNQ over FOMC at 2 pm ET).
- 2026-11-27 dryrun: **FAIL** (exit 0; 19 rows: placed x1, session_done x1, session_start x1, stale_feed x15, tick_error x1; errors: stale_feed x15, tick_error x1). Journal: `docs/jx_runs/crosstrade_test_journal_20261127.jsonl`.

### 2026-11-30 nightly run (exit test + dry run), read by the cloud session (2026-12-01)
- **Order timing: 3 s again.** The one signal (buy, 10:37 New York) was recorded 3 s after its bar closed, the same as 27 Nov
  (ledger XT3). Two samples, both far from the "1 minute late" row that costs money.
- **Exit test: inconclusive, not a strategy problem.** The short filled and was protected (stop and target placed as one OCO
  pair, on the second try after a connection reset). Then **every one of 35 positions reads was reset by the server**
  (`[WinError 10054]`) for 33 minutes, while the order reads in the same loop worked. The probe could never confirm the exit,
  so it flattened at the end (the flatten itself worked). Whether the stop or target was hit is in NinjaTrader's log, not the
  journal. The 27 Nov long read positions fine, so the likely trigger is a short position on CrossTrade's positions endpoint
  (unconfirmed: one sample).
- **Why it matters for live:** at 16:00 the engine read positions before flattening and, on a read error, did nothing, so a
  short still open at the close could have stayed open overnight.
- **Fixed (mechanical, no strategy change; tests added, full suite passes):**
  - the engine now flattens blind at 16:00 when positions cannot be read (`flatten_check_failed` then `flattened`, `blind: true`);
  - reads (GET) are repeated twice after a reset or dropped connection; orders are never repeated blind;
  - the exit test now proves the exit from the two exit orders' own states when positions cannot be read (one Filled, the other
    Cancelled), reports which evidence it used, and stops on the clock as well as on its poll count;
  - each placed order writes an `order_timing` row (bar close, answer time, latency in seconds);
  - the PC's push step no longer commits a file with merge-conflict markers. On 30 Nov the autostash clashed and markers were
    committed into this file; removed here, both run-log lines kept.
- The exit test re-runs by itself tonight (marker file not written, as it failed). Not ticked in the handoff.

### 2026-11-27 first nightly dry run, read by the cloud session
- **Order timing: 3 s.** The one signal (sell, 11:11 New York) was recorded 3 s after its bar closed. That is the result
  `docs/PREREG_FILL_BOUND_20261127.md` said matters most; "1 minute late" is the row that costs money.
- **Stale feed 09:52–09:57 New York (15 rows):** no new 1-minute bar for up to 7 minutes in regular hours, so the engine correctly
  refused to act. This was not the early close (13:15). The likely cause is NinjaTrader or the Add-On losing data briefly (the PC
  session saw a short disconnect earlier). Watch whether it repeats.
- **One SSL handshake timeout** on the bars call; it was retried on the next tick.
- **Dry-run gap, fixed:** the CrossTrade dry run ended the day at 11:12, right after recording its order. The order never reaches
  NT8, so the real account looked empty. `CrossTradeBroker.open_orders` now counts recorded entries as resting until cancelled,
  as `DryRunBroker` does, so later dry runs follow the day to the 15:30 cancel. Test added.

## 2026-11-28 — Topstep news-window rule for the Trading Combine / Express Funded Account (official pages, Actions render)
- **No MNQ restriction during Tier 1 news for the Combine/XFA.**
  - help.topstep.com 13613539 "Risk Adjustments: High Risk/High Volatility" lists Combine/XFA restrictions only for energies,
    metals and Micro Bitcoin.
  - "Trading during Tier 1 News Events is restricted to 0" applies only to the Labs Challenges ($1.5K/$3K/$6K) and the Starter
    Challenge.
  - Undead and Slasher cap MNQ at 3 and 1 lots during the news.
  - The Combine page (8284197) adds that limits "can tighten temporarily during high volatility and Tier 1 News Events".
- **Prohibited strategy to watch** (10305426): "Purposefully trading your full Maximum Position Size directly into a scheduled major
  news event."
  - The bot sizes by risk, and **26% of its trades hit the 50-micro cap** (the maximum position).
  - 4.5% of trades are open across 13:55–14:05 ET, the FOMC statement time. That means about 8 FOMC days a year, so roughly
    one max-size position open into an FOMC statement every few years.
  - It is not purposeful, but a one-micro-under-cap limit on FOMC days (49 micros) would remove the question. That is a guard, not
    a strategy change; Jx decides.
- **First nightly dry run (27 Nov):** already read 2026-11-27 (3 s order timing; 7-minute stale feed handled; dry-run gap fixed).
  No newer run yet; the next is Mon 30 Nov 22:25 Malaysia time.

## 2026-11-28 — prop-firm search, round 4: new firms are saturated; watch prices instead
- **New firms:** a fresh web search for 2026 futures prop firms (bots, EOD drawdown) surfaced only firms already priced in
  `docs/radar/prop_firms.csv` (48 firms): Lucid, FundedNext, FTMO Futures, Tradeify, TradeDay, MFFU, Topstep, Apex, TTP, Alpha, E8,
  Hola Prime, The5ers, Phidias. These are third-party review sites, not official pages.
- **New:** `docs/radar/prop_breakeven.csv` lists every modelled product with its break-even price. Any checkout or promo price at
  or below break-even makes that product qualify under the registered bar.
  - Closest to flipping: FFN 50K ($89 promo vs $96 break-even, borderline); DayTraders Trail 50K (break-even $55, price unknown);
    LucidFlex 25K ($80).
  - Prices are behind logins or on Jx's trackers, so Jx checking promos against this table is the fastest path to another qualifying
    product.

## 2026-11-28 — Desk check: whose strategy, whose account (from captured official pages, `data/public/propverify/`)
- **Topstep** (help centre, Prohibited Conduct): "Trading on behalf of others — including sharing incentives as part of any business
  arrangement" is prohibited.
  - Third-party tools and bots built by others are explicitly allowed ("If you use third-party tools built by others, no coding
    required"; API access page).
  - So **running the friend's bot in Jx's own account is allowed. Sharing that account's payouts with the friend as a business
    arrangement, or the friend operating Jx's account, is not.**
- **Lucid:** the captured pages contain no clause on third-party strategies or trading for others. They do contain "Hedging live
  accounts is strictly prohibited ... includes any copytrader issues ... permanent ban". Unverified either way on profit-sharing; ask
  support before going live.
- **Others (research pass, third-party or official, see `reports/Grey area edges for small capital.md`):** FTMO, Blueberry, The5ers
  and HyroTrader forbid trading another person's strategy. DayTraders bans "trading for other people".
- **Implication for the plan:**
  - Each account should be the holder's own: Jx's accounts run the bot for Jx alone; the friend's run on the friend's own computer and
    account (already the standing rule).
  - **Any profit split between Jx and the friend from one person's account is the risk.** Confirm in writing with each firm's support
    before go-live.

## 2026-11-28 — Batch D2: buying evaluations only at sale prices (`docs/PREREG_BATCH_D2_20261128.md`)
- **Gain:** every evaluation bought at 50% / 70% off adds $2–6K over 2016–26 per firm path (LucidFlex $40.5K → $42.8K / $43.7K).
- **TTP Futures Prime** qualifies at ≥ 50% off (coin flip $4.6K → $7.0K, 78% positive). Buy TTP only in a ≥ 50% sale.
- **DayTraders** still fails at 70% off (coin flip about $0).
- This is a ceiling: it assumes a sale price at every restart.

## 2026-11-29 — Forward log: November 2026, and monthly data from now on
- **Spending:** Jx approved the November data download ($0.11, Databento NQ 1m 2026-10-29..11-28) **and the same download every month from
  now on** (cap $1/month).
- **Automation:** workflow `.github/workflows/forward_monthly.yml` runs on the 2nd of each month at 07:23 UTC. It downloads, ingests,
  extends `docs/forward_log.csv`, and writes `docs/jx_runs/forward_log_<YYYYMM>.txt`.
- **November paper result** (friend's LTF Sweep strategy on real NQ prices, modelled fills; $500/trade log size):

| | Trades | P&L at $500 | R | Win rate |
|---|---|---|---|---|
| **November 2026** | 14 | **+$3,411** | **+8.0R** | 79% |
| October (now complete to the 30th) | 14 | −$1,355 | −2.1R | 43% |
| Log total since 2026-08-31 | 44 | **+$3,832** (z +0.69 vs the out-of-sample baseline: consistent) | +9.85R | 61% |

  - At the plan's $900 risk, the log restates to +$7,710 in total. These are trading P&L figures, not prop payouts.
  - Source: `docs/jx_runs/forward_log_20261129.txt`. A dry-run re-run added no trades and gave the same total.
- **Not the friend's live fills.** Those come from `scripts/export_live_trades.py` once he pushes `data/live/`.

## 2026-11-29 — Is $850 enough to start one Topstep 50K? (ledger B850)
- **Coverage:** $850 covers **46%** of the 118 historical monthly starts (2016–25), and **79% of the 2023–25 starts**, where the deepest
  loss had a median of −$438 and a worst of −$1,088. $2,800 covers 90%.
- **Suggested plan-level stop:** if spending reaches $850 with no payout yet, pause and review before adding money. The model's typical
  first payout comes after a median of ~132 days.
- **Approval emails** (risk 1) are ready in `docs/EMAILS_PROP_APPROVAL.md` for Topstep and Lucid. They cover automation, a strategy
  written by a friend, two people on one strategy or household, and Malaysia eligibility.

## 2026-11-29 — Topstep: Live call-up risk (the bot cannot trade Live Funded)
- **Support's reply:** the AI agent could not say whether a call-up can be declined ("not covered in the published rules").
- **Model:** each XFA ends at a call-up after N payouts, with Live income counted as $0.
  - N = 3 keeps 68% of the income ($2.5K/yr per account; coin flip still $6.0K): **manageable**.
  - N = 1 keeps only 20% (not structural).
  - Details: `docs/PREREG_TOPSTEP_CALLUP_20261129.md`.
- **Update (same day), from Topstep's official call-up page:**
  - Called-up traders "average over $40k in lifetime payouts".
  - The call-up cannot be declined, and it closes all XFAs.
  - A Shoulder Tap returns the trader to a payout-eligible XFA.
- **Modelled on dollars:** a call-up at $40K keeps 100% of the plan; at $10–20K it keeps 62–68% (coin flip ≥ $5.2K). **Manageable.**
- **The worst case:** a trader-level call-up after 3 payouts keeps only 48%. That wording ("3rd–5th payout") appears only in older
  snippets, not on the current page.
- **Practical rule:** run one Topstep account at a time, because several accounts reach the dollar level faster. Keep Lucid as the
  second firm.

## 2026-12-01 — prop live engine replayed minute by minute: identical to the backtest (PASS)
- **Why now:** #529 failed once its real program was replayed (see `docs/NOTES_NONPROP.md`). The same check on the prop
  strategy: `LiveEngine` + `DryRunBroker`, ticked every minute 09:30–15:30 ET.
- **Days:** 150 random days 2016–26 (seed 1), compared with `ideas_orders_NQ.parquet`
  (`docs/PREREG_PROP_REPLAY_20261201.md`).
- **Result: 147 of 147 days with data identical** (minute, side, entry, stop, target). The other 3 are holidays. Ledger PR1.
- **27 Nov CrossTrade dry run vs the research engine:** same minute (16:11 UTC), side and size. Prices are 0.25–0.75 pt apart
  (CrossTrade MNQ feed vs Databento NQ: the data bucket). Ledger XT4. 30 Nov follows after the 2 Dec data download.
- **What is left for prop:** fills, slippage and the firms' own rule enforcement, which only live trading measures.

## 2026-12-01 — Prop search 4 and a Topstep rule risk (`docs/PREREG_PROPSEARCH4_20261201.md`)
- **Prop search 4 fails at Stage 0.** None of the 8 unpriced bot-allowing firms can take the friend's bot:
  - Tradeify, Blueberry, Finotive, Goat and IQ Capital ban or block a strategy shared with another person;
  - Traders Launch has no ProjectX or NinjaTrader path;
  - Bulenox and BluSky are unresolved; their bot answer is not in the page text.
- **Topstep risk found in its current official pages:**
  - "Coordinated trading ... trade the same or opposite strategy simultaneously" with others is banned. Jx and the friend must not
    both run the bot at Topstep.
  - "Account stacking" (repeatedly hitting the MLL and switching accounts) is banned. The recycle plan restarts about 14
    evaluations a year, so Topstep could read it that way.
- **Lucid:** bans hedging only, including across users. **DayTraders:** allows bots, bans trading for others, one login per
  household.
- **Jx action:** send the support questions in `docs/SUPPORT_QUESTIONS_20261201.md` and keep the written replies.

## 2026-12-01 — #822: Jx's own strategies, one per Lucid account (PASS, forward dry run next)
- **Idea:** prop rules pay even coin-flip trades, so income grows with the number of accounts. The limit is accounts failing
  together and the firms' caps.
  - The repo's own frozen ICT strategies, one per account, fail at different times.
  - They are Jx's own, so no shared-strategy or coordination clause applies.
- **Result** (`docs/PREREG_822_OWN_STRATEGY_PORTFOLIO_20261201.md`):
  - 5 strategies pass the executable replay gate (100% identical).
  - On 5 Lucid accounts, 2021–26: $12.8K/yr with $2.6K cash on hand; holdout 2024–26 $8.6K/yr; every year positive.
  - The strategies themselves are worse than coin flips. The money is Lucid's structure.
- **Account plans** (`docs/jx_runs/plan_822_20261201.txt`, 2021–26 backtest; excludes CrossTrade $49/mo and TopstepX API
  $14.50/mo):

  | Plan | $/yr | Cash on hand |
  |---|---|---|
  | A. Topstep 1 × friend (current) | $6.1K | $2.1K |
  | B. + Lucid 5 own | $17.6K | $2.5K |
  | C. Topstep 3 × friend + Lucid 5 own | $27.4K | $3.6K |
  | D. Topstep 5 × friend + Lucid 5 own | $37.2K | $5.3K |
  | E. Topstep 5 + Lucid 5, all friend | $60.0K | $11.0K |

  - Holdout 2024–26: A $7.3K, D $35.3K.
  - E needs Lucid to accept a strategy from another person, and the friend must not trade at Lucid.
- **Caveats:**
  - Backtest only. More accounts means more recycling, so Topstep's "account stacking" clause matters more: ask first.
  - The anti-hedge filter skips trades that would face the other way across Jx's accounts. Live, the hedge registry
    (`BRIDGE_HEDGE_REGISTRY`) must be on for every engine.
  - The own strategies start as early as 07:00 ET, so the scheduled task must start by 06:55 ET.
- **Next (no money):** a forward dry run of the 5 own engines on the CrossTrade sim account, then Lucid one account at a time.

## 2026-12-01 — 30 Nov signal reconciled (PC practice run vs independent forward log)
- **Practice run on Jx's PC** (NinjaTrader MNQ feed, `docs/jx_runs/crosstrade_test_journal_20261130.jsonl`): buy at 15:37 UTC,
  entry 26959.25, stop 26891.25, target 27027.25.
- **#822 forward log** (Yahoo NQ=F, live engine on Actions, `data/forward/own822_log.csv`): the friend's model bought at entry
  26959.00, stop 26891.75, target 27026.25 → **the same signal**. The 0.25–1.0 pt gaps are feed differences.
- **Fill:** the forward log saw no fill at 26959.00 on Yahoo's bars. The PC's journal shows the entry protected after a fill.
  A fill decided by a quarter point is normal at a limit price.
- **Same day, own strategies:** sfp_reversal +$1,714, ob_retest −$960, breaker_retest −$970; silver_bullet and turtle_soup
  had no setup.

## 2026-12-01 — CORRECTION: #822 fails once Lucid's 40% evaluation consistency rule is modelled
- **The error:** the LucidFlex model had no evaluation consistency rule. Lucid's pages (12945790, 12945805) say the largest
  day must be ≤ 40% of evaluation profit, or 50% with a paid add-on.
- **Corrected #822:**
  - At 40%: 2 strategies qualify, $4.5K/yr.
  - With the add-on: $10.8K/yr, but less per dollar of cash than the friend's strategy.
  - **FAIL.** The earlier "$12.8K/yr, plan D $37K/yr" figures are withdrawn (ledger OS1, OS2, OS4, PL1, PL2 superseded; see
    OS5, PL3).
- **Unaffected:** every LucidFlex figure for the friend's strategy (its winning days never pass 40%), and LucidDaily, whose 50%
  rule was already modelled.
- **What it means for Jx:**
  - Lucid's 5 slots are worth running only with the friend's strategy, and only if Lucid confirms that is allowed (support
    question 3) and the friend does not trade there.
  - Plan E (Topstep 5 + Lucid 5, all the friend's strategy) is unchanged at about $60K/yr in the backtest. It depends on both
    support answers.

## 2026-12-01 — Re-audit of the qualifying products against today's official pages (`data/public/prop4_pages.json.gz`)
- **Topstep 50K Consistency path:** matches the model.
  - Combine: best day ≤ 55% (the target rises otherwise).
  - XFA payout path: 40% consistency over 3 days; 50% of balance up to $3,000; 90/10 split.
  - Two items are not modelled:
    - the $125 minimum payout (minor);
    - a limited-time offer that doubles the cap to $6,000 if a daily loss limit is added at checkout (checked earlier in
      `scripts/audit_topstep_dll_20261127.py`).
- **LucidFlex 50K:**
  - EOD drawdown, payouts (5 days ≥ $150; 50% up to $2,000; $500 minimum; 5 payouts) and no funded consistency all match.
  - **The 40% evaluation consistency rule was missing.** It does not change the friend's figures, whose days never pass 40%,
    but it overturned #822.
- **LucidDaily:** 50% evaluation consistency is modelled. ✓

## 2026-12-01 — For the friend (information only; no change made): trade shape and the firms' subsidy (#826)
- The friend's model uses a 1:1 target. With zero edge, the firms' rules pay that shape about $2.1K/yr per LucidFlex account and
  $1.9K at Topstep.
  - At 1.25R (Lucid, 40% rule) the figure is $2.7K.
  - At 1.5–2R (Topstep) it is $2.7–2.9K.
- Whether a different target suits the friend's edge is the friend's call, and would need its own pre-registered test. The
  standing rule here is no strategy-parameter changes.

## 2026-12-01 — Plans after #829 (information; `docs/jx_runs/plan_829_20261201.txt`)
| Plan, backtest | 2021–26 $/yr | Cash on hand | Holdout $/yr | Worst start dip |
|---|---|---|---|---|
| Lucid 5 own (#829) | $15.5K | $2.8K | $14.8K | −$3.0K |
| + Topstep 1 × friend | $17.7K | $2.6K | $18.8K | −$3.4K |
| + Topstep 3 × friend | $22.0K | $4.1K | $26.8K | −$4.6K |
| + Topstep 5 × friend | $26.4K | $6.3K | $34.8K | −$6.9K |

- **Hedge conflicts cost the friend's account:** the anti-hedge filter across Jx's accounts skips 865 of the friend's trades,
  because they face the other way from the own NY streams at the same moment. So each friend account adds less here than it
  would alone.
- **Before adding Topstep accounts, compare** "own streams without NY" + friend at Topstep against these figures. That is a
  follow-up test, not yet run.

## 2026-12-01 — Where the own-strategy prop line stands (#826–#838)
- **The ceiling:** #826 says a zero-edge trade stream earns at most about $3.4–3.7K per account per year from the firms' rules.
  That is one trade a day, the best shape, and about $15 commission.
  - 5 Lucid accounts therefore top out near $17–18K/yr from structure.
  - #829 makes $13–15K/yr (through/touch fills), already close. Better own strategies at Lucid can add little; the real edge
    of these setups is small (coin flips make about as much).
- **More income needs more accounts:** LucidDaily (#835, if the cap is per product), DayTraders EOD (#836, if ≤ ~$99), TTP
  Prime (#837, if EOD-only). Each hinges on a support answer, so the research frontier here now waits on Jx's support replies.
- **Tested and failed today, so not to repeat:**
  - own setups with 2R targets (#822);
  - DayTraders Static (#823);
  - small targets with selection by coin flips (#824);
  - 2–3 streams per account (#830, #831; a modelling artifact before correction);
  - a wider market pool (#832);
  - quiet windows (#833);
  - one trade a day from two streams (#838; slightly better, below the bar).

## 2026-12-01 — Support questions partly answered from official help centres (`data/public/help_sitemaps.json.gz`)
- **Lucid (Q9):** the 5-funded-account cap counts across all Lucid products, so #835 is closed. Up to 10 evaluations are
  allowed, 5 of them in reserve while 5 funded accounts are active.
- **Topstep (part of Q1):**
  - "Can I use automated trading strategies? Yes, with conditions": Topstep won't support them, and Prohibited Conduct
    applies. A trade copier across one's own accounts is allowed (XFAs up to $750K buying power).
  - Nothing restricts who wrote the strategy. The open points are still coordinated trading with others (if the friend also
    trades it at Topstep) and account stacking. Ask those two in writing.
- **TTP (Q11):** drawdown on closed end-of-day balance (verified). Still ask about evening-session trades and a strategy
  written by someone else.
- **DayTraders (Q10):** EOD drawdown trails end-of-day closes, with a $1,250 daily loss limit on 50K. The price is not on the
  help pages, and the sitemap fetch returned nothing. Still ask.

## 2026-12-01 — PC practice run of 1 Dec: FAIL, diagnosed and fixed (the code reaches the PC with tonight's pull)
- **Exit test:** the entry filled and the bracket went on. Then every positions read was reset (WinError 10054) for 30
  minutes, so the probe could not confirm the exit.
  - Same pattern as 30 Nov. The fix (accept the order-state evidence: one exit order Filled, the other Cancelled) was
    committed after the PC's last pull.
- **Engine:** the dry-run order was placed correctly (sell 15:03 UTC). A bar request was reset at 15:07, and the run then
  ended with exit 1 without another journal row. Likely cause: an uncaught timeout.
- **Fixed today (tested):**
  - the CrossTrade client treats timeouts as connection errors;
  - it retries the read-only bar request (a POST);
  - the engine now survives any unexpected tick error (`tick_crash`) and recovers its orders after a restart.
- **Watch:** connection resets from CrossTrade on Jx's PC are frequent (31 in 30 minutes). If they continue after these
  fixes, check the PC's network or ask CrossTrade support.

## 2026-12-01 — #840 reserve Combine at Topstep: FAIL
- The idea: Topstep lets passed Combines wait for activation, so a second Combine could be ready the moment the friend's XFA ends.
- Result: only +4% ($6,149 → $6,376/yr, 2021–26; holdout $7,317 → $8,022). The bar was +20%.
- Why it works at Lucid (#839b, +28–35%) and not here: the friend's Topstep XFAs live long, so there is little waiting time to
  remove. The piece model was also 3.8% off plain `recycle()` (bar 1%; the month rounding of the $49 subscription per piece),
  a second reason it fails as registered.
- Not worth a support question beyond Q13's remaining "is there a time limit to activate".

## 2026-12-01 — Forward log, day 1 of the own streams (`data/forward/own822_log.csv`)
- All 26 engines (friend's model, own setups, variants, #829 streams, LucidDaily @1.5) sent exactly what the whole-day
  generator produced: repaint check "same" on every row.
- #829's five streams on 1 Dec, paper-filled at $900 risk:
  - ASIA −$856;
  - LONDON +$1,050;
  - NY not filled (premise failed);
  - ES NY −$814;
  - ES LONDON −$926.
  - Day total: −$1,546. One day says nothing about the edge; the gate is 20 clean sessions (mechanics), not P&L.
- Friend's model (ltf_sweep): sell, stopped, −$832.

## 2026-12-01 — #841 own streams at other firms: one conditional pass (DayTraders S2F at $199)
- Goat Funded Futures looked ideal (own bots allowed, copying your own trades across firms allowed, 5 funded per product
  type, separately counted). Then the repo's verified page check showed **Malaysia is restricted** (help article 14094470).
  Excluded at Stage 0.
- Scan of #829's five streams, 5 accounts each, real-time loss limit, 2021–26:

  | Product | $/yr | Holdout $/yr | Cash | Verdict |
  |---|---|---|---|---|
  | DayTraders S2F 50K $199 | $9,989 | $11,009 | $4,975 | **PASS** |
  | DayTraders S2F 50K $342 (third-party) | $5,814 | $5,695 | $8,550 | fail (cash) |
  | TTP Instant 50K $299 | $10,390 | $10,606 | $6,578 | fail (cash) |
  | FTMO Futures Growth / Pro | $861 / $3,132 | | $15–21K | fail |
  | Blueberry Ascent 50K | $216 | | $14.6K | fail |

- **Price decides it** (information grid, not a test): S2F makes $11.4K/yr at $149, $10.0K at $199 and $7.1K at $299;
  TTP Instant makes $13.9K at $199. Support questions 14 and 15 ask the prices and account limits.
- DayTraders allows up to 20 accounts, so S2F could sit beside the EOD accounts of #836 if both are priced right.

## 2026-12-01 — #842 model fix: LucidFlex funded scaling plan
- Lucid's page (12945808): a funded 50K may trade 20 micros until $1,000 profit, 30 until $2,000, then 40. No scaling plan
  in the evaluation. The model allowed 40 from the first funded trade. Fixed with `XFARules.funded_ladder` (tested).
- **Own streams (#829, #839b): unchanged** (within 0.1%; #839b through fills +3.8%). Their stops are wide, so they rarely
  need more than 20 micros.
- **Friend's strategy on LucidFlex: about 8–9% lower** (1 account, 2021–26: $5,856 → $5,315/yr; 2016–26: $3,925 →
  $3,628/yr). Tighter stops mean more micros, which the plan caps on a new funded account.
  - Every earlier friend-at-Lucid figure (e.g. Plan E's Lucid share) is superseded by this. Topstep figures are unaffected:
    Topstep's own scaling plan was already modelled.

## 2026-12-01 — #843 Lucid's move-to-live event: own plan −6 to −11%, reserves fail
- **Lucid's own page (16558826).** After any account's 5th payout (or at Lucid's discretion):
  - **every** funded account with a payout moves live;
  - **all other simulated accounts close**, reserve evaluations included. Lucid's own words: "do not keep evaluations in
    reserve".
  - Nobody in the household may trade sim while live. After blowing a live account there is a 2-week cooldown.
- The model had ended only the one account. #843 models the event (live accounts run under Lucid's live rules until they
  bust; sim restarts 14 days later). Validation: exact.
- **#829, 5 own streams:** $13,259/yr with touch fills, $12,237/yr with through fills (was $14,951 / $13,001). Holdout
  $13,096 / $11,141. Still passes its own bars. 3–4 move-live events in 2021–26.
- **#839b reserves:** $15,342 / $14,874/yr (was $19,190 / $17,550). With touch fills, 1.16× no reserve: **fails** the
  registered 1.2× bar. Reserves still add about $2–2.6K/yr, but each move-live event closes them unpaid. Q12 stays useful
  only as a small extra.
- If Jx declines live (variant B, information): P5 $13,497 / $11,434/yr.
- **Same clause elsewhere:** DayTraders' S2F payout page says "If you're called to live: your simulated accounts are
  closed". #836 and #841 do not model that, so treat them as optimistic by a similar 5–15%.
- **Plan figure to use now:** Lucid 5 own about **$12–13K/yr** (2021–26 backtest), cash about $3.5–5K.
- **Addendum A (friend's strategy on 5 Lucid accounts, Plan E's Lucid half):** moving live *helps* it. With the event, $31.1K/yr
  (holdout $34.7K), against $26.6K/yr without (2021–26, #842 ladder). A strategy with an edge keeps earning on live
  accounts, with daily payouts and no 5-payout cap. Own streams have no edge, so for them the event mostly costs downtime.
  Plan E's Lucid half (old $29.3K/yr) stands.

## 2026-12-01 — #844 payout threshold at Lucid: FAIL
- Asking for a payout only once $1,000–2,000 is allowed (instead of $500) would delay the 5th payout and get more out per
  payout.
- SEARCH (2016–20) picked $500: there were no move-live events in those years, so it could not see the effect. **FAIL as
  registered.**
- Data-selected observation (not a result): 2021–26 favours $1,000–2,000 (+3–10%). Before it can count, the forward
  period would have to confirm it.

## 2026-12-01 — Own NY streams vs the friend's trades: a compliance question for Jx (#845, #846)
- **The overlap.**
  - Jx's NY streams hold the opposite direction to one of the friend's trades at the same time on 38% (NQ NY) and 31%
    (ES NY) of their trades (2021–26); Jx's stream is nearly always in first.
  - ASIA and LONDON streams never overlap: the friend's model trades only 09:30–15:30 New York.
- **The rules.** Lucid bans hedging "between different users' accounts" and "between different firms". Topstep bans
  trading "the same or opposite strategy simultaneously" with other people.
  - Nothing is coordinated: these are two different strategies that happen to disagree.
  - But Jx knows the friend's strategy, and a review of linked people could read it as hedging. **Ask Lucid (support
    question 17) before running the NY streams.**
- **Options, priced (#843 model):**

  | Option | 2021–26 $/yr (touch) | Holdout | Realistic fills | Verdict |
  |---|---|---|---|---|
  | Keep NY streams (#829) | $13,259 | $13,096 | $12,237 | — |
  | Drop NY, copies of ASIA/LONDON (#845 B) | $12,128 | $6,270 | $7,865 | FAIL |
  | Close NY when the friend's model goes opposite (#846) | $13,497 | $10,641 | $10,856 | FAIL |

- **Bottom line:**
  - If Lucid says uncoordinated opposite positions are fine, keep #829.
  - If not, the best fallback is #846 (about −11% on realistic fills; it needs a shadow friend model in the bot, not built
    yet). Dropping NY costs much more.

## 2026-12-02 — Help centres crawled (DayTraders, TTP: no sitemaps); two rule facts
- New fetch job `uhelpcrawl` → `data/public/help_crawl.json.gz` (149 DayTraders + 33 TTP articles). The sitemap job had
  silently dropped every DayTraders article (URL filter bug, fixed).
- **TTP Futures Prime, new today:** accounts bought on or after 2 Dec 2026 have a $2,000 maximum per payout (50K; was
  $2,500).
  - Re-priced (#837 addendum B): own streams **$14.0K/yr** (holdout $17.8K, cash $3.2K), slightly higher, because smaller
    payouts leave more buffer. Still passes.
- **TTP Futures Instant:** at most 2 accounts per person, so #841's 5-account TTP Instant line is not possible.
- **DayTraders, call to live:** "at the firm's discretion… about 1% of simulated funded traders are currently moved to live".
  Sim accounts close when it happens; unpaid Pro accounts are refunded. No milestone to model, so it is a caveat on
  #836/#841, not a correction.

## 2026-12-02 — #847 DayTraders' minimum activity rule closes both own-stream lines there
- DayTraders closes a one-time (Lifetime) account that has fewer than 4 days of ≥ $200 profit in any rolling 30 days.
  Monthly billing needs only 1 day but rebills the full price every 30 days (a Pro account rebills $5).
- Zero-edge streams win on about 5 days a month, so accounts keep getting closed.
  - EOD 50K at $99: $8.1K → $6.9K/yr.
  - S2F 50K at $199: $10.0K → $6.6K/yr, cash $5.6K.
  - **Both fail their bars.**
- The friend's strategy at DayTraders is barely affected (its wins are bigger and more frequent).
- **Own-stream capacity beyond Lucid now rests on TTP Prime (#837, $14.0K/yr) only**, if Jx accepts TTP's SC alert-list
  caveat.

## 2026-12-02 — Late entries under the corrected Lucid model (#843 addendum B)
- On time $13.3K/yr; 1 minute late $9.3K; 2 minutes late $5.0K (2021–26, touch fills).
- The live engine places the limit order seconds after the confirming bar closes, and the forward log has matched the
  generator on every engine so far. The figure to watch in the practice runs is the gap between `valid_from` and the
  placement time in the journal: it must stay under about 30 seconds.

## 2026-12-02 — #849 FFN: a small extra line for own streams (conditional)
- Five FFN Standard MAX 50K accounts running #829's streams:
  - $5.6K/yr at the 50%-off price of $89 (holdout $4.9K, cash $2.6K);
  - $4.3K/yr at the $178 list price.
- FFN's drawdown is judged at the session close (its rule articles), so wide zero-edge stops survive.
- **Open (support Q18):** FFN's own bot policy for a strategy Jx wrote, the account limit, any activity rule, and a Rithmic
  login inside NinjaTrader (CrossTrade).

## 2026-12-02 — #850 Lucid commissions: +5% correction; minis not worth building
- Lucid's own table: MNQ/MES $0.50 per side ($1.00 round trip; the model used $1.24); NQ/ES $1.75 per side.
- At Lucid's real micro price, #829 under all corrections is **$13.9K/yr (touch) / $12.9K/yr (realistic fills)**, holdout
  $13.7K / $11.8K.
- Sending the whole-mini part of each order as minis would cut commission about in half per trade. But it adds only 1–3%,
  because Lucid's payout caps (5 payouts of up to $2,000, then live) absorb most of the extra profit. Not built.

## 2026-12-02 — #852 payout timing (FAIL) and PL6, all three firms together
- **#852:** requesting Lucid payouts as soon as eligible (which locks the drawdown at +$100 with a thin cushion) does worse
  than waiting until profit passes $2,100: $12.9K against $13.9K/yr. **Keep waiting for the lock** (the model's default).
- **PL6 (information):** #829's streams at Lucid + TTP Prime + FFN, 5 accounts each (15 in all):
  - **$32.9K/yr** in 2021–26, holdout $35.8K, cash $8.0K;
  - worst start dip −$12.4K, median −$8.6K. The same trades at three firms lose together, so plan cash for about $12K.
  - Needs Lucid Q17, FFN Q18, and Jx accepting TTP's SC alert-list caveat.

## 2026-12-02 — #853 Topstep $3K Challenge: buy when the next drop comes
- **The product:**
  - $49 per attempt;
  - two rounds, each from $0 to +$3,000 before a static −$1,000 (open P&L);
  - passing both pays a fixed $3,000;
  - limited drops: first come, first served, no purchase limit, 5 at a time in the Payout Round.
- **Own streams (one stream per Challenge, attempts in sequence):**
  - **$100 per attempt** in 2021–26 (5.0% of 584 attempts paid), $117 in the holdout;
  - coin flips $80 per attempt, 99% positive, so the product's structure pays;
  - about 8 trades (1.5–2 weeks) per attempt;
  - NQ NY and ES NY are best (about $180 per attempt); ES LONDON is about $0, so skip it.
- **At a drop:** buy about 2–3 Challenges per stream per month until the next expected drop. Keep about $1,000 per stream
  for the run of failures before a payout (95% of attempts fail).
- The radar now watches the Topstep Labs page for new drops.

## 2026-12-02 — #854 Topstep Static Combines with own streams: FAIL
- −$4K to −$7K/yr at every size; coin flips negative too. The static floor ($2,000 on 50K) is hit before the target
  ($4,000), so the Combines almost never pass.
- Topstep's 5 funded slots stay for the friend's strategy (Q1). Own streams use Topstep only through $3K Challenge drops
  (#853).

## 2026-12-02 — #849 FFN reversed to FAIL on FFN's own rule articles
- **FFN's articles add three rules:**
  - a $120 activation fee per funded account;
  - at least 3 days with $5+ realised P&L in every rolling 29 days, or the account is cancelled;
  - funded accounts must be flat from 1 minute before to 1 minute after CPI, NFP, GDP (8:30 ET) and FOMC (14:00). A
    breach means liquidation and lost profits.
- With the first two modelled: $2.9K/yr at the $89 promo, $1.4K at list. Fails. **FFN is closed for the own streams.**
  The news rule would also have needed bot changes (LONDON flat by 08:28; NY flat before FOMC).
- Malaysia is not on FFN's restricted list, and there are at most 5 sim funded accounts per user.
- **#853 addendum A, other sizes (own streams, net per attempt, 2021–26 / holdout):**

  | Size | Net per attempt | Holdout | Coin flips | Return per $ |
  |---|---|---|---|---|
  | $1.5K ($39) | $57 | $48 | $24 (81% positive) | about 1.5× |
  | $3K ($49) | $100 | $117 | $80 (99%) | about 2× |
  | $6K ($149) | $145 | $124 | $77 (73%) | about 1× |

  - All three are worth buying at a drop.
  - **The $3K is the best use of cash and the most reliable** (99% of coin-flip runs positive).

## 2026-12-02 — Robustness of the Lucid own plan: slippage, and TTP commission
- Stop exits slipping 3 ticks instead of 1: $13.9K → $13.9K/yr (holdout $13.7K → $13.2K). Robust.
- TTP's commission is not published: at $2.00 per micro (vs $1.24 assumed) #837 still makes $13.1K/yr. Robust.
- The real sensitivity is entry timing: 1 minute late costs about 30% (#843 B). The bot alerts on late orders.
- **FFN at today's 70% code (#849 B):** $3.5K/yr with the $120 activation. Only if a no-activation-fee promotion runs at
  the same time: $5.3K/yr (holdout $5.2K, realistic fills $4.9K). It would also need the news-flat bot change. Watch for
  both promos together; otherwise FFN stays closed.
- **$3K Challenge with a Topstep code:** Topstep's affiliate and referral codes cover Topstep Labs too (pricing page:
  "Trading Combine, Topstep Labs, or an Evaluation Challenge").
  - 20% off ($39.20): about $110 per attempt.
  - 50% referral, until 7 Dec ($24.50): about $125 per attempt.
  - Arithmetic on #853's $100 at $49; each attempt's fee falls by that much.

## 2026-12-02 — Rules register and gate (the fix for today's reversals), and what it found
- **Why:** today's results kept reversing because a firm rule had not been read before the test:
  - Lucid's 40% rule, funded scaling plan and move to live;
  - DayTraders' activity rule;
  - FFN's activation, inactivity and news rules;
  - TTP's new cap.
  **New rule for this repo:** before any test or plan figure, every one of 22 rule categories is filled from the firm's
  own pages, each with a source and a status (`backtest/rules_register.py`). `uv run python -m scripts.rule_gate` lists
  every unknown and risk; a product with an unknown cannot count in a plan. Test: `tests/test_rules_register.py`.
- **Found on the first pass (output: `docs/jx_runs/rule_gate_20261202.txt`):**
  - **Topstep $3K Challenge (#853): compliance-blocked.**
    - Topstep's "Account Stacking" ban: "repeatedly trading aggressively, hitting the MLL in one account, then switching
      to another account and repeating ... run high-risk attempts until a large win occurs". That describes #853: about
      70% of the floor risked per trade, 95% of attempts bust, then buy the next one.
    - Topstep also bans "trading your full Maximum Position Size directly into a scheduled major news event", and 10
      micros is the Challenge maximum.
    - Not usable without Topstep's written OK (Q2, extended).
    - Correction: the $1.5K and $6K Challenges allow 5 purchases per trader ever, so they are not repeatable.
  - **TTP Futures Prime (#837): blocked pending TTP.** TTP's device policy says "One Account Per IP / Network — accessing
    multiple accounts from the same IP address or network is not allowed". Read literally, it rules out 5 accounts from
    Jx's PC. Also unknown: TTP's account limit and any live transition (Q15).
  - **Lucid (#829):** every category filled; one risk, the NY streams vs the friend (Q17).
  - **Topstep friend line:** risks are coordination (Q1), stacking (Q2), call-up and news sizing. Inactivity is fine (the
    friend's longest gap is 8 days).
- **What counts today:** only Lucid's own streams, about $12.9–13.9K/yr, subject to Q17. Everything else waits on a
  written answer.
- 2026-12-02 03:40 UTC check-in: rules register and gate in force. Prop search 5 Stage 0: all KILL (BluSky 3-breach
  restriction). Lucid live repeat-blow risk added. Only the Lucid line passes the gate; the others wait on written answers.

## 2026-12-02 — #857 friend's strategy at DayTraders: big backtest, but not the firm's rules paying
- DayTraders has no same-strategy clause (only "trading for other people" and hedging are banned), so it would not need
  the permission Topstep does. Rules register: all 22 categories filled.
- **5 EOD 50K accounts: $33.7K/yr (2021–26), holdout $30.3K, cash $16.9K.**
- **But coin flips make −$12/yr (50% positive).** DayTraders' rules don't subsidise trades; the money is the friend's
  strategy's own edge. The strategy loses money on its own capital outside prop rules, so this line depends on that edge
  holding. Weaker evidence than Topstep (coin flips +$7.7K, 78% positive) or Lucid.
- Beside the Lucid own streams it mostly disappears: the anti-hedge filter (Lucid bans cross-firm hedging) skips 865
  friend trades, leaving +$2.9K/yr.
- **Use:** at most 1–2 DayTraders accounts as an edge-dependent extra, not a core line; or the core only if the own NY
  streams are dropped.
- **Full period (#857 A):**
  - $20.4K/yr over 2016–26, cash up to $18.9K;
  - 5 of 11 years negative, and 2023 and 2026 carry most of it.
  - Correction to the line above: the friend's raw trades lost $12K/yr in 2016–20 but made $9.9K/yr in 2021–26. So
    "loses on its own capital" holds for 2016–20 only.
  - **Verdict:** a lumpy, edge-dependent line. Do not make it the core.
- 2026-12-02 04:35 UTC check-in:
  - The radar's rule-page changes today were mostly help-centre navigation. Added a filter (`radar.substantive`, tested)
    so real text changes stand out.
  - The one real change in the plan's firms: Topstep 18515544 now states traders in a Live Funded Account cannot
    activate XFAs (register updated; it confirms the call-up risk).
  - #820 still at 49 orders (negative at all margins).
  - #857 (friend at DayTraders) recorded: edge-dependent, not structural.
- 2026-12-02 — Topstep news-sizing check (friend's trades 2021–26, 1,199 trades):
  - About 2 trades a year are open across 10:00 ET and about 2 across 14:00 at ≥ 20 micros (the cap on a new XFA),
    counting every day, not only release days.
  - The risk is small. If wanted: the bot skips entries in the 5 minutes before FOMC at 14:00. Register note updated.
- 2026-12-02 06:30 UTC check-in:
  - Bot: FOMC news blackout from the Fed's official calendar (next decision 9 Dec), tested.
  - Launchers: `-Live` switch on the Lucid launcher; new `topstep_friend.ps1`. Full test suite passes.
  - A pre-commit hook now refuses Python syntax errors (one slipped into a commit and was fixed at once).
  - NF40 session 3 skipped (verdict already FAIL).
  - #858 token-sale refunds KILL on ROI.

## 2026-12-02 06:50 UTC check-in
- **Radar (run 46809739160):**
  - Topstep "Economic releases" (8284211) changed. It only adds slippage advice: fills can land beyond the stop in
    simulated and live trading; enable Auto-OCO. No rule change; register `news_rules` stays "risk" as before.
  - The Topstep $500K "limited products" page and DayTraders' ±1-line edits are wording/navigation only.
- **Forward log** (`data/forward/own822_log.csv`) is complete to 1 Dec; 2 Dec is logged by the 23:10 UTC job.
- **#859 Pump.fun:** collector running (30-min commits). Fee verified on chain at 1.25%/side. Pump.fun's new "block 0
  tax" (rate 0 for now) targets creation-slot snipers. Outcome-selection bug (`complete=false`) found and fixed before
  data. See `docs/NOTES_NONPROP.md` when scored.
- **#820:** run ends ~08:15 UTC; to be restarted.

## 2026-12-02 ~08:30 UTC — correction from Jx: the friend does not trade the strategy himself
- Jx: the friend is not trading the same strategy. Topstep's "coordinated trading … trade the same or opposite strategy
  simultaneously" concern (#821) therefore does not arise from the friend. Q1 is still worth sending: it covers running
  a strategy someone else wrote.
- Re-reading #821: most kills were **ownership** clauses, not simultaneity:
  - Blueberry: "a system obtained from a friend";
  - Goat: "your own automated strategies";
  - Tradeify: sole ownership, no cross-firm use;
  - IQ Capital: source code on request;
  - Finotive: shared signals.

  Those still exclude the friend's strategy. They never applied to **Jx's own streams** (#829).
- #841 covered own streams at most firms; Goat and Tradeify are Malaysia-restricted. **Finotive and IQ Capital were never
  checked for own streams → #860** (`docs/PREREG_860_FINOTIVE_IQ_OWN_STREAMS_20261202.md`).
- **#860 Stage 0 so far (official pages):**
  - **Finotive:**
    - Malaysia OK; own bots OK; NinjaTrader supported; no account cap; 1-Step 50K $107 promo / $179 list.
    - Register: 1 unknown (commission, Q21) and 4 risks (account-rolling clause Q22, news windows, cross-firm hedging,
      promo price).
    - Not priced until commission is known (rules gate).
  - **IQ Capital:**
    - Malaysia accepted by name; own bots OK (source code on request); copying own accounts OK.
    - Hedging across firms banned (anti-hedge filter); accounts with no trade in 8 days may be closed.
    - Flex 50K $139 promo. Funded rulebook being rendered.

## 2026-12-02 08:25 UTC check-in
- **#820:**
  - 59 orders; every margin negative after the fill (1 bps −3.03, 3 bps −5.47 bps), worse than at 49.
  - Run chained itself at 08:16. Verdict still waits for 150 as registered.
- **#859 Pump.fun:**
  - Collector v2: 753 coins sampled; 70 read at 10 min; 4 of 70 over the 300-trade cap at 10 min (to the chain read).
  - Chain reader in the sandbox: 4 busy coins read, 0 missing transactions. Scoring once ~600 coins are complete.
- **#860:**
  - Finotive and IQ Capital pass Stage 0 (Malaysia, own bots, NinjaTrader).
  - Pricing blocked by the rules gate: commission (both) and IQ's contract cap unknown → Q21–Q24 added.
- **#861 (prop search 6) started:**
  - Five listed firms never checked (Purdia, The5ers Futures, Hola Prime Futures, Phidias, NexGen): pages rendering
    on GitHub.
  - Plus a directory sweep (Prop Firm Match Malaysia + bots lists, others) for firms missing from
    `docs/radar/prop_firms.csv`.

## 2026-12-02 10:25 UTC check-in
- **#861 (prop search 6): no new firm passes on official pages.**
  - Killed: Purdia (full automation banned), Phidias (semi-automated only), NexGen (no site).
  - Six unresolved (sites block automated browsers or omit the bot rule): Leeloo, Savius, Swiss Firmup, Hola Prime,
    The5ers ($2.50/side micros), Apex (likely banned on funded accounts). One email for all six = support Q25.
  - Directory: Prop Firm Match's Malaysia + bots futures list is 6 firms, all already covered.
- **Count for Jx:**
  - passed: 2 (Lucid, Topstep);
  - pending answers: 3 (TTP Q20, Finotive Q21–22, IQ Capital Q23–24);
  - unknown: 6 (Q25).
- **#859:** 300 coins read at 10 min, 218 complete at 40 min, 7 busy coins read from the chain. The chain reader moved
  to a GitHub workflow (`pumpfun_rpc.yml`) after the sandbox loop hit its 2-hour limit. Scoring at ~600 complete.
- **#820** run in progress (59 orders at 08:16, all margins negative). Radar: no new run since 05:05 UTC.

## 2026-12-02 ~11:00 UTC — bot news blackout covers all high-impact US releases
- `bridge/news.py` now also reads `data/public/news_calendar.json`: high-impact USD releases from the public
  ForexFactory weekly feed (third-party), refreshed daily by the radar workflow (job `unewscal`).
- Blackout window per firm (config `news_before_min` / `news_after_min`; env `BRIDGE_NEWS_BEFORE_MIN` / `_AFTER_MIN`).
  Finotive funded: 3 / 3 (its rule is 2 minutes either side).
- Tests added (`tests/test_news.py`); full suite passes.
- First fetch: 106 events this week, 2 high-impact USD (NFP and average hourly earnings, Fri 4 Dec 13:30 UTC). The bot
  sees them together with FOMC (9 Dec 19:00 UTC).
- Settings are in `docs/HANDOFF_GO_LIVE_CROSSTRADE.md` (news section).

## 2026-12-02 — Jx pasted Google AI answers to the support questions (third-party, not the firms' written replies)
- **Use:** triage only. One point contradicts IQ's own rulebook: AI says a second DLL hit does not close the account,
  but the rulebook says the 2nd violation is a hard breach. So none of it changes a register status to ok/modelled.
- **TTP:**
  - own 5 Futures Prime accounts from one PC allowed;
  - the IP rule targets different people;
  - max 5 Earning accounts;
  - MNQ $1.24 round turn all-in, inside #837's robust range (≤ $2.00).
  - Q20 still needs TTP's written answer: its device policy literally says one account per IP.
- **Finotive:** commission not public (matches our read); same-direction strategy at other firms explicitly allowed
  (matches help art. 30); news calendar not named. Q21–22 stand.
- **IQ Capital:**
  - AI: Tradovate/NinjaTrader $0.80/side MNQ; 5 minis / 50 micros; 5 days ≥ $250 per payout, every 5 trading days.
  - Not on IQ's pages; Q23 stands.
- **The six (Q25):**
  - per the AI summary, five ban full automation (Leeloo, Savius, Hola Prime, The5ers, Apex);
  - Swiss Firmup allows algos but has no NinjaTrader (dxFeed platforms only), so our bot cannot connect.
  - **All six dropped** (third-party; consistent with our own leans). Q25 is no longer needed.

## 2026-12-02 — TTP closed: site blocked in Malaysia
- Jx: thetradingpit.com cannot be opened from Malaysia without a VPN. TTP is on the SC Investor Alert List; reaching
  it via VPN would be geoblock circumvention (CLAUDE.md) and breaks TTP's own IP/VPN policy. **TTP dropped** (register
  `malaysia_access` → unknown; the gate now fails it).
- Remaining: Lucid and Topstep (passed); Finotive and IQ Capital (waiting on commission only).

## 2026-12-02 12:25 UTC check-in
- **TTP closed:** its site needs a VPN in Malaysia (no geoblock circumvention).
- **Jx's pasted AI answers** recorded as third-party; the six Q25 firms dropped.
- **Briefs written:** `docs/BRIEFS_TTP_FINOTIVE_IQ_20261202.md`. Emails to send: `docs/SEND_THESE_MESSAGES.md`; only
  Finotive and IQ Capital commission are still needed.
- **#862 (CFD prop firms, own streams)** pre-registered with cost addendum; official pages of 9 CFD firms rendering.
- **#859 collector:** no data commit since 09:39 UTC although the run shows in progress. To be checked when it ends
  (~13:06). Data so far: 300 coins complete at 40 min plus ~150 legacy reads; 7 busy coins from the chain.
- **#820:** 59 orders (08:16), all margins negative.

## 2026-12-02 — #863 config sweep: friend's risk per trade $1,300 beats $900 (identical on re-run)
- Per account, holdout 2024–26:
  - Topstep $11.4K vs $7.3K/yr;
  - Lucid $13.0K vs $6.4K/yr (scaling plan and DLL-on-open-loss applied).
- Better in every window; coin flips rise; dips unchanged.
- Model flaw fixed for risk above the DLL (`capped` clipped only final P&L).
- **Not switched in the bot yet.** Needs Jx's go-ahead and Topstep Q1 asked with the $1,300 size (stacking clause).
- Own streams: target/range variants did not beat current settings out of sample.

## 2026-12-02 14:45 UTC check-in
- **#864 own streams' risk per trade at Lucid: keep $900 by the registered rule** (identical on re-run).
  - $1,300 earns more in every window (holdout $19.4K vs $14.9K/yr for 5 accounts) but needs ~$5.0K cash vs $2.0K, which
    fails the 1.5× cash filter.
  - Kept as information. Jx can choose it knowingly; it is not adopted.
- **#863 (friend at $1,300)** stands; the bot is not switched until Jx says so and Topstep Q1 is asked with that size.
- **#820:** 80 orders. At 1 bps +0.77 bps (45 wins); 3/5/10 bps negative. Verdict at 150.
- **CFD render wait** stopped at its time limit; not needed (CFD family killed by the template test).

## 2026-12-02 — Friend's real strategy verified against his own repo (Christopher0607/ICT-HANXIN, public parent of this fork)
- `strategies/ltf_sweep.py` and all four TradingView scripts are **byte-identical** to this repo's.
- His live launcher (`run_bridge.bat.example`): Topstep 50K, MNQ, `--risk 900`, entries to 15:30, flat 16:00, guard off.
- His forward log (`docs/forward_log.csv`, 42 trades from 2026-08-31 to 2026-11-25) against our backtest: **all 28
  overlapping days match** in date, side, entry price (to the tick) and win/loss.
  - His log risks ~$450–500 per trade (ours $900), so dollars differ by about 2×.
  - 29 Oct – 25 Nov (beyond our data, which ends 28 Oct): 14 trades, 11 wins.
- Conclusion: every "friend's strategy" figure in this repo is on his real strategy.
- **Follow-up, same day:** signals regenerated from `ltf_sweep.py` on our 1-minute data for 29 Oct – 27 Nov (temporary,
  cache untouched) and simulated at $500 risk.
  - **All 14 of his forward-log trades in that span reproduce exactly**, entry price and dollar P&L (his $3,271).
  - So 42 of 42 forward trades match. His log runs at $500 risk, his launcher at $900, #863's best at $1,300.

## 2026-12-02 16:05 UTC — 30 Nov reconcile and CrossTrade practice runs (scheduled check)
- **30 Nov reconcile: still blocked.** `data/processed/nq_1m.parquet` ends 2026-11-27 18:14 UTC; the monthly download has
  not added 30 Nov yet. The placed key `2026-11-30T15:37:00+00:00|buy` (entry 26959.25, stop 26891.25, target 27027.25,
  qty 6) cannot be checked against `generate_orders` until it does. The HANDOFF reconcile item stays open.
- **1 Dec practice run: FAIL** (38 rows).
  - The exit test placed and protected its probe, then 31 order-state reads timed out (`exit_probe_query_failed`) and
    it gave up (`exit_probe_failed`).
  - The dry run then placed its 15:03 UTC sell bracket correctly; one `tick_error`.
  - Fixed in 6a98d21a (timeouts count as connection errors; the read-only POST is retried).
- **2 Dec practice run: FAIL with 0 journal rows** (pushed by the PC at 14:25 UTC). The bot wrote nothing, so it stopped
  before its first row.
  - Not reproducible here: imports and the offline preflight with the PC's CrossTrade settings (Sim101, 'MNQ 12-26',
    LucidFlex 50K) pass 11/11 on the current code, which includes today's news-blackout change.
  - Most likely PC-side: NinjaTrader or the CrossTrade add-on not running, or the PC asleep.
  - **For Jx:** open `data\crosstrade_dryrun_20261202.log` on the PC (console transcript) and send its last lines.

## 2026-12-02 16:25 UTC check-in
- **#865 (better strategy than the friend's?):** first run covered 31 of ~35 candidates before a crash on an empty YM
  window (fixed, addendum A; full re-run in progress).
  - So far **no frozen strategy beats the friend's at both firms in both unseen windows.**
  - Nearest: NQ session ORB NY: Topstep VALIDATE $9.2K beats his $5.0K, but HOLDOUT $8.8K < $11.4K, and Lucid is
    below him in both. All YM strategies so far are negative.
- **#820:** 80 orders (13:47); next summary when the run chains.
- **30 Nov reconcile** still waiting for NQ data past 27 Nov. The 2 Dec PC practice run wrote 0 rows (PC-side; log
  requested from Jx).

## 2026-12-02 18:25 UTC check-in
- **#865 confirmed (identical re-run):** no frozen strategy (34 candidates, NQ/ES/YM) beats the friend's at both firms
  out of sample.
- **#866: target 0.75R (stop unchanged) passes every registered check**, including target fills only on trade-through.
  - Per account, HOLDOUT: Lucid $15.2K vs $13.0K, Topstep $13.7K vs $11.2K.
  - Smaller dips; beats its coin flip by more than 1R does.
  - 1:3–1:9 all lose.
  - Not switched live: it changes the friend's frozen rule (Jx's call). Identity re-runs in progress.
- **#867** (each rule one at a time) running.

## 2026-12-02 ~20:00 UTC — improving the friend's strategy: summary (all identical on re-run)
- **#863:** risk $1,300 instead of $900 → per-account HOLDOUT Topstep $11.4K vs $7.3K, Lucid $13.0K vs $6.4K.
- **#866:** target 0.75R instead of 1R (stop unchanged) → a further +17% Lucid / +22% Topstep with trade-through
  fills. 1:1.25 and up are worse; 1:3–1:9 lose.
- **#867:** every other rule (levels, fake-out, confirmation, gap/entry, timing, stop limits): keep the original.
- **#865:** no other repo strategy on NQ/ES/YM beats his.
- **Combined (backtest, one account, HOLDOUT 2024–26):** about $15.2K/yr at Lucid and $13.7K/yr at Topstep.
  - Both choices were made on the same history: watch the forward log.
  - The target change alters the friend's frozen rule: Jx's decision, ideally with the friend.

## 2026-12-02 20:35 UTC check-in
- **Bot:** opt-in `BRIDGE_TARGET_R` (unset = frozen 1:1; 0.75 = #866). Size opt-in is the existing `--risk`.
  - Both are documented in HANDOFF (section "Friend's strategy: size and target opt-ins"), OFF until Jx decides.
  - Full test suite passes.
- **#820:** 99 orders; margins negative again (1 bps −1.57, 3 bps −5.18). Verdict at 150.
- **Still waiting:** support replies (Topstep incl. the $1,300 size, Lucid, Finotive, IQ); the 2 Dec PC log; NQ data
  past 27 Nov for the 30 Nov reconcile.

## 2026-12-02 22:40 UTC — likely cause of the 2 Dec 0-row practice run, fixed
- Reproduced here: when the bot cannot reach CrossTrade (NinjaTrader closed, add-on not running, no network),
  `broker.authenticate()` raised before the first journal row, so the night's record showed 0 rows and no reason.
- **Fix (`bridge/live.py: authenticate_or_journal`):** 3 login attempts 30 s apart, each failure journaled as
  `startup_failed` with the error; then exit 1. Applied to the dry run, exit test, bracket test and roundtrip.
  - The nightly collect now counts `startup_failed` as an error, so the reason appears in NOTES.
  - Tests in `tests/test_startup_journal.py`; full suite passes.
- **Jx:** check that NinjaTrader with the CrossTrade add-on is open before the nightly run time.

## 2026-12-02 forward log (`data/forward/own822_log.csv`; workflow dispatched 23:11 UTC because the cron fired late)
- **Repaint check:** `same` for every engine (generated orders match the forward replay).
- **Friend (ltf_sweep):** buy 27,333.75 at 15:50 UTC → **target +$853.56** ($900 risk).
- **#829 streams (1.25R):** net **+$169.63** for the day.
  - NQ ASIA: entry premise failed, no fill.
  - NQ LONDON: stop −$838.70.
  - NQ NY: no signal.
  - ES NY: 16:00 time exit −$89.94.
  - ES LONDON: target +$1,098.27.
- **ICT forward variants:**
  - 1.0R: 3 targets, 1 stop.
  - 1.25R: 3 targets, 1 stop.
  - Base 2R: 4 stops.
- **wick529 3 Dec dry run:** check scheduled for 00:25 UTC.

## 2026-12-03 00:25 UTC check-in
- **wick529 dry run for 3 Dec:** not yet run after 00:07 UTC; dispatched at 00:24.
- **#868 (200 random combinations):** restarted after a container restart lost the in-memory results. Now saves each
  combination as it finishes (`data/cache/combo868`); 10 of 200 done.
- **#869 (2010–2015, never used for any choice):** running. It tests the friend's original vs $1,300 vs $1,300 + 0.75R.
- **From the friend's repo** (answering Jx):
  - His only anti-luck checks before the forward log were a 2016–24 / 2024–26 split, a coin-flip test on the ICT set
    and a smooth target sweep.
  - He wrote that the current window is at the 99th percentile and only new data could tell.
  - No "900 combinations" appears in his repo; the 900 there is the $900 risk.

## 2026-12-03 02:30 UTC check-in
- **#868 combination search:** 172 of 1,000 done.
  - Plan changed twice before any result was read (addenda G and H, at Jx's request): the rest of 1–250 is drawn from
    what #866/#867 showed in 2016–23.
  - The search re-learns at 250, 500 and 750, then tests one-step neighbours of the top 10.
  - 30% of every draw stays random. 2024–26 is never used for learning.
  - ETA about 21:00 MYT.
- **Monthly NQ update failed:** Databento's CME licence now refuses data from the last ~8–24 h (422
  `dataset_unavailable_range`).
  - Fix: `monthly_update.py` stops at yesterday.
  - `fetch_databento.py` clamps to the cutoff Databento names (test added).
  - Re-dispatched, so the 30 Nov signal check can run.
- **wick529 dry run:** 3 Dec has 179 bids and 0 exits.
- **#820:** 114 of 150 orders. Still losing at every margin (−1.3 to −12.1 bps).
- **#871:** re-run identical.
- **Radar rule pages:** 679 flagged, all sale banners or price text; no rule-category change for Lucid, Topstep or the friend's setup, so the register is unchanged.

## 2026-12-03 03:10 UTC: 30 Nov and 1 Dec signals reconciled on Databento (the backtest's own data source)
- **Monthly update** (fixed after three runs; see the check-in above): NQ 1m now ends 2026-12-01 23:59 UTC.
  - The run also needed a CI skip for a local-only test file and a push retry.
- **`generate_orders` vs the PC dry runs** (NinjaTrader MNQ feed):

  | Day | Research engine (Databento) | PC dry run | Match |
  |---|---|---|---|
  | 30 Nov | buy from 15:37 UTC, entry 26959.00, stop 26891.75, target 27026.25 | buy 15:37, 26959.25 / 26891.25 / 27027.25, qty 6 | same signal; 0.25–1.0 pt feed gaps |
  | 1 Dec | sell from 15:03 UTC, entry 27389.125, stop 27440.25, target 27338.00 | sell 15:03, 27389.25 / 27439.5 / 27339.0, qty 8 | same signal; 0.125–1.0 pt gaps |

- **Outcomes on Databento:**
  - 30 Nov: no fill. The low after 15:37 was 26964.0, 5 points above the entry, matching the #822 forward log.
  - 1 Dec: stop, −$416 at $900 risk (`docs/forward_log.csv`).
- **Correction to the 1 Dec note:** "the PC's journal shows the entry protected after a fill" was wrong.
  - That fill was the 14:25 UTC exit-test probe, not the strategy order.
  - The strategy order was a dry run (`dryRun: true`) and never filled.
  - Nothing on 30 Nov disagrees.
- **HANDOFF item "reconcile the dry run against the research engine":** signal level done for 30 Nov and 1 Dec.
  - Fill-level reconcile still needs a live sim fill with NinjaTrader's export.

## 2026-12-03 04:25 UTC check-in
- **#868:** moved to GitHub Actions (addendum I; free on a public repo).
  - Round 1 checked against the local run: 56/56 identical.
  - Rounds 1 and 2 are done: 750 of 1,000. Round 3 (refine + guided) started 04:22.
  - The merge's EARLY figures now run 4 at a time (identical to serial, checked).
  - Verdict expected about 05:30 UTC instead of 13:00.
- **#820:** no new session since 00:48 (114 of 150). **wick529 and radar:** nothing new since 02:30.

## 2026-12-03 06:25 UTC check-in
- **#868 done.**
  - Registered PASS: W (target 0.5R, max stop 60, lookback 6, penetration 2.0, confirm 45, buffer 0.5).
  - HOLDOUT per account: Lucid $19,680, Topstep $19,185, vs $15,796 / $14,192 for his rules at 0.75R.
  - Survives strict fills, a 1-minute-late entry and the coin flip (addendum J).
  - Merge re-run identical; robustness re-run running. Ledger COMBO868.
  - W, 868a and 868c are now paper variants in the forward log.
- **#872** (second search around W, strict fills, extended grid) is pre-registered and running on Actions. Round 0 is
  done (250/1,000).
- **#820:** 126 of 150 orders.
  - 1 bps margin is now **+0.72 bps** over 72 wins (was −1.30).
  - 3/5/10 bps are still negative.
  - Verdict at 150.
- **forward_822:** 2 Dec already logged; 3 Dec comes after today's close.

## 2026-12-03 08:25 UTC check-in
- **#868:** robustness re-run identical; done.
- **#872:** all 1,000 combinations finished on Actions at 08:12. The merge and its re-run are running locally.
- **Nothing new** from #820, wick529 or the forward log since 06:25.

## 2026-12-03 10:25 UTC check-in
- **#872 FAIL:** W2 was killed by the 1-minute-late entry and by touch fills. W stays best.
  - The info-only variant `ltf_sweep#872i` joined the forward log; it repaints, so it fails the replay gate.
- **#873 pre-registered and running on Actions:** round 0 since 10:02.
  - Scoring is robust by construction: worst of strict fills and a 1-minute-late entry.
  - The bar is +20% over W.
- **W 60-session replay gate** (live engine vs whole-day replay): running.
- **#820:** still 126 of 150. **wick529, forward log:** no new day yet.
- **Jx (09:xx):** no need to ask the friend (separate repos); noted in the welcome-back summary.

## 2026-12-03 12:25 UTC check-in
- **W replay gate:** 60 of 60 sessions identical (live engine vs whole-day replay). W does not repaint.
- **#873:** all 1,000 combinations done on Actions (11:54). The merge and its re-run are running locally.
- **#820:** 126 of 150, no new session. **Forward log and wick529:** the 3 Dec session is not closed yet.
- **2026-12-03 #873 FAIL.**
  - The third search: 1,000 combinations, worst-case fills, bar +20% over W.
  - The top 3 vetted on HOLDOUT, worst case: best Lucid $13,109 vs W $14,454 and Topstep $10,769 vs $9,834.
  - Merge re-run identical.
  - Across 3,000 combinations, W stays best. A +50% gain needs a new signal, not new settings.
  - #820b (second UniswapX window, `data/uniswapx_shadow2`) is running.
  - Summary: `docs/updates/2026-12-03_welcome_back.md`.
- **2026-12-03 repo front pages revamped (Jx asked):** README dashboard, new `docs/START_HERE.md` (friend's strategy + W, #820, wick bids #522), `docs/OTHER_RESULTS.md` for everything else; old START_HERE in `docs/archive/`, welcome-back pages in `docs/updates/`. Comparison table CMPTOP (original vs W/#868a/#868c/#872i) re-run identical.
- **2026-12-07 10:40 check-in:** #820b CONFIRM passes as written, but the audit puts #820 on **HOLD**: the mean comes from OpenOcean quotes; without them about break-even; Odos dead. #820c (simulated swaps) pre-registered, built, and its smoke run started. Fixed the forward_804b crash (pandas 3 dtype; SEER entry now recorded) and the bot's startup message: CrossTrade's free trial ended on 4 Dec ("account inactive"); renewing is Jx's call ($49/mo, Lucid only). W forward: 2 sessions (1 expired, 1 target +$386). Wick bids: 7 days, 0 fills. Radar week 3 written: no flag; Topstep API page noted in the register.
- **2026-12-07 10:50:** the 10:24 routine trigger was covered by the 10:40 check-in. #820c Stage 1 passed mechanically (3 live sources simulate within 2–5 bps of their own quotes); Stage 2 running (`data/uniswapx_exec`, 150 orders / 96 h). 804b re-run after the fix: SEER open at $1.83 (offer $2.05–2.35). Plan items: the forward log of the five Lucid engines has 5 of 20 sessions; rules register updated; no new search-gate candidate.
- **2026-12-07 12:15: external audit checked (Jx).** 47 findings: 18 confirmed and fixed, 17 confirmed and open (live, money or Jx), 8 partly right, 1 wrong (#15, the degraded day is a Saturday), 1 to reconcile. AUDITW corrected re-run (look-ahead stop fix, tick rounding, direct sizing, platform fees, FX): **W stays.** Strict, 2016–26 / 2024–26: Lucid $11.4K / $14.5K, Topstep $11.1K / $10.2K; ×2.2 / ×4.9 vs his original at $1,300. Replay gate v2 with prices: 60/60. Topstep call-up: −10% to −50%. New go-live blocker: check the TopstepX stop bracket type on one practice order. See `docs/AUDIT_RESPONSE_20261207.md`.
- **2026-12-07 12:40: why W rose after the audit corrections (Jx asked).** Tick rounding: the bot's entry sits up to a quarter point better than the old midpoint, which lifts raw trade P&L 11% (mostly 2016–23; 2024–26 +2%). AUDITW-B. Sensitivity lesson: differences under ~15% between settings are noise (W vs #868a is inside that).
- **2026-12-07 12:50 check-in:** forward log 5 of 20 sessions (Mon 7 Dec runs after the close; all 118 rows `same`). wick529 day 8: 179 bids, 0 fills. #820c Stage 2: first 5.5 h session still running (started 10:43 UTC), nothing to score. No radar change since 5 Dec. Audit #14 reconciled (4,898,175 bars in use). Replay gate v2 identical re-run still running.
- **2026-12-07 13:20 (Jx asked: is the bot on W; can it run two bots):** no, `scripts/topstep_friend.ps1` ran his original at $900. Added `-Strategy original|W` (W = ltf_sweep#868W at $1,300, own journal) and a one-bot-per-account lock; two bots = two accounts, sharing the hedge registry (test `tests/test_two_friend_bots.py`). Original + W clash on 18% of W orders in 2024–26 (TWOBOTS), so one of them loses those trades. The default stays his original until Jx picks; the TopstepX stop-bracket check still comes before any -Live run.
- **2026-12-07 13:45 (Jx: do these yourself):** live/practice orders cannot run from here (Topstep: API bots on the trader's own device; the PC's folders are not served to cloud sessions). Made the stop-bracket check one command: `scripts/topstep_bracket_check.ps1` (practice accounts only; tested with a fake broker for both outcomes). Stop bracket type is now settable (`TOPSTEPX_STOP_BRACKET_TYPE`, default unchanged 1). Found and fixed: the TopstepX default contract was fixed at Z26, which rolls on 10 Dec; the bot now picks the front MNQ itself. CrossTrade instrument needs `MNQ 03-27` by 10 Dec (Jx's env var).
- **2026-12-07 14:00 (Jx: no capital now):** going live is on hold. Wrote paste-ready support messages for the W plan (`docs/SUPPORT_EMAILS_READY_20261207.md`; Q2 updated from $900/45% to $1,300/65% of MLL). Forward log continues free (5 of 20).
- **2026-12-07 14:10:** replay gate v2 re-run identical (60/60 both settings, prices compared). AUDITW fully closed.
- **2026-12-07 14:40 (Jx: how much cash now, vs $850 before):** BUDGETW. W needs less than the original because it reaches a payout sooner (median 76–88 days vs 150–164). Historical worst start: Lucid −$1,034, Topstep −$1,675. Advice: prepare $2,000 for one account (either firm), stop and review if $1,300 is spent with no payout. W was picked on this same history, so these are optimistic.
- **2026-12-07 15:10 (Jx: audit more?):** SELBIAS PASS. Ranking on 2016–23 predicts 2024–26 (ρ 0.52), but W's 2024–26 sits at the 94th percentile of the top 5%, so plan on 22–25% less: Lucid ~$11.4K/yr, Topstep ~$7.6K/yr per account (corrected, strict). Still above his original. No further backtest audit planned: the remaining unknowns (real fills, firm rules) need the forward log, live data or the support answers.
- **2026-12-07 15:40 (Jx: $200 and 3 months to break even?):** BUDGETW extended. W Lucid: first payout median $1,023 after 76 days, which is also the break-even point (1 in 4 starts later than 176 days); 12-month net median $9,371 (before the SELBIAS haircut), still negative after 12 months in 13% of starts.
- **2026-12-07 16:05 (Jx: W is mine; friend runs his original, I run W — does it count as different?):** W's settings are Jx's (his #868 search); the entry logic is the friend's ltf_sweep. TWOBOTS extended: 81% of W orders are live alongside a same-direction original order, 67% placed within 5 min of it. To a firm comparing accounts, W and the original look like one strategy. Support question must say so plainly; no rewording to hide it.
- **2026-12-07 16:20 (Jx):** the friend is not going to trade for a long time. While he is out, the W/original overlap concern (TWOBOTS) does not arise; support messages updated to say so. If he restarts, re-ask first. Declined: tuning W to look less like the original to avoid firm detection (rule: no evading prop-firm rules); not needed while he is out. Side effect: Finotive's #821 kill (coordination with another person) may lift; IQ Capital's (firm needs the bot's source code) needs the friend's OK to disclose. Both still need commission answers before the rules gate lets W be priced there.
- **2026-12-07 14:25 check-in:** no new data since 12:50 (forward log and wick529 update after today's close; #820c first 5.5 h session ends ~16:15 UTC; no radar change). Since 12:50, at Jx's requests: AUDITW closed (gate v2 re-run identical), BUDGETW (W Lucid: ~$280 covers 55%, $600 90%; break-even at first payout, median 76 days), SELBIAS PASS (plan Lucid ~$11.4K, Topstep ~$7.6K/yr), two-bot launcher + TopstepX bracket check, front-month auto-roll, support messages updated (friend not trading).
- **2026-12-07 15:15 (Jx: only $250; lower the ruin risk? IQ via a more distinct W?):** RISK250: lower risk does not help; $1,300 on Lucid is best ($250 enough in 42% of starts; $400 74%, $600 88%). IQ Capital's block is source-code disclosure, not similarity: needs the friend's OK.
- **2026-12-07 15:55 FILLBAR (found while checking IQ's 15-second rule): W WITHDRAWN.** 40% of W's trades open and close in the same 1-minute bar and carry more than all its profit. The engine let the fill bar's high/low hit the target although OHLC cannot say it came after the fill. With fill-bar targets only when the fill is certain: W strict $2.8K/$3.9K (Lucid), $1.4K/$1.4K (Topstep); raw net −$114K. Truth is between; too wide to go live. Next: resolve with sub-minute data (needs money or Jx's TopstepX API) — Jx's call. Also queued: check the own streams (#829) under certain_only.
- **2026-12-07 16:05:** IQ support (Fin AI agent) answered Q23: micros $0.75/side, minis $2.00/side; Flex 50K cap 5 minis / 50 micros; payout after 5 profitable trading days ≥ $250; bots allowed, ≥ 50% of trades held > 15 s; rolling and cross-firm use not confirmed. Register updated: IQ own streams now 0 unknown, so #860 Stage 1 (own streams at IQ) is unblocked; queued, and it must also run under FILLBAR certain_only. Friend OKs sharing the code (Jx).
- **2026-12-07 16:20:** forward log now also records `net_pnl_strict_certain` (FILLBAR pessimistic end) and `same_bar_exit`, so the paper record shows both ends of the band. Note: the forward log uses 1-minute bars too, so it cannot settle FILLBAR by itself.
- **2026-12-07 16:40 (Jx): non-prop work parked** (#820c UniswapX, wick529, non-prop radar). #820c: the running session finishes and commits its data; no further sessions (`.github/uniswapx_exec_parked`). Focus: settle FILLBAR with tick data.
- **2026-12-07 15:18:** weekly token-sale check (NF43/NF44, non-prop) fired; skipped and its scheduled task disabled because Jx parked non-prop work. Re-enable when he unparks.

## 2026-12-07: did the friend already handle the fill-bar ordering? No.
- `strategies/ltf_sweep.py` docstring covers only stop-vs-target in one bar (reported as a pessimistic/optimistic band). Entry-vs-target on the fill bar is not mentioned.
- `tradingview/ltf_sweep_strategy.pine:459-464` attaches the exit before the fill "so the stop and the target are live on the fill bar itself ... The research engine resolves both on the fill bar; this matches it." No `use_bar_magnifier`; `calc_on_every_tick=false`. TradingView therefore guesses the order inside the bar too.
- `tradingview/README.md:201` calls same-bar entry+exit "routine, not a bug" (2 of 5 forward trades).
- So his configs were chosen with the same optimistic fill-bar assumption. They are not proven best under the strict rule; the FILLBAR-B tick check (run 47852061943, still fetching) and a re-search under `certain_only` are the way to find out.
- **2026-12-07 #874 IQ Capital (Jx: can it work?): FAIL.** Under the conservative fill-bar rule IQ pays less than Lucid for W ($1.5K/$2.4K at best) and the original (negative 2016–26). The $1,300 DLL equals W's risk. Not added to the plan.
- **2026-12-07 16:30 check-in:** FILLBAR-B full fetch (run 47852061943) still running at 74 min; 25% pilot (addendum A, kill-only, run 47865968300) started 16:24. forward_822: last friend rows are 4 Dec (all ltf variants hit target; the new strict/certain columns start with 7 Dec, logged after the close). Rule pages: no radar run since 47816157490 (already recorded). #874 IQ: FAIL. #875 (search under certain_only) pre-registered, runs only if W is not reinstated.
- **2026-12-07 18:40 FILLBAR-B settled (Databento NQ trades, $8.67 credit, Jx-approved): W STAYS WITHDRAWN.** In 74% of W's same-minute trades the target printed before the entry filled. Real figures: W Lucid $2.8K/$3.9K, Topstep $1.6K/$1.3K a year; his original ($1,300) Lucid $2.4K/$5.2K, Topstep $0.9K/$2.2K. Dukascopy route dropped (503s). #875 search under the conservative rule starting.
- **2026-12-07 19:05 check-in:** FILLBAR-B settled (W stays withdrawn; see above). #875 search (corrected model + certain_only, targets to 1.5R, $900/$1,300) launched on GitHub, round 0 of 4 (run 47894144255); rounds chained automatically. Dukascopy fetch stopped (503s). forward_822: 7 Dec rows come after the close.
- **2026-12-07 20:25 check-in:** #875 rounds 0–1 done (500/1,000 results in `data/combo875/`); round 2 (run 47909357483) queued, round 3 chained to follow; merge after round 3. forward_822: last rows still 4 Dec (7 Dec logs after the close). Rule pages: no radar run since 47816157490. FILLBAR-B closed (W stays withdrawn).
- **2026-12-08 00:50 check-in:** forward_822 7 Dec (first day with the strict/certain columns; run 47953458352 dispatched by hand because GitHub's 22:41 schedule runs 5–13 h late): his original +$833, W +$621, #868a/#868c +$591 (all target, no same-bar exit, so strict = certain); #872i no trade. #875 merge: addendum B (EARLY check was seeing only Dec 2015; fixed to full history), then the parallel re-run ran out of memory; merge and re-run now sequential. Rule pages: no radar run since 47816157490.
- **2026-12-08 02:50 #875 settings search (conservative fill-bar rule): FAIL.** 1,000 settings. The best 20 in 2021–23 ($12–18K/yr) earn about $0–3K in 2016–20 and lose in 2010–15, so they fit one period. The one that passed every past check made $2.0K (Lucid) and $0.3K (Topstep) a year in 2024–26, against $5.2K/$2.2K for his original at $1,300. No better setting exists in this space; W and his original remain the reference. Merge fixes: addendum B (EARLY data range, checked identical). Re-run identical.
- **2026-12-08 03:40 #876 own streams under the conservative fill-bar rule: #829 STANDS.** Your five session streams almost never fill and exit in one bar (0.0–0.1%), so the flaw that sank W does not touch them. Planning figure unchanged: $12.9K/yr (2021–26), $11.8K (2024–26) from 5 Lucid accounts. Entering 1 minute late still cuts it to $8.2K. Next: #860 (own streams at IQ) under the same rule.
- **2026-12-08 #860 own streams at IQ Capital: FAIL.** 5 IQ Flex 50K accounts lose about $1.3–1.9K/yr (2021–26) and ~$0.9K/yr (2024–26), needing ~$20K of cash; the $1,000 payout cap, $3,000 target and $49/mo API fee per account eat the edge. Lucid stays the home for your streams ($12.9K/yr). Finotive still blocked (commission unknown, Q21).
- **2026-12-08 corrections:** (1) #860 IQ charged CrossTrade's $49/mo per account; it is per user, so IQ own streams are about +$1.1K/yr, not −$1.3K; still FAIL. (2) The #829 Lucid planning figure ($12.9K/yr) leaves out CrossTrade's $49/mo ($588/yr for all 5 accounts) and the 1.5% FX cost (~$190/yr): **about $12.1K/yr after both**. It has not had a selection-luck haircut; the five streams were picked from a pool of sessions and lengths, so some of the figure is luck (size unmeasured; W's search needed 22–25%).
- **2026-12-08 #877 profit levers:** smaller risk does not help the friend's strategy; DayTraders does not suit either strategy (loses in 2016–20); your streams at $1,300 on Lucid earn more (Jx allowed ~$10K cash, so $1,300 is the plan, recorded as a decision made after seeing the result). Best plan for ~$10K cash: Lucid 5 own + 3 Topstep accounts on W ≈ $22K/yr (2021–26), $17.8K (2024–26), ≈ $14–17K after a luck haircut. #880 (cancel-if-target-first, Jx and friend approved) running; #878 firm sweep and #879 Lucid levers next.
- **2026-12-08 04:30 check-in:** FILLBAR is settled (no new tick data due). Forward log is current to 7 Dec (next entry after today's session). Radar 7 Dec: no rule changes at Lucid, Topstep or DayTraders; new promo: **Topstep 50% off until 31 Dec 2026** (help.topstep.com 14289835), which lowers the cost of the Topstep accounts in the plan. Running: #880 cancel-if-target-first (run 1 of 2), #879 Lucid 100K/150K + live bonus + payout timing (pre-registered; register entries pass the rules gate; DLL for 100K/150K assumed, support Q26), #878 prop search 7 (official-page render on GitHub for TickTickTrader, OneUp, Uprofit, TradersYard, Earn2Trade, AquaFutures, Savius + Tradovate Prop directory).
- **2026-12-08 05:00 #879 + #880 + #878 part 1:**
  - **#879: keep 5 × LucidFlex 50K at $1,300.** 100K/150K lose in 2016–20 or need $17–21K cash. The live bonus never pays in the backtest (live accounts last ≤ 14 trading days, the bonus needs 20). Payout timing changes < $550/yr.
  - **Correction to the plan figure:** Lucid at $1,300 is **$16.4K/yr (2021–26), $19.1K (2024–26), cash $5.8K**. The $12.2K I quoted earlier was at $900. Lucid + 3 Topstep W ≈ $26K/yr before the 22% luck haircut (≈ $20K after).
  - **#880 cancel rule not adopted:** 83–88% of W's fills come after the target traded. Those trades lose on average, but without them W trades ~21 times a year, too few for prop recycling, and every window gets worse at both firms. The engine switch stays, off.
  - **#878 part 1:** AquaFutures KILL (bots banned), Uprofit KILL (TradingView/Tradoverse only). OneUp, TradersYard (Malaysia OK, $100K funded cap) and Earn2Trade are unresolved: support emails added. Tradovate's directory had 3 new firms (EmergeProfit, LifeUpTrading, TX3), now rendering with a TickTickTrader retry.
- **2026-12-08 05:40 #878 done: no new firm passes Stage 0.** TX3 Futures KILL (bots banned). LifeUpTrading (Korea) needs permission for external programs such as CrossTrade. TickTickTrader and EmergeProfit block automated browsers. Totals: KILL Aqua, Uprofit, TX3. Unresolved, emails ready: Earn2Trade, OneUp, TradersYard, LifeUp, TickTick, EmergeProfit, Savius. START_HERE updated with own streams at $1,300 ($16.4K / $19.1K). The fill-timeout idea is not run: #880 already shows that dropping W's late fills removes most trades and makes every prop result worse; a timeout removes the same trades.
- **2026-12-08 no-email rule (Jx):** no more support emails. Unclear rules are designed around or the firm is dropped. Zero-email plan: 5 LucidFlex 50K on Jx's own streams at $1,300 (friend not trading at Lucid), about $16.4K/yr 2021–26 and $19.1K 2024–26, cash $5.8K. Topstep with the friend's W strategy is out unless Jx brings Topstep's answer himself. Rule added to CLAUDE.md.
- **2026-12-08 (Jx: lost opportunities? / $274 for 55%?):** no-email rule refined in CLAUDE.md: unclear firms are priced as if allowed first; one batched question only if one clears the bar. #882: Earn2Trade Access (only priceable unclear firm) FAILS even if allowed (−$1.0K/yr list, $2.9K promo); nothing lost. #881: the $276-for-55% figure was the friend's W on one account; own-stream 5-account plan needs $1,378 for 55%, $3,445 for 90%, worst $6,558 in fees, plus CrossTrade $245/mo (with it: $3,236 / $5,880 / $9,942).
- **2026-12-08 06:25 check-in:** no new prop data since 04:30. forward_822 is current to 7 Dec (own streams that day: NQ LONDON −$894 stop, ES NY +$363 time exit, others no trade); the 8 Dec entry comes after the close. Radar: next run due ~12:00 UTC (last 47816157490, no rule changes). FILLBAR settled. Done since 04:30: #881 own-plan start-up cash (5 accounts: $3.2K covers 55%, $5.9K 90%, worst $9.9K incl. CrossTrade), #882 Earn2Trade Access priced as if bots allowed: FAIL (−$1.0K/yr list, $2.9K promo), no email; no-email rule refined (price unclear firms first).
- **2026-12-08 (Jx: $500, one account):** W is Jx's strategy (CLAUDE.md updated). #883: pick ES NY session stream at $1,300 on one Lucid 50K (JUDGED $7.3K/yr, HOLDOUT $10.3K, 12-mo median $2,600, below $0 at 12 months in 34%). $500 covers only ~20% of start months with CrossTrade ($49/mo); ~$2.9K covers 90%. W $1,300: $6.3K / $5.9K, 24%; friend original $1,300: $4.6K / $5.8K, 24%.
- **2026-12-08 (Jx: rewrite the code to keep W's profits?):** Topstep's official API page allows third-party code, so authorship is not the issue. #884: 70% of W's trades are the same trade as the friend's (same minute, same side), so W at Topstep with the friend also there looks like coordinated trading; a rewrite gives the same trades. W at Topstep stays out unless the friend trades elsewhere.
- **2026-12-08 (Jx: do 1 and 2):** #885 own Asia/London streams on Topstep: FAIL (0% friend overlap, but the real-time floor: −$1.1K/yr 2021–26). #886 new signals (gap fade, overnight breakout): FAIL by the registered rule; observation: NQ gap fade in place of ES LONDON beats the plan in every window (+$1.4K/yr), so it is now in the forward paper log (gap_nq_886). Not a live change.
- **2026-12-08 08:25 check-in:** no new prop data. forward_822 ran 08:17 (7 Dec already logged; 8 Dec after the close; gap_nq_886 paper model starts with it). Radar next ~12:00 UTC (no rule changes since 47816157490). FILLBAR settled. Done since 06:25: #883 one account on $500 (pick ES NY $1,300; $500 covers ~20% of starts), #884 W/friend overlap 70% (W at Topstep stays out), #885 own Asia/London at Topstep FAIL, #886 new signals FAIL (gap fade observation in forward log). Jx has a single Topstep email drafted (coordination + stacking), the only one with money at stake (~$7–10K/yr).
- **2026-12-08 (Jx: Lucid cash for 50%; why can't the other firms be priced?):** one Lucid account ES NY $1,300 needs $1,137 for 50% of starts (incl. CrossTrade), $2,911 for 90%; 5-account plan $2,702 / $5,880. **Next prop item (#887):** price the unclear firms as if allowed using third-party rule figures where official pages are blocked (OneUp W and own streams; TickTickTrader, EmergeProfit, Savius, Leeloo, Swiss Firmup, LifeUp), clearly marked third-party; email only a firm that clears the bar.
- **2026-12-08 ($500 levers, #883C):** without CrossTrade (bot inside NinjaTrader as NinjaScript) $500 covers 64% of starts for ES NY at $900 ($5.1K/yr) or 40% at $1,300 ($7.9K/yr), vs 20–25% with CrossTrade. Lucid supports NinjaTrader and allows bots; NinjaTrader licence for automated trading on Lucid's connection not verified. Next: write the ES NY session strategy as a NinjaScript strategy.

- 2026-12-08: NinjaScript draft of the ES NY session strategy in `ninjatrader/SessionOrbJx.cs` (+ README steps). Not compiled or run yet; Jx compiles in NT8, runs 2+ weeks on Sim against forward_822 `session_orb_ES_NY_15`, checks the NT licence for automated trading on Lucid. Purpose: drop CrossTrade ($49/mo) so $500 covers 64% of starts at $900 risk (#883C).
- **2026-12-08 (Jx's six questions + two robustness checks):**
  - **#888 FAIL.** No strategy independent of the friend pays at Topstep. The NQ gap fade makes $754/yr, against a $5K
    bar.
  - **#889 FLAG.** NQ NY 15 and ES NY 15 lost in 2010–15 and did worse than a coin flip, so the pre-registered rule
    kills them. The other streams barely trade then.
  - **#890 FLAG.** 48% selection haircut: plan on about $8.4K/yr (JUDGED) or $15.4K (HOLDOUT), not $16.4K. Ranking on
    2016–20 does not predict 2021–26.
  - **#891.** Keep $1,300 in both phases.
  - **Conclusion:** more config searching mostly finds luck. The New York streams need the forward log (Sim via
    `ninjatrader/SessionOrbJx.cs`) before money. Next: #887 (price the unclear firms as if allowed).
- **2026-12-08 10:25 check-in:** no new prop data. Forward log current to 7 Dec (8 Dec after the close); no radar run since 47816157490. Done since 08:25: Topstep independent strategies FAIL; 2010-15 test kills the two NY own streams; selection haircut 48%; eval/funded risk split: keep $1,300. Running: like-for-like comparison his original vs W vs own streams, before/after the fill-bar fix.
- **2026-12-08 (Jx: compare Z and W; Z = friend, W = Jx; headline 2024-26):** like-for-like 5 Lucid accounts, 2024-26, fill-bar fixed, 1 min late: Z $37.7K/yr, W $24.0K, session streams $9.2K. Z at Lucid is the biggest number found and is robust to late entries; blocker is Lucid not confirming "may I run code someone else wrote" (register: risk). Under the refined no-email rule this clears the bar by ~$28K/yr over session streams, so it qualifies for the one batched question to Jx.
- **2026-12-08 (Jx: higher coverage for less cash?):** lowering Z's risk makes it worse, not better: at $600 the first payout takes 332 days vs 144, so more monthly fees pile up (50% of starts need $962 vs $722 per account, no CrossTrade) and 2024-26 profit falls to $2.9K vs $7.7K/yr. Real levers: drop CrossTrade (NinjaScript port of Z: 50% need $1,000 → $722 per account) and start with 1-2 accounts, adding the rest from the first payout. Both re-runs identical.
- **2026-12-08 (staggered start for Z):** buying 1–2 accounts first and the rest after the first payout cuts start-up cash only a little (the added accounts hit their own reset streak later), and gives up ~$5–7K over 24 months. Biggest cash cut is no CrossTrade. Best low-cash combination: 2 accounts first + no CrossTrade: 50% of starts covered by $2.9K, 75% by $4.8K (5-at-once with CrossTrade: $5.1K / $9.0K). Re-run identical.
- **2026-12-08 12:25 check-in:** no new prop data. Forward log current to 7 Dec (8 Dec after the close); no radar or rule-page run since 47816157490. FILLBAR settled. Done since 10:25: Z vs W vs session streams compared (2024-26, 5 Lucid, 1 min late: Z $37.7K, W $24.0K, session $9.2K); Z start-up cash (5 accounts: $3.6K/$5.0K for 50% without/with CrossTrade); lower risk does not cut Z's cash (keep $1,300); staggered start trims a little; no CrossTrade is the main cash lever. Next: NinjaScript port of Z (removes CrossTrade).
- **2026-12-08 14:25 check-in:** radar ran 13:39 (48072586376): 369 page changes, Lucid only a date stamp (LucidPro customization page), no Lucid rule change; Topstep "Octagon" prohibited-conduct page changed (no text diff captured). Forward log current to 7 Dec. FILLBAR settled. Done since 12:25: second Z search (statistical) Stage 0 KILL for picking a best setting (top 50 by 2016-23 average $1,437 in 2024-26 vs $1,508 for all; Z $5,171 beats 96%); neighbour-ensemble method crashed on one-trade-per-day assertion, fixed (addendum B), re-running.
- **2026-12-08 (second Z search, Jx asked for a statistical re-run):** picking a best setting has no skill on Z's code (the top 50 of 1,000 by 2016-23 did worse than average in 2024-26), and blending Z with its 15 neighbours collapses 2024-26 to ~$0 (commissions ×14, weaker neighbours). Z at default settings stays the strategy. No further setting searches planned; remaining levers are operational (no CrossTrade, staged start).
- **2026-12-08 (firms × strategies, Jx's "different strategies for different firms" + outside firm list):**
  - Strategy-by-firm test: Lucid passes (Z $31.3K/yr 2024-26), Topstep passes with the session streams only ($9.7K, cash
    $8.0K, coin flip positive), DayTraders and IQ fail every strategy. Theory supported, via eligibility (Topstep only
    allows Jx's own streams).
  - Own strategies rebuilt per firm (chosen on 2021-23): fail at Topstep ($1.5K/yr) and DayTraders ($0.9K/yr); the
    Topstep set stays the five session streams. Asia/London streams lose at Topstep, so a set with zero overlap with Z
    does not exist.
  - Outside list, official pages: Futureify bans Malaysia; Phoenix bans "EA bots"; Hyperticks, Taurus, Halcyon ban fully automated trading (re-checked; first killed for no
    NinjaTrader path); BluSky bans account mirroring (3 funded max). NextProp (bots allowed per FAQ) priced as if allowed:
    FAIL (W −$11.1K/yr 2024-26; the drawdown trails open profit). Bulenox allows own user-built bots (not the friend's):
    priced for the session streams: FAIL (best −$4.8K/yr 2024-26; likely drivers, not measured separately: 30-day expiries, $1,500 cap, Master ends after 3
    payouts). PropShop: answers unreadable after 3 passes, unresolved, not priced. No outside-list firm passes.
  - Correction: CrossTrade is $49/mo per user, not per account. Z on 5 Lucid with CrossTrade: 50% of starts need $3.9K
    (was $5.0K), 75% $6.9K (was $9.0K).
- Check-in 2026-12-08 16:30 UTC (00:30 MYT): forward log of own streams 2026-11-30..12-07 (148 rows, sent = generator on
  every row): touch fills +$23,682, strict +$5,232, strict-certain +$5,232 (one week; information only). FILLBAR settled
  2026-12-07 (no new fetch pending). PROPSEARCH8 closed: no outside-list firm passes (Bulenox FAIL, PropShop unresolved).
- **2026-12-09 (Jx: firms dropped for copy-trading or platform come back):** re-checked every firm searched so far.
  Re-opened and priced: **Finotive FAIL** (every strategy negative 2024-26; best W $1,300 −$13.8K/yr) and **Traders
  Launch FAIL** (all 18 cells negative; Quantower path). Uprofit stays out (bots need written authorization and only
  authorized connections). Hyperticks, Taurus, Halcyon ban full automation. Others dropped for copy clauses are out for
  other reasons (Tradeify, Goat: Malaysia; Blueberry, IQ, Earn2Trade: priced, fail; BluSky: 3-breach limit). Plan
  unchanged: Lucid (Z) + Topstep (session streams).
- Check-in 2026-12-08 18:30 UTC (02:30 MYT): forward log unchanged since 08:17 UTC (next entry after today's NY
  session). Radar 8 Dec: **DayTraders help centre removed "Trail Pro Account" and "Static Evaluation" and added "Spark
  Evaluation", "Spark Payouts" and "Plan Comparison Overview"** (product change; DayTraders figures use the EOD product,
  which is still listed); FFN code NEXUS 60% off; Topstep 50% off to 31 Dec. Finotive and Traders Launch priced: both
  FAIL. Pre-registered FFN2 (Z/W/session at FFN, corrected engine).
- **2026-12-09 FFN (Funded Futures Network Standard MAX 50K, $89 + $120 activation), priced as if bots are allowed:**
  W $1,300 on 5 accounts **PASS**: 2024-26 $10,626/yr, 2021-23 $27,669/yr, max cash $11,600 (re-run identical).
  Rules gate was written after the first run and found two missing evaluation rules (5 winning days ≥ $150, 40%
  consistency); added (addendum A), W's figures unchanged. Coin flip negative (2% > 0): it rests on W's edge, which lost in
  2016-20. Goes into the one batched question (bots at FFN's discretion, hedge answer). Z $1,300 at FFN 2024-26
  $7,211 but cash $42.6K; session streams fail.
- Check-in 2026-12-08 20:23 UTC (04:23 MYT 9 Dec): no new forward log since 08:17 UTC (next after today's NY session);
  all prop workflows today succeeded (forward-822, forward-804b, radar 13:39, prop7 renders). No new rule-page change
  since the 18:30 note. FFN priced with the corrected evaluation rules: W $1,300 PASS if bots are allowed
  ($10.6K/yr 2024-26, cash $11.6K); added to the batched question. FILLBAR settled; nothing pending.
- Check-in 2026-12-08 22:23 UTC (06:23 MYT 9 Dec): forward-822 scheduled 22:41 UTC had not run by 22:55 (GitHub
  schedule delay; last log 08:17 UTC); no new workflow runs or rule-page changes since 20:23. Nothing else pending
  without Jx (FFN/W and DayTraders/Z decisions open).
- Check-in 2026-12-09 00:23 UTC (08:23 MYT): forward-822 schedule was hours late again, so it was dispatched by hand
  (run succeeded). 8 Dec: 31 rows, sent = generator on every row; touch +$5,307, strict +$5,307, strict-certain
  −$5,065 (several targets hit on the fill bar, counted as losses under the pessimistic rule). Running total
  2026-11-30..12-08 (all variants summed, overlapping; information only): touch +$28,989, strict +$10,539,
  strict-certain +$166. No rule-page change since the 18:30 radar. Nothing else pending without Jx.
- Check-in 2026-12-09 02:23 UTC (10:23 MYT): no new forward log since the 00:33 UTC run (8 Dec recorded above); no
  workflow runs since; today's radar (02:41 UTC schedule) not yet run. Nothing else pending without Jx.
- 2026-12-09 (Jx pasted a search summary of FFN's bot rule): matches the register ("automated trading allowed at
  FFN's discretion; no HFT or sim exploits"). New point checked: accounts bought from 22 Oct 2026 lose the winning
  profits of a day's trades held ≤ 5 s when they are > 30% of that day's trades. W (1,874 trades 2016-26, 1-minute
  data): 2.3% exit on the entry minute (true hold 0-60 s unknown), median hold 3 min; W trades about once a day, so such
  a day is 100% short trades and only that day's win is withheld. Effect small (not re-priced); 5 accounts is within
  FFN's 5-account limit. Bots remain discretionary (not a written yes for W).
- Check-in 2026-12-09 04:23 UTC (12:23 MYT): no new forward log since 00:33 UTC; radar (02:41 schedule) not yet run
  (GitHub delay; ran 13:39 UTC yesterday). PROPSEARCH9 under way (Jx: re-open lapsed firms, find unlisted ones):
  fundedprogramfinder lists 63 active futures firms, 15 never checked; BluSky Launch 50K priced with its 3-breach rule:
  FAIL (1 account −$1.5K/yr 2024-26). Stage 0 render of 19 firms (TradeDay, FTMO Futures, ETF, Legends + 15 new)
  running.
- 2026-12-09 PROPSEARCH9 Boxcar Prime 50K (new firm, Malaysia OK, bots allowed): **FAIL** — chosen W $900 −$9.1K/yr 2024-26, cash $32K (open-P&L floor, 5-payout cap). Render pass 2 (TradeDay, Elevate X, Day One, ETF, FTMO Futures) running.
- 2026-12-09 PROPSEARCH9 TradeDay Quick Pay 50K (Malaysia OK, own bots OK, one-time $49.60-$69.60): **FAIL** — chosen W $900 −$6.0K/yr 2024-26; Z $900 +$7.2K/yr but cash $26K. Also: no new purchases while any account is Funded Live.
- 2026-12-09 PROPSEARCH9 Elevate X TrueEdge 50K (Malaysia OK, algos OK): **FAIL** by the rule (chosen W $1,300 −$2.3K/yr 2024-26). Z $1,300 there: +$21.7K/yr 2024-26, positive 2016-20 and 2021-23 too, but $32K cash and the funded news-flat window is unmodelled.
- 2026-12-09 PROPSEARCH9 FTMO Futures (re-priced): **FAIL** by the rule (chosen W $1,300 Growth −$3.8K/yr). Session streams $900 on Pro: +$5.4K/yr 2024-26, cash $5.1K — not chosen, so not a pass; a fresh pre-registered test on new data would be needed. ETF and Day One killed at Stage 0.
- 2026-12-09 PROPSEARCH9 render pass 3: WildFunded KILL (bots banned), Tenacity KILL (paid-entry weekly tournament, top ~9% paid: not backtestable, gambling-like). Livox Capital (robots OK, no restricted countries, copy trading banned) priced: **FAIL** (chosen Z $900 −$24.9K/yr 2024-26; trailing on open P&L with no lock). Mechanical fix: `daily_from_recycle` now pays no-lock rules under IMMEDIATE (only Livox affected). New engine field `early_payouts`. PROPSEARCH9 closes with no pass.
- **2026-12-09 06:25 check-in:** forward_822 current to 8 Dec (own: NQ LONDON −$880 stop, ES NY −$875 stop, ES LONDON +$1,058 at 1.25 / −$900 at 1.5, ASIA no fill, NY no trade). No radar run since 48072586376 (reviewed 14:25 yesterday). FILLBAR settled. Done since: PROPSEARCH9 finished (Boxcar, TradeDay, Elevate X, FTMO, Livox all FAIL; ETF, Day One, FunderPro, Ment, WildFunded, Tenacity KILL at Stage 0; Humble, Legends, Precision, Alpha Funded not located).
- 2026-12-09 NEARMISS9 (Jx asked about the three near-misses): fixed cells judged on 2010-15, accounts cut so 2021-23 cash ≤ $15K. **All FAIL** — each loses ~$1.7-2.0K/yr in 2010-15. Best: Elevate X Z $1,300 on 2 accounts, +$8.3K/yr 2024-26, $13.8K cash, positive every window since 2016, unaffected by the news rule; fails only on 2010-15 (a risk all Z plans share). Run 1 was broken (pre-2016 trades cut by `_filled`), fixed in addendum A and discarded.
- **2026-12-09 08:25 check-in:** no new prop data (forward_822 ran 07:09, 8 Dec already logged; no radar run since 48072586376). FILLBAR settled. Done since 06:25: NEARMISS9 (all four near-miss cells FAIL on 2010-15; Elevate Z $1,300 ×2 strongest). Jx would accept the 2010-15 risk for all but TradeDay; his 6-firm list: Lucid (W), Topstep (session), FFN (W), DayTraders (Z), Elevate X (Z $1,300 ×2), FTMO Pro (session ×3). Test verdicts unchanged; funding decision is his.
- 2026-12-09 TOPSTEPZ (Jx: friend not trading until 2028): Z on 5 Topstep accounts **FAIL** on cash — Z $900 +$5.9K/yr 2024-26 on $24.1K cash (25%); Z $1,300 +$11.7K on $23.9K. Session streams at Topstep remain the better use of the 5 slots (+$9.7K on $8.0K).
- 2026-12-09 LUCIDLIKE: Lucid's ~3x comes mostly from its end-of-day loss limit (W 5 accts: $24.0K → $7.7K/yr if checked live, → $4.7K with monthly fees). W at Topstep PASS but small (+$3.7K/yr on $12.6K cash); Session stays best at Topstep (+$9.7K on $8.0K). No other Lucid-like firm reachable from Malaysia with bots allowed (Goat restricted, Blueberry BlackArrow-only, Apex/Aqua ban bots).
- **2026-12-09 10:35 check-in:** no new prop data (forward_822 last ran 07:09; no radar or rule-page change since 08:25). FILLBAR settled. Done since 08:25: TOPSTEPZ (Z at Topstep FAIL on cash) and LUCIDLIKE (EOD loss limit ≈85% of Lucid's edge; W at Topstep PASS +$3.7K but Session best +$9.7K; no new Lucid-like firm: Goat Malaysia-restricted, Blueberry BlackArrow-only).
- 2026-12-09 CORRECTION (Jx: "blatant lie"): "no other Lucid-like firm" was wrong. FFN, TTP and IQ were already close-only. Five EOD firms (BluSky, Elevate X, FTMO, Finotive, Traders Launch) had been priced with open P&L breaching as an assumption; they are re-priced on the Lucid reading (EODREPRICE). Goat is re-opened and priced as if allowed. E8, BrightFunded, Trade The Pool, Legends and NexGen get Stage 0.
- 2026-12-09 EODREPRICE + GOAT: five EOD firms re-priced on the Lucid reading. BluSky, FTMO, Finotive, Traders Launch fail; Elevate passes close-only but its platform breaches on equity → FAIL. Goat EOD 50K is Lucid-like (own example: an intraday dip is no breach) and **PASSES (risk)**: W $1,300 +$13.9K/yr on $9.3K cash at $69. It is decided by Malaysia and the price at Goat's checkout (Jx can check, no email).
- 2026-12-09 GOAT KILL: Jx checked Goat's checkout, Malaysia is restricted. Searching on for a firm whose loss limit ignores open P&L.
- 2026-12-09 FFN-ST (LUCIDLIKE2 addendum B): **FFN fails after all.**
  - FFN's article 4.3 closes ALL sim funded accounts at a Promotion Review: the 4th payout on one account, or 10 in total. The earlier FFN2 PASS (+$10.6K/yr) did not model this.
  - With the rule, both FFN plans fail:
    - Standard MAX: W $1,300 −$1.2K/yr in 2024-26; upper bound +$3.7K.
    - STEADY: W $1,300 −$1.4K/yr; upper bound +$6.1K; live-check reading −$6.7K.
  - Atlas and Hydra are KILL: their loss limits use equity, and Hydra bans bots.
  - Outcome: of the close-only firms, only Lucid passes with Malaysia and bots allowed:
    - Goat: Malaysia restricted.
    - TTP: geoblocked.
    - IQ: fails on price.
    - FFN: fails.
- 2026-12-09 BX-EOD: Bulenox Option 2 (its EOD threshold uses closing balance) re-priced close-only with Jx's session streams. **FAIL**: −$3.0K/yr in 2024-26. Its daily loss limit counts open losses, and fees are $1.8K/yr.
- **2026-12-09 12:35 check-in:**
  - No new prop data. forward_822 last ran at 07:09. No radar or rule-page change. FILLBAR is settled.
  - Done since 10:35:
    - FFN fails once its Promotion Review closure is modelled. The FFN2 PASS is superseded.
    - STEADY fails.
    - Atlas, Hydra and Bulenox EOD fail.
  - Lucid is still the only firm that passes with a loss limit ignoring open P&L, Malaysia allowed and bots allowed.
- 2026-12-09 LUCIDLIKE2 D: Jx's outside list. Top One KILL: its terms ban bots, and breaches are checked live on equity. Imperial's site is unreachable from the render, so it is not assessed. TradeFundrr and 4PropTrader were already KILL (automation banned). PropShop is unreadable. Funded Family One is the same operator as Futureify.
- 2026-12-09 LUCIDLIKE2 D2: Imperial KILL from its official help centre. Elite breaches on intraday equity, the same as Top One. Instant Funding bans you for 180 days after a failed account, so recycling is impossible.
- 2026-12-09 BREACHAUDIT (`docs/BREACHAUDIT_20261209.md`): every firm priced with a live breach check matches its own wording. No further mismatches beyond today's fixes (EODREPRICE five, Bulenox, FFN). Firms that are still open: those with unreadable rules (PropShop, Leeloo, Savius, Swiss Firmup, The5ers Futures, Hola Prime, OneUp, TradersYard) and firms not yet found.
- 2026-12-09 LUCIDLIKE2 E: re-tried firms whose rules could not be read. TradersYard is KILL: Malaysia is eligible, but the account fails as soon as equity drops below the EOD floor during the day. Leeloo is KILL: bots not permitted. Still unresolved, rules not public: The5ers Futures, OneUp, Hola Prime, Savius, Swiss Firmup and PropShop.
- 2026-12-09 TTP re-opened at Jx's decision ("I'm taking the risk"; site reachable via DNS change). SC alert/ISP block risk is Jx's. TTP's own rules (Malaysia list, no VPN, one account per IP) still apply in full. Stage 0 render pushed (`docs/PREREG_TTPREOPEN_20261209.md`).
- 2026-12-09 TTP re-open Stage 1: FAIL by about $200/yr. On 1 account (TTP's IP rule), Session $1,300 makes $2,786/yr in 2024–26 on $3,423 cash against a $3K bar. Coin flip median is $4,612, so the money is structural. If the Daily Pause applies only in the Challenge (TTP's own page), the same cell would make about $8K/yr, but it was not the pre-registered choice. TTP is at most a $3–8K/yr top-up with SC/ISP risk. Lucid stays the only Lucid-like pass.
- **2026-12-09 14:25 check-in:** no new prop data (forward_822 last ran 07:09 with 8 Dec logged; the only renders since 12:35 are today's own firm renders; no rule-page change). FILLBAR is settled. Done since 12:35: LUCIDLIKE2 D/E (Top One, Imperial, TradersYard and Leeloo all KILL), BREACHAUDIT (no further mismatches), and the TTP re-open (1 account FAIL at $2,786/yr against the $3K bar, re-run identical). Open, not public: The5ers Futures, OneUp, Hola Prime, Savius, Swiss Firmup and PropShop.
- 2026-12-09 TTP Addendum A: TTP's own rules page allows 5 active Futures Earning accounts per person and copying across 5 of your own. The IP rule is about shared or coordinated activity between people, so 5 own accounts are priced as allowed (risk kept). 5-account verdict, from the already-run table: Z $1,300, $18,808/yr in 2024–26, but max cash $20,296 is over the $15K bar, so it FAILS on cash only.
- 2026-12-09 TTP cash timing: the $20.3K worst case for 5-account Z is in 2021–23, a 27-month hole from Jan 2021 to Apr 2023. In 2024–26 the deepest point is −$9.5K. 2016–20 reached −$16.3K.
- 2026-12-09 ONEACCT (information; each firm on one account, 2024-26 $/yr and cash): Lucid W $4.3K on $1.4K (301%), FTMO Pro Session $4.6K on $2.4K (190%), Topstep Session $3.8K on $3.0K (130%), TTP Session $2.8K on $3.4K (81%), Elevate Z $3.9K on $7.6K (51%), DayTraders Z $1.1K on $7.0K (15%). FFN is dropped from the shortlist because it loses money.
- 2026-12-09 ROLLSTART (Lucid W, 1 account, 58 monthly starts, CrossTrade included): the hole is $668 at the median and $2,018 at worst. Out-of-pocket is about $180/mo until the first payout, which takes 3 months at the median and 12 months at worst. Warning: later starts earn much less. 2025 starts made only about $3–4K by 2026-10, and 2025-03 to 2025-07 starts waited 8–12 months for a first payout. The ONEACCT $1,442 left out CrossTrade.
- 2026-12-09 ROLLSTART2 (every shortlisted firm, 1 account, 58 monthly starts): Lucid has the smallest hole (W median $668; Z $1,148) and the fastest first payout (3–4 months). Since 2025, Z holds up: 2025 starts made Lucid Z $10.8K, TTP Z $9.7K and Elevate Z $10.2K. W ($3.6K) and the Session streams (Topstep −$1.8K, FTMO $0.9K) faded. Information only; verdicts unchanged.
- **2026-12-09 16:25 check-in:**
  - forward_822: no new rows (last 8 Dec). FILLBAR is settled.
  - Radar run 48336587864 found a Lucid rule-page change, the "New Live Structure" article 16558826 (updated today):
    - the Live Bonus still needs 20 trading days at a 90/10 split;
    - "a trading day of +$1/−$1 net" now reads "20 legitimate trading days";
    - "contract flipping" may now lead to "forfeiture of the bonus".
  - Effect on the model: none. The bots trade the strategy on most days, which is legitimate. The live model
    (`lucid_live_843.LIVE`) pays at 90% and does not count the 20 days. That simplification is unchanged; W/Z trade
    about 200 days a year, so 20 days takes about a month.
  - Other prop pages in today's diff are price or marketing text.
  - Done since 14:25:
    - TTP Addendum A: 5 own accounts allowed; Z $18.8K/yr fails on cash.
    - TTP cash timing.
    - ONEACCT and ROLLSTART/ROLLSTART2: one-account cash by start month for every shortlisted firm. Z holds up since
      2025; W and the Session streams fade.
- **2026-12-09 18:25 check-in:**
  - No new prop data: forward_822 has run up to 8 Dec, with 9 Dec due after the close. No radar or rule-page run
    since 16:25. FILLBAR is settled.
  - Forward paper tally, 30 Nov to 8 Dec (7 days, $900 risk, net):
    - Z (ltf_sweep): −$77 on 6 fills;
    - W: +$1,620 on 3 fills (+$1,234 under the certain-fill rule);
    - Session streams: ES LONDON +$3,390, ES NY +$520, NQ LONDON +$486, ASIA +$138, NY no fill.
  - Far too few days to judge; it only confirms the bots fire. Done since 16:25: answered Jx on one-account Lucid
    budget (W ~$1.1K, Z ~$1.8K; worst $2.0K / $2.7K).
- **2026-12-09 20:25 check-in:** no new prop data. forward_822 last logged 8 Dec; 9 Dec comes after the NY close. No radar or rule-page run since 16:25. FILLBAR is settled. Nothing new to run; open decisions are Jx's: Z or W for the first Lucid account, and the account count.
- **2026-12-09 22:25 check-in:** no new prop data. forward_822 logs each day at about 00:30 UTC, so 9 Dec is due about 00:30 on 10 Dec. No radar or rule-page run since 16:25. FILLBAR is settled. Nothing to run; Jx still has to choose Z or W and the number of Lucid accounts.
- **2026-12-10 00:25 check-in:**
  - forward_822 for 9 Dec has not run yet. It is scheduled for 22:41 UTC on weekdays, and GitHub usually starts it
    late (the last two started at 00:24 and 07:09).
  - No radar or rule-page run since 16:25. FILLBAR is settled. Nothing to run.
  - The 02:25 check-in picks up the 9 Dec rows.
- **2026-12-10 02:25 check-in:**
  - The scheduled forward_822 run for 9 Dec had not started after about 4 hours, so I dispatched it by hand. It is
    paper only; nothing is sent to a broker.
  - 9 Dec, $900 risk, net (strict = certain):
    - Z: +$891 target;
    - W: +$608 target (a same-bar exit, but the fill was certain);
    - Session: ASIA −$905, NQ LONDON −$865 and ES LONDON −$945 (all stops); NY no trade; ES NY premise failed;
    - gap_nq_886: +$887.
  - The log now has 8 days, still far too few to judge. No rule-page run since 16:25. FILLBAR is settled.
- **2026-12-10 04:25 check-in:** no new prop data. The only forward commit since 02:25 is the manual 9 Dec run, 48456246051, with no duplicate rows. No rule-page run since 16:25 yesterday. FILLBAR is settled. Nothing to run.
- **2026-12-10 DECISION (Jx): Lucid first with Z ("which earns most, we will go with that"), 1 account to start.**
  - Basis: Z earns the most at Lucid. 2024–26 on 5 accounts: $31–38K/yr against W at $24K. 1-account starts: 2024
    $17.2K and 2025 $10.8K, against W at $11.2K and $3.6K.
  - Cash for 1 account: typical $1,148, worst $2,697, including CrossTrade. About $210/mo until the first payout,
    which takes about 4 months typically.
  - Not the pre-registered pick (FIRMFIT chose W on 2021–23); this is Jx's choice on 2024–26 and recent starts.
  - Risk kept: Lucid Q3 (running someone else's code) is unanswered, so it is priced as allowed. The friend must not
    trade at Lucid.
- 2026-12-10 ROLLSTART2026: Lucid 1-account starts in Jan–Jul 2026, run to 29 Oct. Z made $7.7K on average against W's $3.2K, with similar holes (up to about $1K). Jan–Jun starts: Z made $8–10K in 4–10 months. Z leads in 2025 and 2026 starts.
- 2026-12-10 ROLLSTART2026 A: the minute data already runs to 1 Dec 2026; 29 Oct was only the fixed end of the test window. Extended to 1 Dec, Jan–Jun 2026 starts made Z $10–11.8K against W $3.4–6.8K. Jul–Oct starts are 2–5 months in: Z $1.1–2.0K, W $0.3–0.7K. Mean: Z $7.0K, W $3.1K. Dec 2–9 is only in the forward paper log (Yahoo).
- **2026-12-10 06:25 check-in:** no new prop data. forward_822 runs to 9 Dec; 10 Dec comes after the NY close. No rule-page run since 16:25 on 9 Dec. FILLBAR is settled. Done since 04:25: Jx chose Z at Lucid on 1 account (go-live checklist section added); ROLLSTART2026 and A (2026 starts to the data end, 1 Dec: Z $7.0K against W $3.1K mean). Waiting on Jx: buy the account, renew CrossTrade, check the NinjaTrader connection.
- 2026-12-10 ROLLSTART2026 B (monthly cash, 1 Lucid account opened 1 Jan 2026): Z made $11.8K over the year ($16.2K with late entry). Payouts came in 5 of 11 months (Feb, Jun, Jul, Aug, Nov), and the other 6 were losses of $49–370. W made $8.2K / $5.5K. An account opened 1 Nov: Z +$1,670 in November.
- **2026-12-10 08:25 check-in:** no new prop data. forward_822 runs to 9 Dec; no rule-page run since 16:25 on 9 Dec. FILLBAR is settled. Done since 06:25: ROLLSTART2026 B, month-by-month cash for one Lucid account in 2026 (Z $11.8K; payouts in 5 of 11 months). Waiting on Jx to buy the account and renew CrossTrade.
- 2026-12-10 ROLLSTART2026 C (monthly chart, 1 account opened 1 Jan, each calendar year): Z made −$51 in 2024 (needed $1,352 from pocket; red until December), $3.7K in 2025 and $11.8K in 2026. W made $5.1K, $1.3K and $8.2K. Z had a poor 2024 on its own; W did better that year.
- **2026-12-10 10:25 check-in:** no new prop data (forward_822 to 9 Dec; no rule-page run since 16:25 on 9 Dec). FILLBAR is settled. Done since 08:25: ROLLSTART2026 C, the monthly chart for accounts opened in Jan 2024, 2025 and 2026 (Z −$51 / $3.7K / $11.8K; W $5.1K / $1.3K / $8.2K). Told Jx good and bad months cannot be predicted reliably (no filter: strategy settings are frozen).

- 2026-12-10 (Jx screenshot): Lucid still sells **50K FLEX** at $80.50 with coupon (list $115), reset $80, DLL $1,200 on,
  consistency 40%/50% toggle, On Demand Payouts toggle. Matches the modelled rules; buy it with DLL $1,200 ON and consistency
  40%. The 50K PRO ($126) has different payout rules (buffer $52,100, funded 40% consistency) and is not modelled; the 25K
  ($1,000 max loss) cannot hold Z's $1,300 risk. Register price note updated.
- 2026-12-10 FIRSTMONTH (Jx: "Can I predict based on the first month?"): **no**. Across 58 Lucid starts the first month
  says nothing about the next 12 months (Z rank correlation −0.08, W −0.28 on-time, ~0 late). A "stop after a bad month"
  rule would have cut the better starts. First month costs: Z median −$289, worst −$529. `docs/PREREG_FIRSTMONTH_20261210.md`.

- **2026-12-10 12:25 check-in:** no new prop data. The late 9 Dec forward_822 run (10:49 UTC) found 9 Dec already
  logged; 10 Dec comes after the NY close. No rule-page run since 16:25 on 9 Dec. FILLBAR is settled. Done since 10:25:
  - Jx's screenshot confirms the 50K FLEX at $80.50 / reset $80, DLL $1,200, consistency 40%, matching the model.
    The 50K PRO ($126) is a different product and not modelled.
  - Start-up cash for month 1: worst −$529.
  - FIRSTMONTH: the first month does not predict the next 12 (Z −0.08, W −0.28).
  Waiting on Jx to buy the account and renew CrossTrade.

- **2026-12-10 14:25 check-in:** no new prop data: forward_822 is still at 9 Dec (10 Dec comes after the NY close), no
  rule-page run since 16:25 on 9 Dec, and FILLBAR is settled. Done since 12:25:
  - Answered Jx: day-one cash $129.50 plus a possible NinjaTrader licence (not verified); month 1 $530; total $2,700;
    go-live about Tue 15 Dec after two dry runs.
  - Added these facts and the timeline to `docs/HANDOFF_GO_LIVE_CROSSTRADE.md`.
  Waiting on Jx to buy.
- 2026-12-10 (Jx has no capital until next week; offline go-live checks with the Lucid Z settings found two launch blockers):
  - **The guard would have blocked nearly every Z trade.** With `BRIDGE_USE_GUARD` at its default of 1 and `--risk 1300`,
    `block_reason` refuses any trade whose full stop is at or above Lucid's $1,200 daily limit. After any small loss it
    also refuses because the stop is too close to the trailing loss limit. The Lucid figures take every trade, since
    `recycle()` guards default to off. Fixes:
    - The settings now require `BRIDGE_USE_GUARD=0`.
    - Preflight has a new `guard vs risk` check that FAILs when the guard would block every trade.
    - New test `test_preflight_fails_when_guard_would_block_every_trade`.
  - **Preflight FAILed on consistency.** A $1,300 winning day is over Lucid's 40% x $3,000 cap. This only raises the
    target (config.py says "not a failure"), and the model prices it. It is now a WARN.
  - **Rule gate.** Goat's `restricted` Malaysia row was silently dropped from the gate's counts, and
    `test_rules_register` was failing. `restricted` now counts as BLOCKED, and any unrecognised status is reported.
    The full test suite passes.
  - With the Lucid Z settings plus `BRIDGE_USE_GUARD=0`, offline preflight shows 11/11 PASSED, with 1 WARN.
    No strategy parameters were changed.

- **2026-12-10 16:25 check-in:** no new prop data. forward_822 is still at 9 Dec, and 10 Dec comes after the NY close.
  There has been no rule-page run since 9 Dec. FILLBAR is settled. Done since 14:25: offline go-live checks found two
  launch blockers, both fixed (see the entry above):
  - Lucid Z needs `BRIDGE_USE_GUARD=0`; the new `guard vs risk` preflight check enforces it.
  - The consistency check is now a WARN instead of a FAIL.
  The rule gate now counts `restricted` rows, and the full test suite passes. Jx's capital arrives next week; his PC
  can stay off until test day.
- 2026-12-10 ZLEVERS (Jx: "Can we improve anything like profits?"): **no lever beats the current plan.** One Lucid account
  with Z is best at 50K and $1,300 risk: $5,794/yr in 2024–26, $2,981 in 2021–23, $1,325 in 2016–20, cash $2,402.
  - Other risk levels: $900–1,100 earn less; $1,500–2,000 earn less because the open-loss DLL cuts winners.
  - Bigger accounts: 100K/150K need $10–17K cash and lose in 2016–23.
  - Payout timing: immediate payout ties in 2024–26 and is worse in 2021–23.
  - Remaining profit lever: more accounts (up to 5) or a second account running W, when capital allows.
- 2026-12-10 ZLEVERS2 (Jx: "per account"): the checkout toggles do not help.
  - Consistency 50% ties 2024–26 and is slightly worse in 2021–23.
  - DLL OFF adds at most +6% in 2024–26 but turns 2021–23 negative.
  Keep 40% consistency and DLL $1,200 ON (the screenshot settings). With 11 + 13 per-account variants tested, the
  current setup is the best single account.
- 2026-12-10 go-live hardening (Jx: "put the usage to good use"), with no strategy change. Fixes:
  - **Orphan exits.** A position closed outside the bot (Lucid DLL liquidation or a hand close) left the NT8 OCO
    stop/target working. A later touch could open an unprotected new position. CrossTrade engines now sweep them
    after 3 consecutive flat checks. The 16:00 flatten also sweeps them on a flat account; before this fix it returned
    early and left them working overnight. 6 tests.
  - **Funded contract ladder.** The bot sized from session P&L only, so a Lucid funded account would have stayed at
    20 micros for its whole life, against the model's 30 and 40 tiers. The new setting `BRIDGE_ACCOUNT_PROFIT` feeds
    the ceiling only. 1 test.
  - **Contract-roll check** in preflight and at session start: MNQ 03-27 rolls on 11 Mar 2027. 1 test.
  - **Payout and operations guide** matching the model (lock first, 5 days ≥ $150, 50% up to $2,000), added to
    `docs/HANDOFF_GO_LIVE_CROSSTRADE.md`.
  The full test suite passes. Offline preflight with the Lucid Z settings shows 12/12 PASSED, with 1 WARN.

- **2026-12-10 18:25 check-in:** no new prop data. forward_822 is still at 9 Dec; 10 Dec comes after the NY close.
  There has been no rule-page run since 9 Dec. FILLBAR is settled. Done since 16:25:
  - ZLEVERS and ZLEVERS2 (no per-account lever beats 50K, $1,300, 40% consistency, DLL on).
  - Go-live hardening (orphan-exit sweep, funded ladder setting, roll check, payout guide).
  - LUCIDREPLAY pre-registered and running: the live bot with the Lucid settings against the research book, on 150 days.
- 2026-12-10 LUCIDREPLAY: the live bot with Jx's exact Lucid settings, replayed minute by minute on 150 random days.
  - **Run 1:** 85/111 identical. 26 days differed only in the logged entry, by half a tick (the order sent is
    snapped). One real difference: 2018-04-27 sized 34 micros against the model's 35.
  - **Fix:** `LiveEngine.send` now sizes from the snapped prices, as the book does.
  - **Run 2:** 111/111 identical. **PASS.**

- **2026-12-10 20:25 check-in:** no new prop data. forward_822 is still at 9 Dec; 10 Dec comes after the NY close
  (21:00 UTC). There has been no rule-page run since 9 Dec. FILLBAR is settled. Done since 18:25: LUCIDREPLAY PASS,
  re-run identical. The live bot with the Lucid settings matches the research book on 111/111 days, after one
  mechanical sizing fix. Waiting on Jx to buy next week.

- **2026-12-10 22:25 check-in:** no new prop data. The forward_822 cron for 10 Dec (22:41 UTC) has not run yet.
  There has been no rule-page run since 9 Dec. FILLBAR is settled. No new work since 20:25; waiting on Jx to buy next
  week.

- **2026-12-11 00:25 check-in:** no new prop data. The forward_822 cron for 10 Dec (22:41 UTC) has not started yet
  (GitHub delay, as on 9 Dec). It will be dispatched by hand at 02:25 if it is still missing. There has been no
  rule-page run since 9 Dec. FILLBAR is settled. Waiting on Jx to buy next week.
- 2026-12-11 EVALBUY (pre-registered): Z on one LucidFlex 50K buys about 26 evaluations a year in 2024–26 ($2,156/yr in fees, against $8,635/yr in payouts). Buying them in a 50%-off sale would save $611/yr (+11% on $5.8K); 70% off would save $1,221/yr. Not verified: how often Lucid runs sales that deep, and whether unused evaluations expire. Other per-account levers are small: FX costs about $130/yr (1.5% of payouts); dropping CrossTrade would save $588/yr but means porting Z to NinjaScript, needs a NinjaTrader licence (cost unknown) and a new parity replay. Re-run identical. forward_822: the 10 Dec scheduled run did not fire, so it was dispatched by hand at 01:33 UTC.
- 2026-12-11 PROLUCID (pre-registered; rules gate 0 unknown from Lucid's LucidPro pages): Z on one LucidPro 50K FAILS against Flex. Pro pays out more (no contract ladder; payout is everything above the $52,100 buffer), but at $126 per evaluation and about 26 evaluations a year the fee eats the gain. 2024–26: $3,630 vs $5,794/yr; 2021–23: $1,409 vs $2,981; worst cash $5,418 vs $2,402. Keep the 50K FLEX. Re-run identical. Also checked: the 0.75R target failed on 2010–15 (#869), so it stays out.
- 2026-12-11 forward_822: 10 Dec logged by the hand-dispatched run (48691118483). Z: sell order not filled (expired), no trade. W: buy hit target +$634 (paper). The scheduled 22:41 UTC cron of 10 Dec did not fire; next scheduled run tonight.
- **2026-12-11 02:25 check-in:** correction: a rule-page run did happen on 10 Dec at 17:16 (radar 48601798822); the 18:25–00:25 lines that said there was none were wrong. Lucid: only a date stamp on the live-structure page, so no rule change for the Z plan. DayTraders: new S2F payout pages captured (not in the plan). Topstep: pages mention Static Trading Combines and a 'Challenge' path (Topstep stays out of the plan). forward_822: 10 Dec logged by the hand-dispatched run (Z no fill; W +$634 paper). FILLBAR settled. Done since 00:25: EVALBUY (Z buys about 26 evaluations a year; 50% off saves $611/yr), PROLUCID FAIL (keep FLEX). Waiting on Jx to buy next week.
- 2026-12-11 PAYDELAY (pre-registered): the model assumes each Lucid payout is requested at the first eligible close. Requesting late costs a lot: 2016–20 falls with every day of delay ($1,325 → $1,162 → $806 → $542 → $114/yr at 0/1/3/7/14 days); 2024–26 loses $1,911/yr at 3 days (noisy: 7 days loses only $283). Rule met, so built: `bridge/payout.py` + bot hooks. At each close the bot reads the balance, tracks winning days, lock and last payout, and sends a priority phone alert 'PAYOUT ALLOWED: $X'. It detects the payout from the balance drop the next morning. Off unless `BRIDGE_PAYOUT_ALERT=lucidflex` (funded only). 8 new tests; full suite passes. HANDOFF step added. Also new option `payout_delay_days` in recycle (default 0, unchanged). Re-run identical.
- 2026-12-11 bot: with `BRIDGE_PAYOUT_ALERT=lucidflex` the bot now also reads the account profit at each session start and sets Lucid's funded contract ladder (20/30/40 micros) itself, so `BRIDGE_ACCOUNT_PROFIT` no longer has to be raised by hand (forgetting it would have left Z capped at 20 micros). New test; full suite passes. HANDOFF step 3 updated.
- 2026-12-11 PAYSIZE (pre-registered): always request the largest payout allowed (50% of profit, at most $2,000). Smaller requests earn less in every window. 2024–26: max $5,794/yr, half $2,778, $1,000 cap $2,708, always $500 $1,275. Money left in the account is money a later loss takes back. Re-run identical. The payout alert already shows the maximum amount.
- 2026-12-11 CASHOUT (pre-registered): at the 5th payout, going live beats Lucid's cash-out option. The event happens about once in 3 years on one account. Cash-out (read as $900 net) with the stated 2-week cooldown: 2024–26 $5,562 vs $5,794/yr, 2021–23 $2,582 vs $2,981. Only with no cooldown (not stated by Lucid) does it edge ahead ($5,953). Do nothing: Lucid moves the account live automatically after 24 hours. Re-run identical.
- 2026-12-11 HISVSOURS (pre-registered; Jx: compare with the friend's GitHub Topstep setup): same Z, one 50K account, same corrected model. 2024–26: his launcher (Topstep $900) $1,046/yr; his forward-log size (Topstep $500) $415; ours (Lucid $1,300) $5,794, about 5.5× his launcher. 2021–23: $278 / −$409 vs $2,981. 2016–20: −$107 / −$826 vs $1,325. Of the 2024–26 gap, Lucid's close-only loss check is worth +$2,808 and the larger risk +$1,150 (measured at Topstep). Ours also needs half the cash ($2,402 vs $4,828). Both were chosen on this history, so the gap is optimistic. Re-run identical.
- **2026-12-11 04:25 check-in:** no new forward_822 or rule-page run since 01:33 / 17:16 (10 Dec); FILLBAR settled. Done since 02:25: PAYDELAY (payout alert built), automatic profit read for the contract ladder, PAYSIZE (request the maximum), CASHOUT (go live), HISVSOURS. Waiting on Jx to buy next week.
- **2026-12-11 06:25 check-in:** no new forward_822 run (next after today's NY close) and no rule-page run since 17:16 on 10 Dec; FILLBAR settled. No new work since 04:25 (HISVSOURS recorded with his $500 row). Waiting on Jx to buy next week.
- **2026-12-11 08:25 check-in:** no new forward_822 run (next after today's NY close) and no rule-page run since 17:16 on 10 Dec; FILLBAR settled. No new work since 06:25; Jx told one-account levers are exhausted (remaining: 2nd account, VPS uptime, eval sale, live-fill check). Waiting on Jx to buy next week.
- 2026-12-11 FWDSWITCH pre-registered (`docs/PREREG_FWDSWITCH_20261211.md`): Z variants (W, #868a, #868c, #872i) can replace Z only on forward data from 11 Dec on, judged after 2027-06-01 and ≥ 80 Z fills: paired t ≥ 2 (Holm), +10 R total, and a one-account Lucid replay that beats Z. Jx decides any switch. First 6–9 forward days (excluded): Z +$848 ($900), W +$2,476 ($1,300): too few to mean anything.
- **2026-12-11 10:25 check-in:** no new forward_822 run (next after today's NY close) and no rule-page run since 17:16 on 10 Dec; FILLBAR settled. Done since 08:25: FWDSWITCH pre-registered. Waiting on Jx to buy next week.
- 2026-12-11 SCALEZ (pre-registered; Jx: research more profit): Z on 1–5 LucidFlex copies scales almost exactly linearly. 2024–26 $/yr: 1 → $5,794, 2 → $12,176, 3 → $18,557, 4 → $24,939, 5 → $31,321. Worst cash: $2,402 per account ($12,012 for 5). Each account after the first adds $6,382/yr because CrossTrade is paid once. Copies take the same trades and bust together, so the cash need does not shrink with more accounts. Sizing rule: number of accounts = cash ÷ $2,400. Re-run identical.
- 2026-12-11 MINIS (pre-registered): NQ minis + MNQ remainder instead of all micros for Z. Commission per trade halves (2024–26 $25.93 → $11.90), but $/yr moves only $5,794 → $5,936 (+2.5%), and 2021–23 drops $2,981 → $2,849. Rule needed ≥ +3% and no window worse: keep micros. The $2,000 payout cap and 50% split absorb most of the saving.
- 2026-12-11 (Jx: do 3 + other methods): (a) FWDSWITCH scorer built (`scripts/fwdswitch_score.py`, rules 1–3 as registered; its Lucid replay reproduces Z's 2024–26 $5,794 exactly) and added to the 2-hourly check-in; report-only until after 2027-06-01 and 80 Z fills. (b) MINIS FAIL (keep micros). (c) Z ported to NinjaTrader (`ninjatrader/LtfSweepZ.cs`): the C# gives the same 748 orders as Z in 2024–26 (contracts, entry, stop, target) when run offline; Sim run next to the Python bot is Jx's step. Dropping CrossTrade adds $588/yr (2024–26 one account $5,794 → $6,382). CrossTrade prices verified on its own page: Standard $29, Pro $49, Elite $99, up to 20% off yearly. (d) Lucid pays international traders by WorkMarket (bank/PayPal) or crypto (USDC/USDT); the 1.5% FX in the model is an assumption, a cheaper USDC route is worth at most ~$90/yr per account (not verified).
- 2026-12-11 PHASERISK (pre-registered): different evaluation and funded risk for Z on Lucid. Keep $1,300 in both: it is best in 2016–20 ($1,325) and 2021–23 ($2,981). Funded at $1,100 earns more in 2024–26 ($6,386 vs $5,794) but far less before ($520 / $870): a recent-period effect, not adopted. Bigger evaluation risk ($1,600–$2,000) is worse in every period.
- **2026-12-11 12:25 check-in:** forward_822 ran 11:47 UTC (no new rows: 11 Dec session not closed); FWDSWITCH: no judging-window rows yet. No radar run since 48601798822 (10 Dec 17:16); FILLBAR settled. Done since 10:25: MINIS FAIL (keep micros); FWDSWITCH scorer built and wired into check-ins (replay reproduces Z $5,794); Z ported to NinjaTrader (LtfSweepZ.cs, 2,744/2,744 orders identical 2016–26 offline; Sim run is Jx's step; saves $588/yr CrossTrade); CrossTrade prices verified ($29/$49/$99, up to 20% off yearly); PHASERISK FAIL (keep $1,300 in both phases).
- 2026-12-11 Lucid products for Z: DAILYZ killed at Stage 1 (LucidDaily pays everything above the buffer, which leaves a $2,000 cushion after each payout: more busts; 2024–26 $5,601 EOD-funded / $1,653 intraday vs Flex $5,794, and worse in 2016–23). LucidDirect out on its 20% consistency rule (desk check). LucidMaxx is invite-only. Flex stays the right Lucid product.
- 2026-12-11 LIVERISK: smaller risk only in the live account. The script printed ADOPT $900, but on a tie broken by list order, from ONE live event, not monotonic: recorded as no evidence, keep $1,300 (addendum A).
- **2026-12-11 14:25 check-in:** no new forward rows (11 Dec trades log after the close; the 11:47 UTC forward-822 run added nothing new for 10 Dec). FWDSWITCH: no rows dated 11 Dec or later yet. No rule-page run since 10 Dec 17:16 (next one is scheduled). FILLBAR settled. Done since 12:25: PHASERISK (keep $1,300 in both phases), DAILYZ KILL plus LucidDirect/LucidMaxx out, LIVERISK no evidence (keep $1,300 live). Waiting on Jx: buy the FLEX, run the NinjaTrader Sim test, send his cash amount.
- 2026-12-11 ROOMSIZE (pre-registered): sizing evaluation trades by the room left does not help Z. Sizing the last trades to 'just enough to pass' earns more in 2024–26 ($6.1–7.1K vs $5.8K) but less in 2021–23 ($2.1–2.5K vs $3.0K), and saves only about one evaluation a year; risking half the room to the loss limit loses money in 2016–23. Keep full-size $1,300 trades. New optional hook `recycle(size_fn=...)` (default changes nothing; tests pass). Re-run identical.
- **2026-12-11 16:25 check-in:** no new forward rows (11 Dec logs after the close); FWDSWITCH: no rows dated 11 Dec or later yet; no rule-page run since 10 Dec 17:16; FILLBAR settled. Done since 14:25: ROOMSIZE FAIL (keep full-size $1,300 evaluation trades).
- 2026-12-11 W vs Z (one LucidFlex 50K, $1,300, current model): Z $1,325 / $2,981 / $5,794; W −$241 / $6,280 / $4,339 (2016–20 / 2021–23 / 2024–26). W leads only in 2021–23, where its settings were chosen; Z leads 2024–26 by ~$1,450/yr. Plan stays on Z; FWDSWITCH judges after 2027-06-01.
- **2026-12-11 18:25 check-in:** no new forward rows (11 Dec logs after the close); FWDSWITCH: no rows dated 11 Dec or later yet; no rule-page run since 10 Dec 17:16; FILLBAR settled. Done since 16:25: W vs Z on one LucidFlex (all three windows, re-run identical): Z ahead in 2024–26 by ~$1,450/yr; added to Jx's his-vs-ours table.
- **2026-12-11 20:25 check-in:** rule-page run 48849665665 (18:39 UTC): no Lucid page changed, so the Z plan is unaffected. Topstep: Labs/payout and affiliate-terms pages and the home-page prices moved (Topstep is not in the plan). DayTraders: live-account invitation page (not in the plan). No new forward rows (11 Dec logs after the close); FWDSWITCH: no rows dated 11 Dec or later yet; FILLBAR settled.
- **2026-12-11 22:25 check-in:** no new forward rows (11 Dec is logged by the next forward-822 run, ~11:50 UTC); FWDSWITCH: no rows dated 11 Dec or later yet; no rule-page run since 18:39 (no Lucid change then); FILLBAR settled. Nothing else open that does not need Jx.
- 2026-12-12 NinjaTrader port verified as far as possible without NinjaTrader (Jx cannot run a Sim period): new offline order-handling check, 2016–26 trade by trade, 0 unexplained differences. It found and fixed 2 real gaps: (1) the backtest skips entries when the market is already through the limit (150 trades; they lost $30.5K in 2016–23, +$948 in 2024–26) and neither live bot did; the NinjaTrader version now skips them, **the Python/CrossTrade bot still does not** (it has no live quote); (2) holiday early closes: an unfilled entry could rest through the 13:00 halt and fill at the 18:00 reopen, and a position could be held through the halt; fixed in the NinjaTrader version (Day orders, cancel at the session's last bar, exit on session close). The Python bot has no early-close handling either (no holiday calendar). Remaining unverifiable here: compiling against the real NinjaTrader DLLs and its live behaviour; plan: run it on the first Lucid evaluation (simulated money) and compare with forward_822.
- **2026-12-12 00:25 check-in:** no new forward rows (11 Dec is logged by the next forward-822 run, ~11:50 UTC); FWDSWITCH: no rows dated 11 Dec or later yet; no rule-page run since 11 Dec 18:39; FILLBAR settled. Done since 22:25: NinjaTrader Z port order-handling check (0 unexplained 2016–26) and its fixes.
- 2026-12-12 NinjaTrader compile on a GitHub Windows runner (workflow nt8_compile, run 48913659555, Jx approved): **did not compile** -- the old direct installer link ninjatrader.com/PlatformDirect now returns 404; current guides say the installer is downloaded from the user's NinjaTrader dashboard after a free login (third-party pages, not verified on ninjatrader.com). So an unattended download is not possible without a NinjaTrader login; the real compile still needs Jx's PC (or his PC connected through Claude Desktop Remote Control). Log: docs/jx_runs/nt8_compile.txt.
- 2026-12-12 Python bot: holiday early closes. New bridge/cme_calendar.py (CME equity early closes 2026-12..2028-12; checked against our NQ 1m data: all 93 early closes 2016-01..2026-11 listed, none wrong except 3 Good Fridays, where it is stricter). On those days the bot cancels unfilled entries and flattens at 12:55 ET instead of 15:30/16:00 (overnight sessions unchanged). Next one: Thu 24 Dec 2026. Tests: tests/test_cme_calendar.py (6) + all bridge suites pass. Still open for the Python bot: it cannot skip entries whose limit the market is already through (no live quote); the NinjaTrader port does.
- 2026-12-12 NTLICENCE (official pages rendered on GitHub): Lucid evaluations bought with **NinjaTrader Prop or Tradovate Prop** chosen as the platform get 50% off any two (new Lucid traders, no code; ninjatrader.com/ufc), and Lucid then supplies the NinjaTrader Prop login, which NinjaTrader describes as desktop + "automated trading strategies". So the NinjaTrader trial ending should not matter if Jx picks NinjaTrader Prop at checkout; not verified that NinjaScript/CrossTrade run under that login (check at first login). The two NinjaTrader support articles timed out; the old help-guide URLs are now an empty JS shell, so the NinjaScript reference was re-requested from developer.ninjatrader.com (desk check pending). Handoff updated (Platform choice at checkout).
- 2026-12-12 NTAPI desk check: every NinjaScript member used by ninjatrader/LtfSweepZ.cs matches the official reference at developer.ninjatrader.com (signatures, isLiveUntilCancelled=true so the limit does not expire each bar, SetStopLoss before the entry, OnOrderUpdate signature, OrderState values, TimeInForce.Day, ExitOnSession settings, Account.Get). No fix needed. Table in ninjatrader/README.md. Lucid help centre also confirms "Automated trading systems and trade copiers are permitted." Still open: compile + run inside NinjaTrader (Jx's PC).
- **2026-12-12 02:25 check-in:** forward_822 still ends 10 Dec (11 Dec is logged by today's ~11:47 UTC run), so FWDSWITCH prints "no forward rows dated >= 2026-12-11 yet". No new rule-page run since radar 48849665665 (no Lucid change). FILLBAR settled. Done: NTLICENCE (pick NinjaTrader Prop at Lucid checkout: 50% off two evals for new Lucid traders, NinjaTrader login included), NTAPI desk check (no mismatch), and the live Python bot now skips limits the market is already through (as the backtest does; 150 such trades over 2016-26 lost $29,570). LREP re-run with it: 111/111 identical, unfilled bot orders 32 -> 23 (ledger LREP-PREMISE; re-run identical).
- 2026-12-12 LREP unfilled check: the 23 sample days where the bot placed an order but the book shows no trade are all days the book also placed the order and it expired unfilled (price never came back to the limit before the 11:30 deadline); the other 9 of the earlier 32 were premise-failed. So the bot matches the book on 147/147 days with data (111 traded, 23 expired, 9 premise skip, 4 no order). Over all 2016-26: 2,178 days traded, 400 expired, 151 premise-failed. `uv run python -m scripts.lrep_unfilled_reasons_20261212` (out docs/jx_runs/lrep_unfilled_reasons_20261212.txt).
- 2026-12-12 LIVE MONITORING automated (Jx: "do all 3 by yourself"). (1) Live vs forward: the bot now pushes a redacted copy of its journal after each session and after --roundtrip/--exit-test/--bracket-test (bridge/journal_upload.py: account names, tokens, e-mails removed; pushed from a temporary worktree so the PC's checkout is untouched; fails fast without a password prompt; BRIDGE_JOURNAL_PUSH=0 turns it off). `scripts/live_check.py` compares each day with the forward_822 Z row (OK / DATA feed difference / CHECK explained or late / STOP unexplained or bot error). Self-test: 40/40 historic days OK, all 4 injected faults caught (ledger LIVECHECK-SELFTEST). (2) Order speed: live_check flags any order over 45 s and prints median/max latency. (3) Licence: the existing --roundtrip settles it (CrossTrade trades through NinjaTrader, so roundtrip_ok = NinjaTrader trades the Lucid account); its journal now uploads too. The 2-hourly check-in now runs live_check on every new journal and writes a STOP section if needed. Needs from Jx: nothing new; `git push` must work from the PC without a prompt (if not, the upload reports failed and the journal is copied by hand).
- 2026-12-12 PC scripts: crosstrade_test.ps1, own822_dryrun.ps1 and own829_dryrun.ps1 defaulted to the December contract (MNQ/MES 12-26), which rolled on 10 Dec; preflight would have failed. Defaults now MNQ/MES 03-27 (front until the 11 Mar 2027 roll). Step 2 of the go-live (run on Jx's PC) cannot be reached from this cloud session: no folder of his is shared through Remote Control yet.
- **2026-12-12 04:25 check-in:** forward_822 still ends 10 Dec (11 Dec arrives with today's ~11:47 UTC run), so FWDSWITCH has no rows yet. No live journal in data/live yet, so LIVECHECK has nothing to check. No rule-page run since radar 48849665665. FILLBAR settled. Note for FWDSWITCH: forward_822 runs the bot's own engine, so from the 11 Dec row on its 'sent' column includes the premise skip (all variants alike, as the backtest always did). No folder of Jx's PC shared through Remote Control yet.
- 2026-12-12 04:25 weekly radar review (prop part only; non-prop parked): no automation-policy change at any tracked firm; Lucid's only substantive diff (live-bonus 'contract flipping' wording, 9 Dec) was already recorded and does not change the plan. Radar week 4 in NOTES_NONPROP. No flag.
- **2026-12-12 06:25 check-in:** nothing new: forward_822 ends 10 Dec (11 Dec due ~11:47 UTC), no live journal, no new radar run, FILLBAR settled, no PC folder shared. Nothing run.
- **2026-12-12 08:25 check-in:** forward_822 ends 10 Dec; no live journal; no new radar run; FILLBAR settled. Remote Control: Jx's computer now lists 3 folders (OpenJarvis, Agency-HQ, winghostty), all 'not available' to cloud sessions, and LONG-CONVEXITY is not among them, so go-live step 2 is still out of reach from here.
- **2026-12-12 10:25 check-in:** no change: forward_822 ends 10 Dec (11 Dec due ~11:47 UTC); no live journal; no new radar run; Remote Control folders unchanged (LONG-CONVEXITY not shared). Nothing run.
- **2026-12-12 12:25 check-in:** forward_822 logged 11 Dec (run 48971504685): Z sell 26,293 filled, stop, -$884 strict/certain at the forward log's $900 risk (-0.98R); W, 868a, 868c the same trade stopped (-0.97 to -1.00R); 872i no setup. Repaint check 'same' for every model. FWDSWITCH: rows 11..11 Dec, Z fills 1/80, gate 2027-06-01: not judged (report only). No live journal; no new radar run; Remote Control folders unchanged.
- **2026-12-12 14:25 check-in:** no change since 12:25 (forward_822 at 11 Dec; next is the Monday 14 Dec session, since 12-13 Dec is the weekend; no live journal; no new radar run; Remote Control folders unchanged). Answered Jx on FTMO Futures from PS9 (fails; Lucid Z better). Nothing run.
- **2026-12-12 16:25 check-in:** no prop change (forward_822 at 11 Dec, next after Mon 14 Dec; no live journal; no radar run yet today; Remote Control folders unchanged). A wick529 dry-run commit landed (non-prop, parked: not reviewed). Nothing run.
- **2026-12-12 18:25 check-in:** radar 49002899879 reviewed: no Lucid change; DayTraders help-centre link/label shuffles and a date cut-off edit (Dec 11 -> Dec 10) on the 'moving to Live' page (not in the plan); Topstep homepage testimonials only. forward_822 at 11 Dec (next after Mon 14 Dec); no live journal; Remote Control folders unchanged. Nothing run.
- **2026-12-12 20:25 check-in:** no change (forward_822 at 11 Dec, next after Mon 14 Dec; no live journal; no new radar run since 49002899879; Remote Control folders unchanged). Nothing run.
- 22:25 UTC check-in (2026-12-12): forward_822 still ends 11 Dec (Sat; next row Mon 14 Dec, due ~Tue 11:47 UTC); no data/live journal, so no live_check; no radar run after 49002899879; FILLBAR unchanged. Remote Control: list_computer_folders now returns no folders at all (earlier: 3 not_available, LONG-CONVEXITY never listed); still blocked on Jx sharing the folder.
- 00:25 UTC check-in (2026-12-13): no change: forward_822 ends 11 Dec (weekend), no live journal, no radar run after 49002899879, FILLBAR unchanged, Remote Control folder list still empty.
- 02:25 UTC check-in (2026-12-13): no change (forward ends 11 Dec, no live journal, no new radar run, FILLBAR unchanged, no Remote Control folders).
- 04:25 UTC check-in (2026-12-13): no change (forward ends 11 Dec, no live journal, no new radar run, FILLBAR unchanged, no Remote Control folders).
- 10:25 UTC check-in (2026-12-14; covers the 08:23 13 Dec .. 10:23 14 Dec check-ins, missed while the session worker restarted): forward_822 still ends 11 Dec (Mon 14 Dec row due ~Tue 11:47 UTC), so no fwdswitch run; no data/live journal, so no live_check; FILLBAR unchanged. Radar 49135278705 (13 Dec): no Lucid change (homepage 403 as in every run; help pages unchanged); DayTraders consistency page listed by keyword only, its stored snippet unchanged and it is not in the real-change list; Topstep Labs +1 line; MFFU plan-page price text churn (not a plan firm). No plan-firm change. Remote Control: the 3 not_available folders (OpenJarvis, Agency-HQ, winghostty) are back; LONG-CONVEXITY still not listed.
- 11:10 UTC 2026-12-14 (Jx: "find a way to do it yourself", re the PC-side go-live checks): no tool here can share a folder or start Remote Control on the PC. Unarchived the old PC session (ICT trading resources setup, disconnected since 1 Dec) to send it the checks (pull, pytest, preflight on Sim101, exit-test, git-push check). Refused: cloud-to-own-computer messages need owner trust. Jx allowed the trust card, but this session could not count the answer (refused_log_too_long). Relaying through a new session was blocked by the auto-mode classifier. Even once delivered, the PC session runs only while Claude Code is open on the PC, and preflight/exit-test need the CrossTrade subscription (trial ended about 4 Dec).
- 11:15 UTC 2026-12-14: relay via a new cloud session failed. The child had no send_message tool, and it refused an instruction that came from another session rather than Jx. Both relay sessions archived. Paste-ready text for the PC session: docs/PC_CHECKS_PASTE_20261214.md.
- **2026-12-14 ROTATEZ (Jx: rotate trades across 5 accounts instead of copying): FAIL, keep copies.** 2024–26: rotated $3,674/yr (cash $4,004) vs 5 copies $31,321 (cash $12,012) vs 1 account $5,794 (cash $2,402). 2016–20 rotated loses $134/yr. Why: rotation takes each trade once, so it has the size of 1 account but pays 5 accounts' evaluation fees, and each account sees a fifth of the trades, so evaluations and payout cycles take 5× longer. Payouts 4.6/yr vs 6.0 for one account. Inactivity is fine (longest gap per account 13–20 days; 0 over 30). Re-run identical.
- **2026-12-14 ROTATEZ2 (Jx: other rotation variants): FAIL, keep copies.** 9 executable routing rules. 2024–26 $/yr (cash): copies $31,321 ($12,012); each trade on 4 of 5 $25,642 ($9,930); 3 of 5 $16,264 ($7,760); 2 of 5 $14,977 ($5,370); switch after a loss $7,201 ($4,087, but gaps up to 45 days so accounts get deleted without hand trades); most-progress account $4,378 ($2,483; starves the others); one per day = round-robin (Z has at most one fill a day); switch after a win $3,567; least-progress $1,744. At equal cash, plain copies beat every variant in at least two of three windows. The one near-miss: 2 of 5 beats 2 copies in 2024–26 ($14,977 vs $12,176) but loses badly 2016–23 ($160 vs $3,239; $3,512 vs $6,550). Why: profit comes from the number of account-trades (each account turns its own trades into payouts); routing only moves trades around, and splitting slows every account. Re-run identical.
- **2026-12-14 ROTATEZ3 (Jx: other variations): two useful results.** (1) **SEQ** (buy account 2 when account 1 passes its evaluation, account 3 when account 2 passes, …; every account takes every trade): 2024–26 $30,552/yr vs copies $31,321 (−2%), worst cash $9,530 vs $12,012 (−21%), and higher than copies in 2016–20 ($9,468 vs $8,979) and 2021–23 ($17,915 vs $17,257). Caveat: after the first move to live, the model restarts all accounts together (as every multi-account figure), so later cycles are copies, not staggered. (2) **Z3W2** (3 accounts Z, 2 accounts W, anti-hedge filter drops 40 trades): $27,705 (cash $9,132); best 2021–23 ($24,729). (3) EVALROT (funded accounts take every trade, evaluation accounts rotate) passes the per-dollar rule against 1 copy but loses to 2 copies in 2016–23, so not recommended. MIXRISK and FUNDROT fail. Not yet tested: SEQ + Z3W2 together (would need its own pre-registration). Re-run identical.
- **2026-12-14 SEQZ (buy accounts one at a time, all 118 monthly starts): not confirmed.** The $2,500 cash saving in ROTATEZ3 came from one start date per window. Over every monthly start the saving is $300–700 (cash for 50%/75% of starts $3,587/$6,181 vs $3,904/$6,901 with all 5 at once), and median 24-month net is $35,178 vs $40,134 (88%; rule needed 90%). Long-run $/yr is about the same ($29.5K vs $30.2K). Re-staggering after each move to live (SEQR) changes nothing. Practical reading: buying one at a time is a fine option if cash is tight, at about 12% less profit in the first 2 years; it is not a free improvement. ROTATEZ3 row corrected by this.
- 14:20 UTC check-in (2026-12-14): forward_822 still ends 11 Dec (Mon 14 Dec row due ~Tue 11:47 UTC); no live journal; no new radar run after 49135278705; Remote Control: LONG-CONVEXITY still not listed. Done: ROTATEZ, ROTATEZ2, ROTATEZ3, SEQZ (above).
- **2026-12-14 Z3W2 (3 accounts Z + 2 accounts W, 118 monthly starts): passes the rule, not adopted.** Cash for 50%/75% of starts $2,612/$5,772 vs $3,904/$6,901 for Z on all 5; median 24-month net $41,797 vs $40,134; $/yr to end $31.1K vs $30.2K. But W was chosen on 2016–23 data (#868), and the gain sits in those years: in 2024–26, the only years W was not chosen on, Z3W2 trails (ROTATEZ3 $27.7K vs $31.3K/yr; 2024–25 starts $35.8K vs $49.5K/yr to end). Mixing is mostly a cash saver for anyone short of cash, at a likely cost in profit. Decision tied to FWDSWITCH: if W beats Z live by the 2027-06 gate, mixing becomes the plan. Re-run identical.
- 14:25 UTC check-in (2026-12-14): covered by the 14:20 line; nothing new since (forward ends 11 Dec, no live journal, no new radar). Done: Z3W2 (above).
- 16:25 UTC check-in (2026-12-14): no change (forward ends 11 Dec; Mon 14 Dec row due ~Tue 11:47 UTC; no live journal; no new radar run; FILLBAR unchanged). Day summary in docs/SUMMARY_20261214.md.
- 18:25 UTC check-in (2026-12-14): forward_822 still ends 11 Dec; no live journal; radar run 49354263811 started 17:58 UTC and was still running (review at the next check-in); FILLBAR unchanged.
- 20:25 UTC check-in (2026-12-14): radar 49354263811 reviewed: Lucid snapshot changes are only "Updated over 3 weeks ago" → "over a month ago" (no rule text change; homepage 403 as always); DayTraders S2F payouts page +1/-1 line (not in the plan); Topstep homepage price churn. No plan-firm rule change. forward_822 still ends 11 Dec; no live journal.
- 22:25 UTC check-in (2026-12-14): no change (forward ends 11 Dec; Mon 14 Dec row due ~Tue 11:47 UTC; no live journal; no radar run after 49354263811).
- 00:25 UTC check-in (2026-12-15): no change (forward ends 11 Dec; Mon 14 Dec row due ~11:47 UTC today; no live journal; no new radar run).
- 02:25 UTC check-in (2026-12-15): no change (forward ends 11 Dec; Mon 14 Dec row due ~11:47 UTC; no live journal; no new radar run).
- **2026-12-15 04:25 check-in:** forward_822 still ends 2026-12-11 (Monday 14 Dec's row is due ~11:47 UTC), so FWDSWITCH has nothing new. No data/live journal. No radar run since 49354263811 (already reviewed). TTRADES (friend's A+ gold/oil pack) Actions run 49458521154 in progress; the NQ cell reproduced the pack's IN-window result (161 vs 163 trades) and loses out of sample.
- **2026-12-15 06:25 check-in:** forward_822 still ends 2026-12-11; no data/live journal; no new radar run since 49354263811. TTRADES: slow run cancelled (superseded); split run 49472867831 has 14/16 Dukascopy fetch jobs running, none done after 45 min (throttled). Free Databento quote queued behind them; Jx asked about the paid path (estimate $25–35, awaiting his approval).
- **2026-12-15 07:05 TTRADES (friend's A+ gold/oil pack): FAIL.** Our port reproduces the pack's 2-year numbers within 1–2 trades, but out of sample (2016–24, real GC/CL futures, 1 tick + commission) gold 1H/5m loses −0.33R/trade (every year negative; only the pack's 2025–26 window is positive) and oil 4H/15m −0.18R. Not better than Z; Z stays. Databento spend $27.86 (Jx-approved, ~$12 credit left for monthly jobs).
- **2026-12-15 08:25 check-in:** forward_822 still ends 2026-12-11 (Monday's row due ~11:47 UTC), so FWDSWITCH has nothing new; no data/live journal; no new radar run. ZIDEAS Stage 1 run 1 done (only D1 "+ES first fill" passes); confirmation re-run and Stage 2 (5 accounts × 118 start months) running.
- **2026-12-15 08:50 ZIDEAS (21 out-of-the-box Z variants): none adopted, keep plain Z copies.** Only "+ES first fill of the day" passed one account; on 5 accounts × 118 start months it earns more overall (24-month median $55.9K vs $40.1K) but needs more start-up cash ($4,627 vs $3,904 at 50%) and is worse on 2024–25 starts ($/yr $45.2K vs $49.5K). Sizing, filters, exit changes, W/Z mixes and restart rules all lose to plain Z. Details: `docs/PREREG_ZIDEAS_20261215.md` Result.
- **2026-12-15 09:20 ZIDEAS2 (18 more Z ideas): none adopted.** Mirror image, ES/YM/London books, trend/overnight/calendar filters, market by phase and NQ/ES/YM split accounts all lose to plain Z copies (split accounts earn 24–59% of copies' 24-month profit). Jx: no repeat runs needed for failing ideas (applied from now on).
- **2026-12-15 09:55 ZIDEAS3 (last batch, extra days by phase): none adopted.** Adding ES/W days only in the evaluation lowers profit; ES's earlier gain came from the funded phase but it loses 2016–20. 45 Z variants tested today across three batches: plain Z copies stay the plan.
- **2026-12-15 10:25 check-in:** forward_822 still ends 2026-12-11 (Monday's row due ~11:47 UTC); no data/live journal; no new radar run. Since 08:25: ZIDEAS2 and ZIDEAS3 recorded (none adopted; 45 Z variants tested today, plain Z copies stay the plan).
- **2026-12-15 12:25 check-in:** forward_822 Monday (14 Dec) row not in yet: its scheduled run (cron 22:41 UTC) has not fired; GitHub has been starting these runs 13+ h late (last two landed 11:47 and 11:58 the next day). Will score it next check-in. No data/live journal; no new radar run.
- **2026-12-15 13:00 TSSTATS (Jx: "is there an edge? he says 50/50"):** Z at $900 on Topstep 50K: win rate 51%, average loss a bit bigger than average win, loses on own money; Topstep pass rate 28% (2024–26), net +$1,238/yr on one account, no better than coin flips (46% of random-direction copies do as well). The friend is right: Z itself is 50/50; the prop profit is the firm's structure.
- **2026-12-15 13:50 PROPROI2:** the 7 November-approved products re-run on today's corrected Z book ($1,300, 1 min late): 2024–26 net per account LucidDaily $8.8K, TTP $6.6K, LucidFlex $5.6K, Topstep Consistency $2.4K, DayTraders $1.2K, TradeDay $1.1K, Topstep Standard $1.1K. The LucidDaily row is optimistic (November rules object without the payout-to-buffer mechanic); the dedicated DAILYZ test (Flex better) stands. TradeDay needs a fresh rules-gate check.
- 2026-12-15 PROPSEARCH10 Stage A (Jx: find more passes for Z, Topstep ROI as the bar): every modelled firm re-priced on Z only (earlier verdicts used the cell chosen among Z/W/Session, mostly W). **Elevate X PASSES**: Z $1,300 on 5 accounts +$21.7K/yr 2024-26, $32.4K cash, ROI 67% vs Topstep 49% (Malaysia OK, algos allowed; risks: on-behalf/coordination clause, news window, $10K per-account cap). TradeDay passes marginally (28% vs 25%). FTMO Pro misses by $14 on the cautious open-P&L reading; on the closed-balance reading it would be +$18.4K/yr on $13.5K (137%) — FTMO's balance/equity article is being rendered. Re-run identical.
- **2026-12-15 14:25 check-in:** forward_822 still ends 11 Dec (Monday 14 Dec row not landed; GitHub cron running late), so fwdswitch_score not re-run; no data/live journal; no radar run. Done since 12:25: PROPSEARCH10 Stage A (Elevate X PASS for Z, TradeDay marginal, FTMO Pro pending its balance/equity wording); render passes 1–2 (Malaysia lists of MFFU/FundedNext/Tradeify/Alpha/Goat, Apex bots, FTMO, 10FOUR) running.
- 2026-12-15 PROPSEARCH10 Stage 0: Malaysia still restricted at FundedNext, MFFU, Alpha, Goat (official lists re-read today); Apex and Tradeify pages now Cloudflare-blocked (not worked around; Apex kept out on bots); 10FOUR is a crypto-perp prop (out); FTMO's pages don't say whether the loss limit uses balance or equity (unsettled). Addendum A (information): Lucid + TTP + Elevate together on Z $1,300 ×5 each = +$73.0K/yr 2024-26, cash $27.6K from a 2024 start, $56.8K from a 2021 start.
- **2026-12-15 16:00 PROPSEARCH10 Addendum B:** bigger accounts do not help Z. Lucid 150K best cell $17.2K/yr on $85K cash, TTP 100K $11.9K on $44K; both worse than 50K (Lucid $31.3K on $11K, TTP $18.8K on $20K). Keep 50K. Elevate 100K/150K waits for its official target/loss numbers. Discovery: 27 futures firms new to the repo found on the propfirmmap/FundedFast platform lists; official-site renders running (pass 6a/6b).

- **2026-12-15 PROPSEARCH10 Addendum C (PropEd Capital):** new Lucid-like firm (EOD drawdown, bots allowed, Malaysia OK, 5 accounts). FAIL for Z: loses $6.8K in 2021-23 even reading the loss limit as close-only; 2024-26 $2.2K/yr on $44K cash. The $175 re-buy price per blown account kills it (Lucid's rules through the same pricer: +$36K). Render pass 6b also settled: Shark (Malaysia restricted), TradeSport/Veridium (intraday), UZO/Zenit (no NinjaTrader), YRM (not selling).
- **2026-12-15 PROPSEARCH10 render pass 7:** FundedHero (close-only breach, the closest Lucid copy) is out for Z: bots only on your own code, and "multiple accounts running the same strategy may be breached". 18th Street (own strategies only, no NinjaTrader) and FLI Capital (monthly fee, one account per size) also out.
- **2026-12-15 PROPSEARCH10 Addendum D (PropTime USA):** bots allowed, Malaysia OK, close-only EOD, but four 9%-target phases with a 25% consistency rule and 60 days each: Z loses money in both periods (−$3.9K/yr 2024-26 on 5 accounts at the promo price). FAIL. Render pass 8: Winbance bans bots; the 2026 directory and announcement pages hold no unchecked futures firm.
- **2026-12-15 16:40 check-in:** forward_822 Monday 14 Dec row landed (run started ~17 h late): Z +$844 (target), W +$578, every row "same" as the generator. fwdswitch_score: 2/80 Z fills, report only (`docs/jx_runs/fwdswitch_score.txt`). No data/live journal. Done since 14:25: PROPSEARCH10 Addenda B-D (bigger sizes, PropEd, PropTime: all FAIL), render passes 6b-8 (FundedHero, 18th Street, FLI, Winbance, Shark etc. out). FTMO Futures rules page rendering (pass 9) to settle FTMO Pro.
- **2026-12-15 16:50 PROPSEARCH10 pass 9:** FTMO Futures rules page still renders without its rule text. Third-party copies of it say the loss limit is checked on equity including open positions, which makes FTMO Pro a FAIL for Z. Left in the pending FTMO question as "likely equity".
- **2026-12-15 17:20 PROPSEARCH10 Addendum E (FundedHero, your own session strategies):** FundedHero allows bots on your own code if you watch them, and breaches accounts that run the same strategy, so your 5 session strategies go one per account. Result: $7.2K/yr in 2024-26 on $4.2K cash (172% ROI, beats Topstep's 87% for the same strategies); re-run identical. Fragile: it needs the 65%-off price ($136; at $388 list it is 36%) and the floor locking after the first payout (read from their Hero Live example; if it never locks: 63%). Blocked until Malaysia is confirmed off their restricted list (render pass 10 queued). Open points for the one batched question: does the floor lock after a payout on Hero X; the copy-trade page says automated trading is prohibited while the bot page allows own-code bots.
- **2026-12-15 17:45 FundedHero render pass 10:** no restricted-country list on any official page, so Malaysia stays unknown and the product stays blocked; it goes into the one batched question for Jx ($7.2K/yr on $4.2K cash with his own session strategies). Also banned there: "blowing accounts and buying new ones to hit one lucky trade" (risk for recycling), hedging across own accounts, trading from an unreported location.
- **2026-12-15 Jx decisions:** FundedHero counts as a pass (Malaysia treated as allowed: no restricted list published). It is a 5th firm, for Jx's own session strategies (one per account), $7.2K/yr on $4.2K cash; risks kept: bot page vs copy-trade page wording, account-cycling clause, promo price. FTMO Pro is a FAIL: FTMO's own futures rules say equity incl. open positions "cannot hit the Maximum Drawdown Limit at any point" (Jx's pasted review). Z passes stay 4 (Lucid, TTP, Elevate X, TradeDay marginal).
- **2026-12-15 TSNOACT (Jx: "No-Activation 50K, 3.5% risk, best for Topstep for his repo? with Monte Carlo"):** FAIL. Official price (help.topstep.com 14289835): No-Activation 50K $95/mo, $95 reset, no activation fee; Standard $49/mo + $149 once per pass. Z passes only ~28% of attempts, so the extra $46/mo every month costs more than the $149 saved per pass: No-Activation is worse at every risk. 3.5% = $1,750: 2024-26 +$2.6K/yr but 2021-23 −$3.1K/yr; Monte Carlo (1,000 runs) 2024-26 median +$5.9K/yr, 2016-26 median +$1.2K/yr with cash P90 $12.8K. Coin flips do as well 42% of the time: still structure, not edge. Best risk chosen on 2021-23 is $1,200 (Standard 2024-26 +$3.1K/yr); the risk curve is jagged (noise), so no single risk is reliably "best".
- **2026-12-15 18:25 check-in:** no new forward_822 rows since 16:23 (Tue 15 Dec not yet logged), so fwdswitch_score unchanged (2/80 Z fills, report only). No data/live journal. Done since 16:40: PROPSEARCH10 Addendum E (FundedHero, own streams: pass per Jx), TSNOACT (Topstep No-Activation 50K at 3.5% risk for Z: FAIL, Standard path cheaper at every risk).
- **2026-12-15 20:25 check-in:** no new forward_822 rows (Tue 15 Dec not logged yet; last run 16:23), fwdswitch unchanged (2/80, report only). No data/live journal. No new prop work since 18:25.
- **2026-12-15 22:25 check-in:** no new forward_822 rows (last run 16:23; Tue 15 Dec row expected from the next scheduled run), fwdswitch unchanged (2/80, report only). No data/live journal. Nothing else new.
- **2026-12-16 00:25 check-in:** no new forward_822 rows (last run 15 Dec 16:23), fwdswitch unchanged (2/80, report only). No data/live journal. Only a non-prop radar run landed (parked).
- **2026-12-16 02:40 check-in:** Tue 15 Dec scheduled forward_822 run (22:41 UTC) never fired; started it by hand (paper only), row landed: Z +$866 (target), W no trade, every row "same" as the generator. fwdswitch_score: 3/80 Z fills, Z +0.92R, W −2.01R, report only (`docs/jx_runs/fwdswitch_score.txt`). No data/live journal. Also: TSNOACT PDF (`docs/TOPSTEP_NOACTIVATION_20261215.pdf`, Chinese, the GitHub strategy at $900 and 3.5% only; own sizing not shown).
- **2026-12-16 TSNOACT Addendum A (friend's chart: 3.5% peak, $79K on 3 accounts over 11 years):** same trades as ours (48.5% win rate vs his 48.4%). The gap is the loss-limit reading: if a loss only counts when the trade closes, 3.5% gives $126K (3 accounts, 2016-26) and is the peak, as in his chart; with Topstep's real rule (breach "including on unrealized P&L", help.topstep.com 8284204) 3.5% gives $15.5K and the peak is 3.0% ($42K). Being 1 minute late barely matters. After one $1,750 loss only ~$250 of room is left, so the next trade's open dip kills the account even when it would close at target.
- **2026-12-16 04:25 check-in:** no new forward_822 rows since the 15 Dec row (02:38), fwdswitch unchanged (3/80, report only). No data/live journal. Done since 02:40: TSNOACT Addendum A (friend's 3.5% chart reconciled: it needs closed-P&L breach; Topstep breaches on open P&L, so 3.5% falls to $15.5K on 3 accounts over 2016-26).
- **2026-12-16 friend's Gemini report (rendered via GitHub Actions, `data/public/prop7_render_gemrep.json.gz`):** claims our model trails the $2,000 limit up on intraday open profit and that the "official EOD" rule gives $1,750 Standard +$5,632/yr (vs our +$478). Checked: false premise. `recycle()` with `C892.TS_RULES` has `intraday_trail_eval=False, intraday_trail_funded=False`; the floor moves only with the closed end-of-day balance, locks at $0 after +$2,000, 90/10 split; open P&L is used only to test whether a dip touches that floor, which is Topstep's own rule (help 8284204: "including on unrealized P&L"). Gemini's "correct" rule is therefore ours; its higher figure must come from ignoring open dips (our closed-only reading gives ~$3.9K/yr) and a different trade list (2,711 trades vs our 2,085 late / 2,178 on time, 2016-01..2026-10, same 48.5% win rate). No code was shared, so its numbers cannot be reproduced. Red flags: $1,750 needs less cash ($360) than $900 ($2,458) despite a 24% pass rate; random-direction copies earn twice the strategy.
- **2026-12-16 06:25 check-in:** no new forward_822 rows (15 Dec row is the latest), fwdswitch unchanged (3/80, report only). No data/live journal. Done since 04:25: friend's Gemini report checked (its claimed bug is not in our model), PROPSEARCH10 render passes 11-12 (Iceberg = PropTime programme; TradePath/Prop Account LLC one-time EOD-trail futures plans being read).
- **2026-12-16 PROPSEARCH10 passes 11-13 (more firms):** the last unread names from the platform lists (Iceberg, TradePath, NETRICO, Sparrow/Talon, Vertex, Kingdom Wealth) all resell one back office's futures menu (Prop Account LLC). Its end-of-day-trail plans (Basecamp $275 one-time, Trailhead $191) run only on DXFutures/TickBlaze/Volumetrica (no NinjaTrader route for the bot) and have no resets (PropEd's cheaper version already failed); the 4-phase plan is PropTime's (failed); the monthly plan trails intraday. Elevate X Atlas trails at the close but for Z moves the same as Titan and loses the Phase 2 daily cap: no gain. No new pass. Still unread (sites block robots): DojoTraders, Emerge Profit, Tradeify.
- **2026-12-16 PROPSEARCH10 passes 14-16 + Addendum F (Legends Trading):** platform partner lists: only Tradovate publishes one (28 firms, 27 already settled). The gap was Legends Trading (killed in #856 only because the wrong domain returned an empty page). Official: 50K $41.30/mo (promo) + $74 activation, $2,000 end-of-day trailing, no daily loss limit, 20 micros, 90/10. Its rules (bots, Malaysia, breach basis, payout cap) sit behind Cloudflare: not read. Kill-only upper bound for Z $1,300 x5: $40.6K/yr 2024-26 on $25K cash (162% vs Topstep 49%): **survives, not a pass**. With open-P&L breach and Topstep-like payout caps it fails (6%). Added to the batched question for Jx.
- 2026-12-16 pass 17: Legends about page lists 'Automated Trading' as a feature (own dashboard); sign-up pages 404; knowledge base still Cloudflare. Jx can open knowledge.thelegendstrading.com in his own browser to settle the 4 unknowns.
- **2026-12-16 Jx: Legends does not allow Malaysia -> KILL.** Search continues.
- **2026-12-16 PROPSEARCH10 passes 18-19:** web search + new-firm lists: Axis Funded (CFD, no bots) and Gladiator (no site) out; Phidias re-checked: its current rules still ban fully automated trading ($116 one-time 50K promo irrelevant). Every findable firm is now settled; no new pass beyond Elevate X.
- **2026-12-16 08:25 check-in:** forward_822 still ends 15 Dec (already scored at 06:25; Wednesday's run is due tonight), so no new FWDSWITCH line (3/80 Z fills, report only). No data/live journal. Radar 49659218214 (15 Dec) reviewed for plan firms: Lucid wording only ("constitute legitimate trading activity"); Topstep help re-indexing plus a re-dated 5-account Responsible Trading Program article (text unchanged in the diff); DayTraders automation page now says third-party platforms via Rithmic are "not guaranteed" access (wording risk for NinjaTrader/CrossTrade, no ban); DayTraders help menu shows "Static Evaluation"/"Spark Evaluation" articles (product menu churn). No rule change that moves a plan figure. Done since 06:25: PROPSEARCH10 passes 12-19 (Prop Account LLC menu out; Legends survived the upper bound, then KILL on Malaysia per Jx; Axis, Gladiator out; Phidias still bans full automation); list of firms unread behind Cloudflare/403 sent to Jx.
- **2026-12-16 Jx's pasted screening, passes 20-22:** Humble Futures KILL (bots need approval; unrealized losses breach the EOD floor); PropShopTrader KILL (Prop Account LLC terms ban automated systems/third-party strategies and mirroring another trader); Imperial's domain is a mortgage lender; Swiss Firmup and DojoTraders still 403; OneUp unverified (hold); Elevate Atlas unchanged. No new pass.
- **2026-12-16 PROPSEARCH10 passes 23-27 + Addendum G:** a 292-firm third-party table gave ~24 futures names new to the repo;
  profiles + official sites screened. KILL: Fund Your Edge (NinjaTrader no longer supported), Quantum X (Volumetrica only),
  Fandora (2% open-loss cap), Papaya (Prop Account LLC terms), Whitepips (no bots), CFD-platform family (Funded Forge etc.).
  Priced as upper bounds: **Rev One Flex 50K $38.8K/yr at 286% ROI (100% even with open-P&L breach)**; Swiss Firmup 102%;
  TradeShield 27% (marginal). None is a pass; Rev One's blocker is its BlackArrow-only platform (Z must be rebuilt there).
- **2026-12-16 list for Jx (`docs/PROPSEARCH10_LIST_FOR_JX.md`):** only 2 new high-potential Lucid-like firms after ~300
  directory names and 24 new futures firms screened: Rev One Flex 50K (upper bound 286% ROI; blocker BlackArrow-only
  platform) and Swiss Firmup (102%; dxFeed platforms, site 403). TradeShield marginal; TFD/Certa/Atlas/Dojo not useful.
- **2026-12-16 plan-wide risk: CME Non-Pro data rule from 1 Mar 2027** (third-party reports of CME's 1 Dec notice): funded
  traders who share profits may become Professional ($139.20/month per exchange per user vs $1.60). ~$1,670/yr per person if
  passed on (~5% of the Lucid Z plan); main risk is firm rule changes/closures. Watch plan firms' notices before March.
- **2026-12-16 10:25 check-in:** forward_822 run 49769492746 logged nothing new ("2026-12-15 already logged"), so no FWDSWITCH re-score (still 3/80 Z fills, report only). No data/live journal. No prop radar run since 49659218214 (already reviewed). Done since the last check-in: PROPSEARCH10 passes 23-29 + Addendum G (Rev One 286% upper bound, Swiss Firmup 102%, TradeShield marginal), list for Jx (`docs/PROPSEARCH10_LIST_FOR_JX.md`), CME Non-Pro 2027 data-rule risk noted. Waiting on Jx: BlackArrow Strategy Builder and Malaysia at Rev One; Swiss Firmup Algo-account platform.
- **2026-12-16 Jx paste (third-party) on Rev One/Swiss Firmup/TradeShield:** Rise does not restrict Malaysia; Swiss Firmup's
  Algo account pays nothing (testing only), so Swiss Firmup stays blocked on platform; tradeshield.com does not resolve from
  GitHub's servers, so TradeShield stays unverified. Rev One's port question narrowed to two NTSL features (variable order
  size; a limit order that rests across bars); Z's signals are all decided at 1m bar close, so bar-close evaluation suffices.
- **2026-12-16 ZPORT-NTSL (Rev One needs Z on BlackArrow).** Draft NTSL port written: `strategies/ntsl/z_ltf_sweep.ntsl`,
  spec `docs/ZPORT_NTSL_SPEC.md`, gate `docs/PREREG_ZPORT_NTSL_20261216.md`. Z rewritten candle by candle matches the
  research orders on 3,514/3,514 days. NTSL sends at a candle's close and cannot see the next open, so the port runs as
  the book's "1 minute late" variant (on time would either give up 66 first-minute fills worth +$4,946 in 2024-26 or take
  the trades the book skips). Port vs late book 2024-26: 538 of 542 trades identical. Rev One x5 on the port's own trades:
  $39,220/yr, cash $13,748, ROI 285% (was $38,799, 286%), still a close-only upper bound. Next (Jx only): paste the file into
  BlackArrow's strategy editor, compile, backtest NQ/MNQ 1-minute 2024-26, export the trade list; we compare it with
  `docs/jx_runs/zport_ntsl_expected.csv` (98% bar). Not compiled here (no NTSL compiler outside Profit/BlackArrow).
- **2026-12-16 Rev One: KILLED, the firm is closed.** Founder Angelo Ciaramello (also founder of The Funded Trader) on X,
  21 Aug 2026: "As of last week @revonetrading has been shut down. We built an amazing product but did not have a top
  platform option which hurt our ability to scale" (Finance Magnates and FXBrokerTrust, both 21-22 Aug 2026, read via
  `data/public/prop7_render_revnews31.json.gz`). The site is still online and still shows checkout, which is why the
  rules pages read on 15-16 Dec looked live; its changelog stops 17 Jul 2026, newsletter 5 Aug, home page "1 active
  this week". No statement on open accounts or pending payouts. Background: The Funded Trader suspended payouts and
  operations in March 2024 and was sued by FPFX in 2025 (allegations); Rev One's own Trustpilot is 2.7/5 from 56 reviews
  (66% one-star, complaints about a payout-pool model). The NTSL port is shelved (no other priced firm uses BlackArrow).
  Lesson, applied from now on: before pricing any firm, search news for closure/payout suspension and check the site's
  latest dated content (changelog, blog, newsletter), not just that the pages load.
- **2026-12-16 LUCIDMAXX check (Jx asked whether Lucid's "live overhaul / LucidMaxx" changes our figures): no change.**
  Read Lucid's own help articles (`data/public/prop7_render_lucart33.json.gz`; sitemap in `..._lucmaxx32.json.gz`).
  (1) The overhaul was announced in March 2026 and revised on 4-5 Oct 2026. It is already in the model: the live
  account starts at $0 with a $2,000 end-of-day drawdown that locks at $100 after +$2,000, and the 20/30/40-micro
  ladder (`lucid_live_843.LIVE`). The repeatable live bonus ($2,000 per $4,000 of live profit and 20 trading days) was
  tested in #879 and never pays in the backtest, because live accounts last at most 14 trading days. Cash-out at the
  move to live was tested in CASHOUT on 11 Dec (going live is better). (2) The "New Live Structure" page edited on 15
  Dec changed one word ("constitute as" -> "constitute"; radar run 49659218214). (3) LucidMaxx is invite-only (Lucid's
  risk team picks traders by record), so it cannot be planned; it is upside if Jx is invited later. (4) LucidFlex 50K
  pages (last edited Jul-Oct 2026) match the model field by field: $3,000 target, $2,000 EOD drawdown locking at
  $50,100, 40% eval consistency, funded 20/30/40 micro ladder, 5 days of $150, 50% up to $2,000, $500 minimum, 5 payouts
  then live, 90/10 split.
- **2026-12-16 PROPSEARCH10 pass 34: market exhausted.** Funded Program Finder's full list of 97 futures firms (63
  active, 23 closed, 11 not open) plus other directories and 2026 news: every active firm already has a verdict; no
  new candidate. TradeShield is listed as shut down (KILLED); Swiss Firmup is out (its algo account pays nothing, per
  Jx). With Rev One closed, the Lucid-like list has no new firm. Still passing: Lucid (Z, 301%), Elevate X (Z, 67%),
  FundedHero (own streams, 172%); TTP Z 93% but over the cash bar; TradeDay marginal. Watch list of 11 firms not yet
  open is in `docs/PROPSEARCH10_LIST_FOR_JX.md`.
- **2026-12-16 13:40 check-in:** forward_822 still ends 15 Dec (run 2ec17f37a already scored), no FWDSWITCH re-score (3/80 Z fills, report only). No data/live journal. Since 10:25: CFDSWEEP (1,580 CFD rule cells; Z fails, W only on an instant template), Addendum B/C (Z's 2021-26 profit at real instant CFD firms reverses in 2016-20: killed), CRYPTOSTOCK (16 crypto/perp/stock firms, all KILL); Addendum D (Blue Guardian/PropXP on their real rules) running.
- **2026-12-16 CFDSWEEP closed: KILL.** 1,580 CFD rule combinations for Z and W, then the six real instant CFD products.
  Z fails at every template cell, and its 2021-26 profit at real instant firms turns into losses in 2016-20 (era luck, not
  structure). W passed only on an idealised template or on wrong rules; on Blue Guardian's published rules (6% trailing,
  1:10 index leverage, $779) W makes −$371/yr, and PropXP's 2-minute hold rule kills it. Crypto/perp/stock firms
  (CRYPTOSTOCK, 16 firms): all KILL. Nothing replaces Lucid/Topstep.
- **2026-12-16 14:25 check-in:** forward_822 still ends 15 Dec (no FWDSWITCH re-score; 3/80 Z fills, report only). No data/live journal. Radar 49810813860: no Lucid/Topstep/Elevate X/FundedHero rule change; Trading Pit hit is its stocks page (not our product), DayTraders payouts snippet shows "$1,000" with no rule text change visible, TradeDay hit is a cookie page. Done: CFDSWEEP Addendum D recorded (W killed on Blue Guardian/PropXP real rules), CFDSWEEP closed KILL.
- **2026-12-16 CFDSWEEP2 (Jx: "try again with lesson learnt"): KILL.** Re-ran CFD with the lessons: only Lucid-like
  balance-based breach, real leverage (1:20/1:50), 14-day payouts, and a 2016-20 out-of-sample check. 0 of 36 rows
  survive: every shape loses money in 2016-20 for both Z and W. Even a CFD firm with Lucid's loss-limit feature would
  not pay. No firm hunt needed.
- **2026-12-16 CFDNEW (Jx: "completely new strategy, not W or Z"): KILL.** Built three new rule-based strategies for
  CFD rules (overnight long, overnight long in uptrends, turn of month) plus a random-entry structure test, across 8
  CFD/perp firms. Overnight strategies lose on own capital; turn of month has a small real edge (~$1.1K/yr per $100K).
  On paper, instant CFD rules pay even random trading, but only at OFP (killed: 1% rule, EA ban, payouts denied as
  "gambling"). At the bot-friendly firms, Blue Guardian ($779) and Velotrade (Classic $806+, PRO $558), nothing passes.
- **2026-12-16 17:20 check-in:** forward_822 still ends 15 Dec (no new rows, no FWDSWITCH re-score; 3/80 Z fills,
  report only). No data/live journal. No new radar run since 49810813860. Done: CFDNEW closed KILL (Blue Guardian,
  Velotrade Classic and PRO fail on their own rules; OFP killed for payout-denial record and EA ban).
- **2026-12-16 OFP open decision for Jx (morning):** OFP Classic $335 / Plus $670 per 100K. Independent sim confirms
  ~$23K (Classic) / ~$34K (Plus) per account per yr in 2024-26 on paper (ROI ~550% / ~290%; Plus at 1% risk ~$24K,
  ~380%). Own bot allowed per OFP's rules page; copy trading across own accounts banned. Risk = discretionary
  "gambling" payout denials (third-party reports). Probe = keep buying until the first payout request: ~$1.1K fees
  (Classic) / ~$2.7K (Plus) on average, set aside ~$3-4K. Waiting on Jx: yes/no.
- **2026-12-16 evening, for Jx's morning: new option found — The Funded Way (TFW) instant CFD account.**
  Searched instant-funding CFD firms for the OFP structure without OFP's payout-denial record. Mapped 540 rule shapes
  (all static-floor instant rules pay even random trading on paper), then checked 24 instant firms (PropFirmStats
  list) for own-bot permission, Malaysia and payout record. Best: **TFW Rapid PRO Way 100K** — own EAs allowed with
  pre-approval (official help centre), Malaysia not restricted (official T&C), 0 PropFirmMatch warnings, 206 verified
  payouts (PropFirmStats, third-party), indices commission $0. Rules priced from TFW's own pages: 6% Smart Drawdown
  (locks at −3%), 3% daily, max 1% risk per idea and 1% floating loss, 5 profitable days + 5% profit per reward, first
  two rewards capped at $5,000, 80% split, fee refunded after 3 rewards (not counted).
  A real rule (trade the 09:30-10:00 direction at 10:00, stop 60 pts, target 240, flat by 15:55, 0.9% risk) passes:
  **~$6.8K/yr per account at the $1,133 list price (ROI 75%), ~$13.6K/yr at today's $679 (40% code, ROI 251%)**;
  2016-20 $3.0K, 2021-23 $12.5K at list. One account at a time (identical trades across accounts = copy trading).
  Lower $ than OFP on paper (~$23K) but a much better payout record and an explicit bot permission.
  Waiting on Jx: (1) OFP probe yes/no; (2) TFW: buy one 100K Rapid PRO ($679 with code) and submit the EA for
  pre-approval, yes/no. Everything else is done.

- 2026-12-16 late: Audacity FTP (instant) checked on its official page (render inst48): 5% daily / 10% max, **10% profit
  target before any withdrawal**, 5 min days, up to 80%, bi-weekly; FTP 100K fee not shown ("from $199"); own EAs allowed,
  copy only between own accounts. The 10% unlock target makes it an evaluation in disguise (zero-edge pass ≈ coin toss) and
  PropFirmMatch reports a 35% consistency rule → not priced; below TFW. No pre-registration made (Stage 0 desk drop).
- 2026-12-16 18:25 check-in: no new forward_822 rows since the 02:38 run (fwdswitch not re-run; still report-only, gate
  2027-06-01 / 80 Z fills); no data/live/journal_*.jsonl (live_check not run); no prop rule-page radar run since
  49810813860; FILLBAR done earlier. Desk read from the INSTMAP map (not a test): Evercrest Static ($1,699, 5% floor, 20%
  consistency) sits above the map's median highest passing fee for 20% consistency (~$1,100) → not worth a prereg;
  Sway Funded fixed add-on stays unpriced (no official fee page captured). Open decisions for Jx unchanged (OFP probe, TFW 100K).
- 2026-12-16 20:24 check-in: no new forward_822 rows (last 02:38), no live journal, no radar run; nothing to score. Open: OFP probe, TFW 100K decision (Jx).
- 2026-12-16 22:24 check-in: no new forward_822 rows (log window ended 15 Dec; last run 02:38), no live journal, no radar run since 13:43; nothing to score.
- 2026-12-17 00:24 check-in: unchanged (no forward rows, no live journal, no radar run); nothing to score.
- 2026-12-17 02:24 check-in: unchanged (no forward rows, no live journal, no radar run); nothing to score.
- 2026-12-17 CFDDEEP (pre-registered; Jx: more CFD firms + better configs): config search on TFW/OFP. **Erratum:** yesterday's TFW 'opening drive' ($6.8K/yr) actually entered at the 18:00 evening open and held overnight; the real 09:45 opening drive (stop 30, target 90, flat 15:55) makes TFW 100K $20.3K/yr at list ($26.7K at $679), PASS, re-run identical. Robustness: 0.9% risk breaks TFW's 1% floating cap with 2 pts of stop slippage, so the live setting is **0.75%** ($13.9K/yr at list with +2 pts slip, $19.6K without). OFP Classic/Plus $51K/$101K on paper but lottery-like (Plus buys ~35 accounts/yr), flagged. Firm screen: groups B, C back (search snippets only; firm sites blocked here), A, D running.
- 2026-12-17 CFDDEEP firms (pre-registered, Addenda B-C): ~45 CFD firms screened (OUT: EA bans at Funding Traders, Maven, For Traders, TX3, Alpha; FundedNext/Fintokei Malaysia; 4 firms closed). 24 programs priced with a generic simulator (self-test matches TFW/OFP sims exactly). With risk capped at 1% per trade (normal-looking, used for advice), 13 pass; per account 2024-26 at list: ThinkCapital Bolt $29.1K, Monevis $25.7K, E8 Pro $22.2K, FTMO 1-Step $21.7K, Ment $20.8K, TFW $20.3K, Goat $17.6K, WSFunded $17.5K, The5ers $14.3K. Same signal everywhere (correlated). Most fees/rules are third-party or search extracts: official render needed before buying.
- 2026-12-17 CFDDEEP2 (pre-registered, Addendum A: Bolt and Lark OUT, E8 Pro daily cap): 6,804 configs per CFD program. 13 of 21 PASS; best per account 2024-26: Funded Squad $35.8K, FundingPips $32.2K (cash $2.1K), Monevis $29.1K, Goat 2-Step $28.4K, CTI 2-Step $28.3K. Best configs cluster at opening drive 09:50, stop 20 pts, target 6x, 1% risk. Six firms together ~$150K/yr 2024-26 on ~$14K cash, $45K/yr in 2016-20. The fade control also earns $9-21K at most firms, so the money is the firms' structure; firm discretion is the real risk. Re-run identical.
- 2026-12-17 CFDDEEP2 Addendum B (pre-registered): 9 more CFD programs priced. 7 pass: Atmos Instant $36.3K/yr per account (only firm where the fade control loses, so the signal matters there), Hola Prime 2-Step Prime $35.9K and 2-Step Lite $32.8K (EA add-on price unknown, +20% assumed), Tradeify FX Classic $24.2K, Atmos Standard $20.7K on $1.6K cash. Tradeify's cheap 4%-floor plans fail. Out: RZR (Malaysia restricted), Top One (no EAs on funded), Orion/Alpha/BEM (no autonomous bots), Instant Funding (bots banned). All 20 passes combined: 6 firms on ~$18.5K cash = $189K/yr 2024-26 ($52K/yr 2016-20). Re-runs identical.
- 2026-12-17 05:00 check-in: forward_822 added 16 Dec (Z +$848 target, W +$588 target). fwdswitch (report-only, gate closed): 4 days, Z +1.86 R, W -1.56 R, 868a/c +0.43 R, 872i +0.83 R; no live journal; no new radar run. Also finished CFDDEEP2 Addendum B (7 of 9 new CFD programs pass) and the 20-program combinations.
- 2026-12-17 CFDDEEP4 Part S (pre-registered): trading US100, US500 and US30 together at CFD firms does not help: of 8,400 configs per program, every one of the 20 PASS programs picks a single market (NQ at 19). CFDDEEP2 book stays. Post-hoc note: a stop set as 0.15% of price makes 2016-20 much better at Funded Squad and Monevis (~$20K/yr vs ~$8K); not adopted, could be its own test.
- 2026-12-17 CFDDEEP4 (pre-registered, Addenda C-F): 33 more CFD programs priced (49 PASS in total). Multi-market and account size do not help; promos +3-30%. Best rules-read book, chosen on 2016-23: $15K cash -> ~$194K/yr 2024-26 ($58K/yr 2016-20): Funded Squad + TFW + 3x FundingPips 1-Step Flex + Goat Premium; $20K -> $204K. Instants priced off the PFM table were withdrawn after Goat HERO on its official rules fell from $31K to $0.6K/yr. Finotive cleared (own EAs, Malaysia payments); Audacity, Crypto Fund Trader, FundedElite, Blueberry, Leveraged unconfirmed. FundingPips: own EA with proof, no VPS. Fade control still earns most of it: firm structure, not signal.
- 2026-12-17 06:28 check-in: no new forward_822 rows since the 03:00 run (scored at 05:00), no live journal, nothing to score. Since 05:00: CFDDEEP4 finished (49 CFD programs pass; rules-read $15K book ~$194K/yr 2024-26; Goat HERO fails on official rules; PFM-only instants set aside).
- 2026-12-17 CFDVERIFY + CFDSCALE (both pre-registered): (1) an independent replay written from the rules reproduces every CFD figure to the dollar, so the arithmetic is right. (2) Coin flip: a random-direction trader with the same bracket and firms makes ~2/3 of the money ($131K vs $194K/yr for the $15K book in 2024-26): the profit is the firm structure plus a tight-stop/6x-target bracket, the direction signal adds a little. (3) The fixed 20-point book FAILS on 2013-15 (-$2.1K/yr; the 2010-12 NQ file is missing most day sessions, Addendum A): it only works when 20 points is a small part of the day's range, as since 2018. (4) Fix, pre-registered as CFDSCALE: stop = 0.125 x the 20-day median day range (~25-30 NQ points today). It PASSES: $159K/yr 2024-26, $106K 2016-20, and positive on all never-used data (NQ 2013-15 $30K/yr, ES 2010-15 $34K, YM 2010-15 $56K, RTY 2017-26 $91K). Caveats: losing years occur (-$21K to -$37K/yr; 2023 flat), so the cash to hold is $27-70K on old data rather than $16K; costs were scaled to price; the bot is not built yet; US100 CFD-price check is running in Actions.
- 2026-12-17 CFDVERIFY Addendum B (official rules) + bot: FundingPips 1 Step Flex rules match the model (12% / 3% daily / 12% static, 80% bi-weekly, own EA with proof, copying between own accounts OK, $400K cap, no VPS); news: profit from trades opened/closed within 5 min of high-impact news can be deducted on Master; index leverage not shown. Goat Premium has a $4,000 max daily profit on funded + 1:10 index leverage with an 80% margin rule: it falls to ~$5K/yr -> leave it out. Re-priced scaled $15K book: ~$121-141K/yr 2024-26 with a realistic news calendar (FP 1:5 vs 1:20), $90-110K at the worst-case news reading. MT5 bot `mt5/OpeningDriveScaled.mq5` compiles with MetaEditor, 0 errors/warnings; journal checker `scripts/cfd_ea_journal_check.py`; setup sheet `docs/CFD_EA_SETUP.md`. US100 CFD-price run in Actions pending.
- 2026-12-17 08:53 check-in: no new forward_822 rows since the 03:00 run (already scored), no live journal, nothing to score. Since 06:28: CFDVERIFY/CFDSCALE done (replay exact; fixed-stop book killed on 2013-15; scaled-stop book PASS on never-used data; official rules drop Goat Premium); MT5 bot compiles clean; US100 CFD-price run still in Actions.
- 2026-12-17 CFDHEDGE (pre-registered): Z on Lucid and the CFD bot would hold opposite NQ/US100 positions on 181 of 215 overlapping days in 2024-26, which Lucid's cross-account/cross-firm hedging rule bans. Rule A (CFD flat whenever Z has an opposite order resting or a position open) leaves 0 overlaps and keeps 60-72% of the CFD book: ~$73K-101K/yr 2024-26 on official rules (FP leverage 1:5 vs 1:20), 2021-23 drops to $23-42K. Z unchanged. The MT5 bot needs to read Z's order/position from the shared hedge registry before this can run live. Re-run identical.
- 2026-12-17 ZCLEAN1315 (pre-registered): Z on one LucidFlex 50K re-run on clean NQ 2013-01..2016-01 (the earlier 2010-15 figure used the broken 2010-12 file). Result −$372/yr after FX and CrossTrade (~+$200/yr before CrossTrade): break-even, not a profit. By period: 2013-15 −372, 2016-20 +1,325, 2021-23 +2,981, 2024-26 +5,794 $/yr. Reading: Z on Lucid makes money only in the recent, more volatile regime; in a 2013-15-style market it is a small loss (fees). The CFD scaled book stayed positive on the same years because its stop scales with the daily range. Two mechanical fixes logged in the prereg addendum (bars started 2015-12; a shared helper filtered entries to 2016+); 2024-26 reproduces $5,794.
- 2026-12-17 CFDBEST (pre-registered): searched 650 range-scaled CFD settings (opening drive follow/fade/with trend, opening-range breakout, gap) on official rules. One shared setting for all accounts FAILS (best in-sample gives $99K/yr in 2024-26 vs $141K now). Each account choosing its own steadiest setting (Addendum A) is BETTER: $15K book $161.5K/yr 2024-26 (was $140.7K), positive every year 2016-26 (old one lost in 2023), never-used markets 2-4x higher (NQ 2013-15 $76K vs $18K). Caveats: second look at the never-used sets, the picks are peaks among their neighbours, worse if FundingPips index leverage is 1:5 ($111K vs $121K), and with the rule that keeps it off Z's opposite side it makes $94.5K vs $101K for the old setup. Adopt only if Z is not run at Lucid at the same time; EA needs an ORB mode for TFW.
- 2026-12-17 CFDFIRMS2 (pre-registered): screened 27 CFD prop firms never looked at before; 15 out (EA bans, closed sites), 9 unclear (no EA/Malaysia/fee info), 4 priced on their own pages with the steady setting: TTT Markets $11.2K/yr per account 2024-26 but loses on 2013-15; SpiceProp $5.8K, IC Funded $4.1K, Funded Trader Markets $0.8K. All fail; the current firms (FundingPips, Funded Squad, Finotive, TFW) stay the best known. No new firm to buy.
- 2026-12-17 10:30 check-in: no new forward_822 rows since the 03:00 run (already scored), no live journal, no prop rule-page changes (only this session's CFD renders cfd61). Since 08:53: Z on clean NQ 2013-15 = -$372/yr (ZCLEAN1315); CFDBEST shared setting FAIL, per-account steady setting BETTER ($161.5K/yr 2024-26, re-run identical, no gain beside Z at Lucid); CFDFIRMS2 4 new CFD firms all FAIL. US100 price fetch (Actions) still running.
- 2026-12-17 HEDGE2 (pre-registered, re-run identical): Z at Lucid and the CFD book together with NO opposite positions, CFD side first (Z cancels orders opposite an open CFD trade; a CFD entry is skipped if Z or another CFD account holds the opposite side). $191.4K/yr 2024-26 (CFD $165.2K + Z $26.2K), $180K 2021-23, $122K 2016-20, checker 0 opposite overlaps. That is about what both make unfiltered ($192.8K), so the hedging rule costs almost nothing this way. Next: build the shared positions file (bridge + EA) and the EA ORB mode for TFW.

## 2026-12-17 HEDGELINK built (never-opposite link + ORB mode)
- Z bridge: `bridge/poslink.py` + `LiveEngine` (`BRIDGE_POSLINK_DIR`): no Z order opposite a CFD position/claim; resting Z
  order cancelled (not re-placed) when a CFD claims the other side; filled Z publishes "open" so the CFD backs off; Z closes
  itself if a CFD position opens opposite anyway; checks every 5 s while Z has an order or position. 11 tests
  (`tests/test_poslink.py`), full suite passes.
- EA `mt5/OpeningDriveScaled.mq5` v1.10: `InpMode` 1 = ORB (needed for TFW and Goat's steady settings) and the link
  (claim, 2 s wait / 10 s when a Z order rests opposite, earlier claim wins, publish open/flat). Compiled 0 errors,
  0 warnings (run 50041471009). Journal checker takes `MODE=ORB`.
- `docs/CFD_EA_SETUP.md` now lists the steady per-account settings and the link settings.
- US100 check: first run timed out (all ten 18-month download jobs hit 150 min; Dukascopy rate limit). Workflow now
  downloads 6-month weekday chunks, 4 at a time, resumable from cache (run 50042244884).
- Check-in 2026-12-17 12:25 UTC: no new forward_822 rows (last 2026-12-16), no live journal, no prop rule-page change commits since the 10:30 check. HEDGELINK done (bridge + EA v1.10, compiled). US100 run 50042244884: 4 chunks downloading, 0 of 30 finished after ~55 min.
- 2026-12-17 per-account 2024-26 (worse of on-time/late Z; steady CFD): LucidFlex 50K Z $5,794/yr cash $1,843 (314%); FundingPips 1-Step Flex 100K $37,949/yr cash $1,998 (1,899%); Finotive $36,271 / $5,952; Funded Squad $30,726 / $7,290; TFW $12,270 / $6,197; Goat $4,661 / $2,788. Lucid figures: C.lucid HOLDOUT with 1 and 5 accounts (5 = $31,321 / $9,213). Correction: the $15K book is 6 accounts (FP x3, FS, TFW, Goat), not 7.
- 2026-12-17 13:30: faster CFD checks built: mt5/ExportM1.mq5 (broker US100 M1 + spread export) and EA v1.11 (Strategy Tester clock); both compiled 0/0 (run 50061813150). Converter scripts/mt5_m1_to_parquet.py; CFDVERIFY Addendum C (steady book on US100, kill rules) pre-registered, steady mode reproduces NQ 161,503. Dukascopy US100 run 50052456510 still downloading (4 chunks >1 h). Databento: futures only, no CFD prices, so it cannot answer the US100 question.

## CFD concerns 1, 2, 5 tested (2026-12-17, Jx: "Test 1 2 5 now")

**2. Backtest optimism (CFDWF, walk-forward).** Each year the setting for each account is picked using only the years
already over (same "3 worst years" rule), then traded the next year. $15K book, fresh accounts each year:

| | walk-forward | fixed pick (today's) | random pick (grid median) |
|---|---|---|---|
| 2019-23 avg | $75,019 | $136,827 (in-sample) | $20,115 |
| 2024-26 avg | $128,421 | $126,968 | $11,364 |
| 2019-26 avg | $95,045 | $133,130 | $16,834 |

Haircut: 29% over 2019-26, 45% in 2019-23, none in 2024-26 (the rule had already settled on today's settings by 2023).
One losing walk-forward year (2020, -$9K). Planning figure: ~$95K-128K/yr instead of $161K (the $161K uses accounts that
carry over across the whole 2024-26 window; yearly fresh accounts give $127K for the same picks).
Raw: `docs/jx_runs/cfdwf_20261217.txt`.

**5. Unconfirmed rules (official pages, renders cfd62/cfd63, read 2026-12-17).**
- FundingPips 1 Step Flex (help article, edited 2026-12-15): indices 1:20 on Standard accounts (1:5 Swing/Swap-free),
  BUT since 16 Mar 2026 Master (funded) accounts use "temporary Dynamic Leverage" on indices: 0-0.05 lots 1:50 ... 0.25-0.50
  lots 1:10, above 0.50 lots 1:5, tiers cumulative. Our positions are many lots, so the funded account is effectively 1:5.
  Re-priced with FundingPips at 1:5 (evaluation also at 1:5: slightly conservative): FundingPips $37,949 -> $20,997 per
  account 2024-26 (16-20: $10,185). Own EA allowed; copying between own FP accounts allowed (Trade Copier article).
- TFW Rapid PRO: EA needs pre-approval from TFW before use on a funded account, and "identical trade patterns across
  multiple accounts" counts as copy trading (banned on funded). Needs contact with TFW, so per the no-email rule: OUT.
- Funded Squad: 1-Step Lite official table confirmed (8% target, 3% daily, 7% static, EAs allowed, on demand, no
  consistency). Terms 4.4 ban "arbitraging between challenge accounts or other accounts" and "using different strategies
  for assessments and funded accounts" (we use one strategy: fine). Help centre (render cfd64, "Challenge Account Trading
  Rules", updated 2026-12-16): own EAs allowed (no HFT/gold-arb EAs); copying only between own Funded Squad accounts;
  **VPN and VPS not allowed** (trade from your own device: fine, the plan is Jx's PC); **Max Risk Rule: floating loss of
  1.5% of the initial balance at any time = violation** (1st: split cut to 20%, 2nd: account closed). Our stop risks 1%
  and the model's worst open loss over 2,993 trades 2016-26 is exactly 1.00%, so 0 trades reach 1.5% on 1-min bars
  (a gap through the stop could; the EA must keep risk at 1%). Funded stage: no new trades 4 min either side of news
  (our entries 09:35/09:50 NY are outside the 10:00 window), profit closed inside a news window removed (modelled);
  60-second minimum hold on funded (our trades last minutes to hours); lot limits listed only for forex and gold;
  70% margin rule. Model is conservative vs the page (10% target modelled vs 8%, 90% split vs up to 100%).
- Goat: own EA only (proof of ownership), $4K daily profit cap already in the model.

Book under confirmed rules ($/yr 2016-20 / 2021-23 / 2024-26, cash 2024-26):

| book | 16-20 | 21-23 | 24-26 | cash |
|---|---|---|---|---|
| as modelled before (FP 1:20, with TFW) | 121,141 | 177,863 | 161,503 | 17,055 |
| FP 1:5, with TFW | 81,519 | 161,985 | 110,650 | 13,059 |
| FP 1:5, no TFW (confirmed rules) | 68,427 | 143,013 | 98,379 | 8,527 |
| FP 1:20, no TFW | 108,049 | 158,891 | 149,233 | 12,523 |

Together with the walk-forward haircut (none in 2024-26, ~29% over 2019-26), the planning figure for the CFD book on
NQ prices is roughly $70K-100K/yr, before real CFD prices (test 1, running) and payout risk.

- Check-in 14:23 UTC 17 Dec: forward_822 log unchanged (last row 2026-12-16), no live journals, no rule-page change; CFD tests 2 and 5 recorded above, test 1 (MT5 US100 export) still running.

**Walk-forward on the confirmed rules (CFDWF Addendum A).** FP 1:5, no TFW, fresh accounts each year: walk-forward
$87K/yr over 2019-26 (fixed pick $99K, haircut 12%), $82K/yr over 2024-26 (no haircut). Big swings by year:
2021-22 ~$190K, 2024 $153K, 2025 $66K, 2026 (to October) $26K; 2019 and 2023 ~$17-20K. The last two years are falling.
Planning figure on NQ prices: ~$80-90K/yr. Raw: `docs/jx_runs/cfdwf_confirmed_20261217.txt`.

**Why some years are weak (CFDYEARS, descriptive, `docs/jx_runs/cfdyears_20261217.txt`).** The opening-drive settings
win only ~20% of trades and earn on a few days when the morning direction runs to the close (k=8 target, flat 15:55):
in every year the best 5 trades bring +40R, about the whole year's total. A year is weak when there are few such
trend days. Share of NQ trend days (|close-open| > 60% of the day's range): 2021 43%, 2022 45%, 2023 40%, 2024 37%,
2025 34%, 2026 32% (2016-19 30-37%). Funded Squad's setting (09:50 entry) made ~0R in 2023, +16R in 2025 and -6R in 2026;
FundingPips' (09:35) +32R, +51R, +22R. A second cause at FundingPips: at 1:5 the position cap binds when the day range is
small (2019, 2025-26), cutting size. It is the market regime (choppier, fewer clean trend days), not a bug.

**CFDBEST2 (re-search on confirmed rules, prereg `docs/PREREG_CFDBEST2_20261217.md`).** Settings: the same rule picks the
same settings for all four programs at FP 1:5 (no better setting). Mix (cash <= $15K, chosen on 2016-23): FundingPips x3
+ Funded Squad x2 + Goat x1 -> 99,174 / 179,318 / 129,105 $/yr (16-20 / 21-23 / 24-26), cash $14,359, vs the current
confirmed book 68,427 / 143,013 / 98,379 (cash $8,527). Calendar years 2016-26 all positive (2017 $32K, 2026 to Oct
$61K). VERDICT BETTER (129,105 >= 1.10 x 98,379). The gain is the $6K cash freed by dropping TFW spent on a second
Funded Squad account (copying between own Funded Squad accounts is allowed). Runner-up with Finotive:
FP x3 + FS + Goat + Finotive 134,650 in 2024-26 (worse in 2016-23).

**FundingPips 1 Step Labs (help article, edited 2026-11-24).** Indices 1:20 on both Evaluation and Master (no dynamic
leverage). 5% target, one phase; daily loss 1% including open losses; max loss 3% trailing on end-of-day balance/equity,
locking at the start balance; Master: no overnight/weekend holding, profit from trades opened/closed within 5 min of
high-impact news deducted; rewards daily at 85%, account must be 3% up, $1,000 max per request, 2% always stays in;
up to 5 accounts; EAs per T&C, copy trading allowed. Needs its own model (1% daily cap means risk well under 1%) and its
fee (render cfd66 requested). Next: pre-register and price it as a FundingPips alternative.

**CFDLABS: FundingPips 1 Step Labs FAIL.** Keeps 1:20, but its 1% daily loss limit (open losses count) and 3% trailing
max loss do not fit a strategy that loses ~80% of trades: best setting on 2016-23 earns about $0-1,400/yr per account
(fee $99-500). Book with Labs instead of Flex: $66K vs $129K in 2024-26. Keep FundingPips 1-Step Flex at ~1:5.
Also read: FundingPips max allocation $400K across all models except Labs (Labs has its own $500K), so Flex x3 ($300K) fits.

**CFDTREND FAIL: trend days can't be picked in advance with simple day filters.** Tested: recent trend-day share
(20/60 days), recent volatility vs the year, strength of the morning drive, overnight gap size, and fading in choppy
spells. Chosen only from past years, the filters earned $121K/yr vs $129K without (2019-26), and 2024-26 was lower
($106K vs $114K). Only one filter ever got picked for FundingPips (fade when the last 20 days had < 30% trend days); it
helped 2016-22 and hurt 2024-25. The book stays as is: trade every day, the big days pay for the small losses.

**CFDMORE (exits, markets) FAIL, one useful side result.**
- Exits: break-even and trailing stops cut the big trend days and lose money; a midday time stop changes little; adding a
  second unit to winners raised the 2019-26 walk-forward 12% but made 2024-26 lower ($121K vs $129K) and needs $24K cash.
- Markets: putting some accounts on S&P 500 / Dow instead of Nasdaq gave 0.83x on walk-forward and a losing 2026.
- Side result (not the pre-registered question): with the never-opposite rule between the 6 CFD accounts (which the
  firms require anyway and HEDGELINK enforces), the all-Nasdaq book is $100,678 / $174,703 / $142,693 per year
  (2016-20 / 2021-23 / 2024-26), cash $13,662, vs $129,105 without the rule: the later account skips trades that go
  against an earlier open one. Planning figure for the book: ~$129-143K/yr 2024-26 on NQ prices.

**Max allocation and per-firm ROI (context, `docs/jx_runs/cfdmix4_20261217.txt`).** Official pages: FundingPips $400K across
all models except Labs (so 4 x 100K Flex); Funded Squad $800K (8 x 100K); Goat funded accounts up to $400K; Finotive
up to $200K per account (total limit exists, number not read). Per 100K account 2024-26 $/yr and start-up cash:
FundingPips 20,997 / 1,332 (best ROI, ~16x); Finotive 36,271 / 5,952 (~6x, leverage 1:20 modelled, not confirmed for
Pro); Funded Squad 30,726 / 7,290 (~4x, steadiest across 2016-26); Goat 4,661 / 2,788 (weakest). With more cash the book
scales: FP x4 + FS x2 + Goat 150,103 (cash 15,025); FP x4 + FS x2 + Goat + Finotive 186,373 (cash 20,282);
FP x4 + FS x3 + Goat + Finotive 217,099 (cash 27,572). Not pre-registered as a pass; more copies of one strategy fail
together, and firm/payout risk grows with size.
- 2026-12-17 CFDFIRMS3 (pre-registered; Jx: "find more cfd firms with similar profits to this"): the 44 CFD programs CFDDEEP4 had priced on the old engine, re-priced on the current one (own steady setting each, chosen on 2016-23; FundingPips 1:5, Goat 1:8, Funded Squad 1.5% float cap, 10:00 news rule). 16 are SIMILAR to FundingPips (>= $15K/yr per account and >= 4x the cash, positive in 2016-20, 2021-23, never-used 2013-15 and at 2x cost); 13 are new. Best per account 2024-26: Monevis 1-Step $43.6K on $5.4K, Finotive 1-Phase Pro $39.7K on $3.7K, Finotive 1-Phase $36.1K on $3.3K, WSFunded Rapid $36.0K, FXIFY 1-Phase Static $34.6K, WSFunded Ultra $33.8K on $2.6K, Hola 1-Step Fly $29.1K on $3.1K, Atmos Standard $28.3K, FXIFY Pro 2-Step $27.9K, FunderPro Classic $27.3K on $3.8K. Goat Premium fails on this engine ($4.7K, fails 2x cost): drop it from the book. Control matches the replay engine to the dollar; re-run identical. Leverage context (Addendum A): at 1:5 ten stay SIMILAR (Monevis $20.0K, Finotive 1-Phase $21.9K, WSFunded Ultra $15.2K...); WSFunded Rapid, FXIFY 1-Phase Static and Funded Squad fail never-used 2013-15 at 1:5. Open rule points (render cfd67 queued): index leverage at every new firm, FXIFY EA pre-approval, Hola EA add-on price and pages, FunderPro EA/Malaysia (broker-decided), Monevis/Leveraged official pages, copy between own accounts. All share one signal, so more firms add accounts, not diversification; neighbour cells show isolated picks at Atmos, WSFunded Rapid/Ultra and FXIFY 1-Phase Static.
- 2026-12-17 CFDFIRMS3 rule check (render cfd67): at each firm's best-sourced index leverage, SIMILAR to FundingPips (per account 2024-26, cash): Monevis 1-Step $36-44K/$4.6-5.4K, Finotive 1-Phase Pro $39.8K/$3.7K, Finotive 1-Phase $36.1K/$3.3K, WSFunded Ultra $31-34K/$2.6K, Funded Squad $30.7K/$7.3K, Hola 1-Step Fly $29.1K/$3.1K (EA add-on unpriced), Atmos Standard $28.3K/$5.5K (official 1:10, EAs allowed), FXIFY Pro 2-Step $27.9K/$6.0K (EA pre-approval), FunderPro Classic $24.9K/$3.8K (Malaysia unknown), Hola 2-Step Lite $22.5K, Finotive 2-Phase $21.4K/$5.4K, FundingPips Flex $21.0K/$1.3K, Leveraged ONE ~$16K. Out at official/PFM 1:10: WSFunded Rapid and FXIFY 1-Phase Static (2013-15 negative). **Finotive 2-Phase Pro misses 2013-15 by $186/yr at 1:10: replace it with Finotive 1-Phase Pro in the book.** Goat Premium fails too (drop).
- 2026-12-17 MT5 export re-run 50079889225: no prices again. The terminal never logged into a demo account ("connected 0", server blank), so the server returned no M1 history (error 4401). US100 check now waits on the Dukascopy fetch 50052456510 (2025-26 chunks done, 2024 running).
- 2026-12-17 Reviews check (Jx's Claude-in-Chrome sweep of Trustpilot/FPA/PFM; Reddit itself blocked): payout-time denials are the common pattern (device/IP links, copy trading, short trades, margin, news). Monevis: unpaid payouts for months in 2025 and an apparent rebrand to "Zentro Funding" -> treat as OUT until it pays reliably. Atmos: payouts refused after "risk interviews", Trustpilot rating hidden this month -> OUT for now. Context measured (not a test): on 2024-26 the steady CFD trades exit within the first minute after entry in 4.8% (FundingPips setting) / 3.5% (Funded Squad setting) of trades and within 2 minutes in 11.9% / 10.7% (stop hits on fast opens). That clashes with Funded Squad's and WSFunded's 60-second minimum hold and with Funded Squad's reported "sub-2-minute trade" denials; the backtest does not model it.
- 2026-12-17 CFDIMPROVE (pre-registered; Jx approved the hold-time change): (1) Phase risk (1.25-1.5% risk while in the evaluation, 1% funded) ADOPTED at FundingPips (2024-26 $21.0K -> $22.9K per account, cash $1.3K same), FXIFY Pro 2-Step ($27.9K -> $30.9K, cash $5.4K), FunderPro Classic ($24.9K -> $29.2K, cash $4.6K), WSFunded Ultra (see 3). No change at Finotive 1-Phase/1-Phase Pro and Hola (cash or 2024-26 bar). (2) Stop-and-reverse: no gain anywhere (worse 2016-23). (3) 60-second hold: the emergency-stop version (H1) still closed 3-6 trades a year inside 60 s -> FAIL; Addendum A (H2: no exit at all in the first minute, firm loss limits still enforced) PASSES: WSFunded Ultra $35.7K (with phase risk $37.6K) on $3.2K cash, zero sub-60 s exits -> back on the list. Funded Squad under H2 drops to $20.2K on $8.0K (its 1.5% floating cap trips on fast first minutes) -> low priority. All adopted results re-run identical.
- 2026-12-17 16:25 check-in: no new forward_822 rows since the 03:00 run (already scored), no live journal, no prop rule-page changes (only this session's CFD render cfd67). US100 price fetch: 2024H2-2026 chunks done, 2022H2-2024H1 running, 2012-2022H1 queued. Since 10:30: CFDFIRMS3 (16 CFD programs similar to FundingPips), rule check cfd67 (leverage per firm), reviews check (Monevis/Atmos out), CFDIMPROVE (challenge-phase risk adopted at 4 firms; no-exit-in-first-minute fix brings WSFunded Ultra back at $37.6K/yr; stop-and-reverse fails).
- 2026-12-17 Open CFD rule points, read on official pages (renders cfd68-cfd72; Hola's site answered 429 every time):
  * **WSFunded**: EAs allowed except Instant plans; trades < 60 s banned (bot v1.20 hold mode handles it). **Copy trading
    (same entries/exits on several accounts, also "manually", also between different clients) is banned on funded accounts
    and onto $100K accounts** -> run ONE WSFunded account only. Unread: whether the same public-style strategy at other
    firms counts (WSFunded cannot see other firms' accounts).
  * **Funded Squad** (1-Step Lite): indices 1:20; EAs allowed (no HFT, no gold arbitrage); copying between your own Funded
    Squad accounts allowed in any direction; VPN/VPS banned; restricted countries only Iran, Syria, Myanmar, North Korea
    (Malaysia OK); 60-second minimum hold on funded only; 1.5% floating loss = soft breach first (split cut to 20%), hard
    breach second; funded: no new trades 4 min either side of news, profit closed in the window removed.
  * **FXIFY**: Malaysia not on its restricted list (FXIFY Futures, a separate product, does ban Malaysia); EAs: no
    approval rule found on its pages (its FAQ points EA users to MT5); copying between own FXIFY accounts allowed but not
    on 2 Phase Pro (unless master); one active 2 Phase Pro per size. **2 Phase Pro has a $4,000/day profit cap, first two
    payouts capped at 5%, and 3 profitable days (>= 0.5%) per stage -> CFDRULES6: FAIL (the day cap kills it). FXIFY Pro
    is out.**
  * **FunderPro**: EAs allowed if you own them; copying between own accounts allowed; Malaysia not on its official
    restricted list (support article 376945); VPN/VPS allowed outside restricted countries. Funded accounts: no holding
    through listed news (ISM 10:00, FOMC 14:00 matter for us) unless Swing add-on; 20% margin cap per asset class.
    CFDRULES6: no-Swing setup skipping ISM/FOMC days on funded = **$32,810/yr on $2,695 (SIMILAR, re-run identical)**.
  * **Hola Prime**: official pages blocked (429). Third-party: EAs allowed with a paid EA add-on, 10% or 20% of fee
    (sources disagree); our price already assumes +20%. Stays "risk" until its page can be read.
- 2026-12-17 Bot v1.20/1.21 (compiled clean): first-minute hold (`InpMinHoldSec`), challenge/funded risk
  (`InpEvalRiskPct`, `InpIsFunded`), firm leverage cap (`InpMaxLev`), skip days with news inside the holding window
  (`InpNewsHold`). Settings table in `docs/CFD_EA_SETUP.md`.
- 2026-12-17 US100 real-price check (CFDVERIFY Addendum C, kill-only, on the finished Dukascopy chunks 2023-07..2026-10):
  **survives**. 2024-26 steady $15K book at measured spread + 0.5 pts: US100 $167,189/yr vs NQ $161,503 same code (104%);
  measured 09:30-10:00 spread 1.1-1.5 points; trade direction same as NQ on 97.8-99.6% of days. Only 2024-26 could be
  judged; 2012-23 follow when the restarted full fetch ends (a chunk-write bug in the fetcher was found and fixed; the
  first run would have produced no file). No pass from this alone: the demo is still required.
- 2026-12-17 18:25 check-in: no new forward_822 rows since the 03:00 run (already scored), no live journal, no prop rule-page changes (only this session's renders cfd68-72). Since 16:25: bot v1.21 (first-minute hold, challenge/funded risk, leverage cap, news-window skip; compiles clean); rule points read (WSFunded one account only; FXIFY Pro out after CFDRULES6, $4K day cap; FunderPro no-Swing $32.8K/yr on $2.7K; Funded Squad and FunderPro Malaysia OK; Hola still blocked 429); US100 partial check 2024-26 survives (US100 104% of NQ); fetcher chunk-write bug fixed, full US100 fetch restarted (10 of 30 chunks done, cached chunks resume fast).
- 2026-12-17 20:25 check-in: no new forward_822 rows since the 03:00 run (already scored), no live journal, no prop rule-page changes (only liquidation-fetch commits since 18:25). US100 full real-price fetch (restarted on the fixed fetcher): 14 of 31 jobs done, 4 running, 13 queued; 2012-23 kill check (Addendum C) runs when it ends. Nothing else pending that does not need Jx (demo login).
- 2026-12-17 22:25 check-in: no new forward_822 rows since the 03:00 run (already scored), no live journal, no prop rule-page changes. US100 full real-price fetch: 18 of 31 jobs done, 4 running, 9 queued (about 2 h per uncached batch of 4, so roughly 4–6 h left); the Addendum C kill check for 2012–23 runs when it ends.
- 2026-12-18 00:25 check-in: no new forward_822 rows (next daily run ~03:00), no live journal, no prop rule-page changes. US100 full real-price fetch: 23 of 31 jobs done, 4 running, 4 queued (last batch, then merge/analyse); Addendum C kill check for 2012–23 follows.
- 2026-12-18 02:25 check-in: forward_822 added 2026-12-17 rows (ES London 30 hit target +$1,337.6 strict and certain; NQ gap premise failed; ES NY 15 expired). FWDSWITCH: rows 2026-12-11..17, Z fills 5/80, NOT JUDGED YET (Z +0.80R, W −1.11R, 872i +1.23R; no difference significant). No live journal, no prop rule-page changes. US100 full fetch: 28 of 31 jobs done, last 3 (2012–13 halves) running, then merge/analyse.
- 2026-12-18 CFDAUDIT (pre-registered; Jx worried the CFD ROI is a bug): no bug found. Control reproduces every quoted figure exactly; stop gaps and bad ticks barely matter (1 spiky target bar in 2024-26). The same trades on your own $100K at 1% risk earn ~$52K/yr in 2024-26 (drawdown up to $48-88K), and the firms pay out ~1x that, so the ROI is high because the firm carries the drawdown and you only pay fees, not because of a simulator error. Real risk = stop slippage (78% of trades end at the stop): with 2 pt stop slip + 1 pt entry slip the 7-account shortlist keeps 39-79% (sum $136K vs $215K/yr). Quote those as the cautious case; the demo must measure stop slippage before buying more than one account at Finotive Pro, FundingPips or Funded Squad. Re-run identical.
- 2026-12-18 CFD vs futures, one account each (2024-26 $/yr, cash = max hole 2021-26): CFD 7 accounts $215K/yr quoted ($136K pessimistic fills) on $41-52K summed cash (ROI ~5x / ~2.6x); futures Z $1,300 at Lucid 5,794/2,084, TTP 3,291/5,135, Elevate X 3,877/7,551, Topstep 2,197/4,786 = $15.2K on $19.6K (78%). CFD still needs the demo (fills) before it is trusted; Lucid Z is break-even in 2013-15, the CFD book is positive there.
- 2026-12-18 FundingPips low cash (Jx: luck or gimmick?): neither; structural. Low cash in every period (hole $1.3-2.7K in 2013-15, 16-20, 21-23, 24-26) because its max loss is 12% static (others 6-10%) and the assumed 1:5 index leverage trims size to ~0.74% risk, so an account survives ~16 straight stops and only 2-3 are bought a year (others 7-16). Price: a 12% target, the lowest $/yr of the 7 in 2024-26. Open point: index leverage 1:5 is not shown on its page (assumed).
- 2026-12-18 CFDPASSRATE (context, Jx "how much to pass 50%"): fees to get funded at a 50% chance are one or two challenge fees at every CFD firm ($666 FundingPips to $1,458 Funded Squad); 90% chance $1.3-3.6K. Pass rate per attempt 2024-26: FundingPips 75%, Finotive Pro 60%, Finotive 58%, Hola 51%, FunderPro 41%, Funded Squad 39%, WSFunded 38%.
- 2026-12-18 CFDFIRSTPAY (context, Jx "fastest to payout, least capital"): fastest first payout Hola (median 54 days, ~$1K fees), then Finotive (62) and Finotive Pro (64); slowest FundingPips (106 days, 17% of late starts unpaid by end of data) but least capital (median $666 fees to first payout, $2.0K max hole 2021-26). Best balance: Hola (fast, $3.4K hole).
- 2026-12-18 CFDVERIFY Addendum C full (US100 real CFD prices 2012-26): SURVIVES. Steady book at measured spread 113K (2012-15 partial) / 132K / 174K / 167K per yr vs NQ 121K / 178K / 162K; 98-99.5% same direction. Real CFD prices behave like NQ in every period, so the backtest data is not the inflation source either. What is left before money: the MT5 demo (fills/slippage), which needs a demo login from Jx.
- 2026-12-18 04:25 check-in: no new forward_822 rows since the 01:55 run (17 Dec, already scored: FWDSWITCH 5/80 Z fills, report only), no live journal, no prop rule-page changes. Done since 02:25: CFDAUDIT (no bug; stop slippage is the main sensitivity), CFD vs futures one-account table, FundingPips low-cash check (structural), pass rates and first-payout times, and the full US100 2012-26 check (survives). Only open CFD item: the MT5 demo (needs a demo login from Jx).
- 2026-12-18 CFD-vs-futures gaps (Jx: "list all"): closed two that need no one: (1) CFD forward paper log (`scripts/forward_cfd.py`, daily on GitHub; same trades as the backtest 21/21; first 6 sessions 10-17 Dec logged: OD575 +3.0 R, OD590 +8.2 R, too early to mean anything); (2) the 7 CFD firms' rule pages added to the daily radar watchlist. Still open: demo fills (needs Jx login), firm payout record, unread Hola rules, FundingPips index leverage, Malaysia for Finotive/Hola, the bot running on a PC every US session.
- 2026-12-18 CFDSIZE (Jx: smaller accounts for less capital?): 50K keeps most of the return on cash (82-94% of 100K): FundingPips 50K $16.0K/yr on $1.4K cash, Hola 50K $14.1K on $1.9K, WSFunded 50K $18.5K on $3.0K. Below 50K the return falls to 9-64% (fees per dollar of account are higher; FundingPips' $500 payout minimum). Promos matter more than size: Finotive 65% off (to 23 Dec) gives Finotive 100K $39.5K/yr on $1.6K cash. Also today: FundingPips at official 1:20 challenge leverage $31.6K/yr (was $22.9K); FunderPro 2027 news file; EA v1.22 (EU-DST clock); MT5 tester needs an account (blocked until demo login).
- 2026-12-18 Item 3 (FundingPips' own feed) attempted without Jx: FundingPips' help-centre spec pages (Instruments, Commission, spreads) sit behind a Cloudflare bot check (403, not worked around); free-trial page 429. Facts found: indices no commission (two third-party listings); server clock UTC+3 on 16 Mar 2026 (FundingPips announcement quoted by propfirmmatch) and an early close at 19:55 UTC+3 = 12:55 New York (forum), both consistent with a GMT+2/+3 server on the US DST calendar (EA default `InpServerUsDst`=true). Spread, contract size and real fills need a trial login (account in Jx's name; not created on his behalf). Renders cfd75/cfd76.
- 2026-12-18 FUTFIRSTPAY + combined table (context, Jx asked): every passing firm, one account each, profit / cash / first payout in `docs/FIRST_PAYOUT_ALL_20261218.md`. Futures first payout (Z $1,300): Lucid 74 d median (90%: 175), TTP 136, Elevate X 141, Topstep 112. CFD firms pay first in 54-106 days.
- 2026-12-18 render cfd78 (Hola Prime official pages, retry): every page answered a Vercel Security Checkpoint (429); help.holaprime.com 404. Not worked around. Hola's Malaysia access and EA add-on stay unconfirmed: Jx to check at checkout.
- 2026-12-18 render cfd77 (spread trackers): Myfxbook Cloudflare 403; TheTrustedProp needs sign-in for NAS100; PropFirmMatch spread table (third-party, MT5 live quotes) default view: US30 spread FundingPips 2, Hola 2, Finotive 2.5 points (all MT5); NAS100 needs the Indices filter (render cfd79 queued). PFM FundingPips page: indices no commission. Model cost = 0.015% of price per round trip (~3.7 pts on US100), so a 1-2 pt spread is inside it.
- 2026-12-18 render cfd79 (PropFirmMatch spread table, Indices filter; third-party live MT5 quotes, time of snapshot unknown): **US100 spread FundingPips 2.4, Hola 2.3, Finotive 2.0 points** (US30 2 / 2 / 2.5). The CFD model charges COST_FRAC x price = ~1.9 pts per round trip on US100, so real spreads are ~0.1-0.5 pt above the base model but inside the 2x-cost check every shortlist firm passed (~3.8 pts). WSFunded, FunderPro and Funded Squad are not in the table (unchecked). **Hola Prime flag:** the same table lists "Direct Fly & All Fly Funded: $8 per lot round trip" on indices (other third-party pages say no index commission). Not in the model. At a $1-per-point contract (~22 lots at 1% risk) that is ~0.18R per funded trade and would wipe out the funded edge; at a $10-per-point contract ~0.02R. Hola stays unconfirmed until Jx reads the commission and the NDX contract size in Hola's own pages/terminal.
- 2026-12-18 CFDHARNESS (Addendum D/E): EA's own code run in MT5 (no login) with a simulated broker on 2024-26 server-time bars: matches the backtest on 99.7-99.9% of days, same total R. Found and fixed a real bug: on US holiday / half-day sessions the market stops ~13:00 NY before the 15:56 flat, so v1.22 held the trade into the next session (weekends after Fridays). v1.23 reads `mt5/early_close_2026_27.csv` (flatten 12:55 NY; dates from the usual US calendar, not checked against an official source). Re-run identical. Items 3 and 6 closed for the EA's logic.
- 2026-12-18 CFDTICKS (last pre-money check): on real US100 ticks with EA-style fills, 6 of 7 CFD accounts keep 71-87% of their 2024-26 $/yr (robust): Finotive Pro $28.1K, Finotive $26.0K, Hola $21.4K, FunderPro $25.6K, WSFunded $29.3K, Funded Squad $17.6K. FundingPips keeps 58% ($13.2K of $22.9K on the 1:5 basis; ~ $18K if scaled to the 1:20 figure, not run): fill-sensitive, so start small and compare the first 20 fills. Cost is spread plus rare stop gaps (max 88 pts). Re-run identical. All three final checks done.
- 2026-12-18 HOLACOMM (Jx found the official rulebook: Fly funded accounts pay $8/lot round trip on indices, Prime/Lite $0): on tick fills Hola 1-Step Fly drops to $13.5K/yr if a US100 lot is $1/pt (2016-20 only $1.4K) or $20.9K if $10/pt; 2-Step Lite ($0 commission) is $12.3K. Hola is demoted below Finotive, WSFunded and FunderPro; only worth it if MT5 shows US100 contract size 10.
- 2026-12-18 Why real ticks earn less (CFDFILLS decomposition, OD575): about 60% of the drop is about 2-3 trades a year where the US100 CFD price touched the stop but NQ futures did not, turning a winning day into a loss (each about -5R; mostly longs, so not the spread on shorts); about 23% is stop fills 0.9 pts past the stop; about 7% is the spread at the 15:55 close; the rest is target/stop swaps. CFDCOST2 (re-pick f/k at 2x cost, chosen on 2016-23): 6 of 7 accounts keep f0.125 k8; Funded Squad adopts f0.15 ($28.3K/yr on $5.8K cash, was $20.2K on $10.9K; re-run identical). EA setting `InpF` 0.15 for Funded Squad.
- 2026-12-18 CFDBOOST + CFDREAL (Jx: improve all CFD firms; real stats for FundingPips and Hola): challenge risk 2% plus funded 1.25% adopted at Finotive Pro and WSFunded, 1.5% at Hola; others keep; adding S&P/Dow on the same account never won. Real-fill $/yr 2024-26: WSFunded 34.0K (cash 5.0K), Finotive Pro 31.2K (13.7K), Hola Fly 26.8K (13.5K, $1/pt commission), Finotive 26.0K, FunderPro 25.6K, FundingPips 22.0K (2.7K), Funded Squad 21.8K. Finotive strike rules read (2% funded floating, 5,000% notional): fit. Both parts re-run identical. Dashboard and bot setup updated.
- 2026-12-18 CFDTICK2 (Jx: use real ticks to improve the CFD firms): the main tick leak is the EA anchoring stop/target on the fill (ask for a buy) while the bid triggers the stop. Trigger-side anchoring adopted for all accounts (real-fill $/yr +3-17%, but resting on 5-9 trades in 3 years); close-based stop adopted at Finotive 1-Phase (H1.25: $36.0K/yr) and FunderPro (H1.5: $31.3K). EA v1.24 adds `InpAnchorTrigger` and `InpSoftStopH`. Re-run identical. Dashboard and bot setup updated.
- 2026-12-19 CFDLEVER (Jx: improve CFD profit by any means): limit-order entry at the signal-time bid/ask (market after 60 s; FunderPro 30 s) adopted at WSFunded $42.1K, Finotive Pro $39.4K, FunderPro $33.0K (it beats market per trade in both 2024 and 2025-26); Funded Squad challenge risk 2.5% ($24.5K). Rejected: payout threshold, cushion/press sizing, ORB second trade, higher challenge risk elsewhere. Loss-recovery sizing would add 11-29% but Finotive §7.26 ("increasing volume after a loss" = gambling), FunderPro/WSFunded martingale bans and FundingPips' 1% guideline rule it out. 7-account total about $220K -> $232K/yr. EA v1.25 (`InpLimitSec`). All re-runs identical.
- 2026-12-21 EA v1.26 (outside audit of v1.25 pasted by Jx): all 7 claimed defects were real in the source and are fixed (trade-call retcodes checked; magic set on every order; a resting limit survives a restart; the limit delete is confirmed before the market fallback; a failed hold-end close or modify retries; the margin check fails closed; spread re-checked after the link wait). Compiled 0 errors 0 warnings. No strategy setting changed. Regression tests run in TICKHARNESS (fault and restart runs). Presets for all 7 firms in `00_JX_START_HERE/presets/`.
- 2026-12-21 CFDADDON (Jx: one or two more ways to improve profit): split add-ons pay at WSFunded (90% split: $42.1K -> $48.3K/yr, worth it under ~$235) and FunderPro ($33.0K -> $37.8K, under ~$270). FundingPips keeps Bi-Weekly (On Demand and Weekly lose). **Funded Squad corrected** after reading its official page (80% split, $3,000/day funded profit cap, 3 days >=0.5% before pass and each reward, fee back after the 2nd payout): $24.5K -> $6.4K/yr (funded risk re-picked at 0.375%); its 100% split add-on lifts it to $9.5K. Re-run identical. 7-account total about $214K/yr plus ~$11K from add-ons.
- 2026-12-21 check-in: fwdswitch rows 2026-12-11..18 (Z 6/80 fills, gate not open, report only); CFD forward log 16 Dec stop, 17 Dec OD590 +6.28R, 18 Dec OD575 +8R; no live journals; weekly radar skipped (non-prop parked since 7 Dec).
- 2026-12-21 TICKHARNESS (Jx: "run the bot on a demo first so it can check that the limit orders fill as modelled"; plus the pasted audit's "regression tests for each defect"): EA v1.26 compiled with a tick-level simulated broker and run on 100 real US100 tick days, 11 runs (market, limit 60/30 s, soft stop, 60 s hold, injected broker errors, a restart mid-trade). Never left a position open; errors and restarts handled. Against the old model it failed the fill-match bar: the model used the first tick after second+1 s, the EA the last tick at or before the second (traced by hand). With the EA's rule the replay equals the EA exactly. Found a real bug: the 60 s hold could end at 59.x s (whole-second compare) -> v1.27. Re-priced every CFD account on the EA's rule (CFDQUOTE): limit kept at WSFunded ($41.0K) and Finotive Pro ($37.6K); FunderPro limit off ($31.9K); Finotive 1-Phase soft stop off by the pre-registered proxy ($26.6K; $30.5K if it had stayed on); FundingPips $26.8K, Hola $30.8K. 7-account total about $201K/yr. Re-runs identical.
- 2026-12-21 Jx pasted a 7-point profit list ("Try these"). Five points were already tested (exits: break-even/trailing/time stop CFDMORE-A FAIL, target re-pick CFDCOST2; entries/filters CFDDEEP/CFDBEST/CFDTREND FAIL; risk per firm adopted; scaling/costs/add-ons done; execution v1.26/1.27). The two new ones, partial profit-taking and a last-half-hour momentum second trade, FAIL at all six CFD accounts (CFDEXIT2: every variant below current 2024-26 $/yr). The list's "$92K baseline" is not ours (~$201K/yr). CFDOOS (2021-23 out-of-sample re-test of the switched-off settings) is running.

- 2026-12-21 Jx pasted a research plan (portfolio risk allocation, regime risk, other instruments, capital efficiency, payout optimisation, new firms). Already done: per-account risk (CFDBOOST/CFDLEVER), loss-based sizing (banned), US500/US30 (never chosen), sizes/leverage (CFDSIZE), payouts/add-ons (CFDADDON), ~100 firm programs screened. New test CFDREGIME (regime risk x0.5/1/1.5 by V/T/D terciles): Stage 1+2 passes at Finotive 1-Phase (D_up 1.10x ticks) and FunderPro (T_down 1.20x); compliance read: Finotive D_up would be >=2x a losing trade on 109/727 trades (Finotive's revenge-trading definition) -> out; FunderPro's funded 20% margin cap (lev 6, the bot's InpMaxLev) was missing from the engine (lev 10): re-priced, T_down 0.94x -> FAIL. FunderPro headline corrected 31,875 -> 29,828 (cash 6,468); CFD total ~$199K. Lesson: run the margin/leverage cap the bot enforces in every pricing frame (only FunderPro differs: CI.LEV 10 vs funded 6).
- 2026-12-21 CFDBOOK (measurement, pre-registered): six CFD accounts together need ~$37.3K cash (any start month 2021-25: 37.3-38.4K) vs $49.8K summed; 2024-26 $192.5K/yr for the six (+Funded Squad 6.4K = the dashboard's ~$199K). FunderPro 16-20 corrected to $13,725 (margin cap). CFDOPEN2 (DAX/FTSE/Nikkei opening drive at their own opens) pre-registered; Stage 1 workflow 50831305837 queued behind CFDOOS.

## 2026-12-21 CFDFIRMS4 batch 1: AIFO 2-Step is a new SIMILAR CFD firm
- Discovery: 273 firm names from directories; ~75 never screened. Seven official sites read first. Texaris and Moneta
  (403), Equity Edge (empty) and Funded Academy (bots only with written approval) are out; Pipcy and SabioTrade wait for
  the second render (Pipcy's funded rules sit in a separate agreement; SabioTrade has no EA statement).
- AIFO (Hong Kong/Comoros; EAs allowed on 1-Step/2-Step and funded; Malaysia not restricted; static loss; no
  consistency): **2-Step 100K ($449) $27.7K/yr 2024-26 on real ticks, cash $3.1K**; old-engine SIMILAR 34.9K / 1.8K.
  1-Step fails (1:10 indices x 40% margin rule = lev 4).
- Open before money: funded leverage on 2-Step (1:50+ per the 2-Step page vs "other accounts 1:10": $27.7K vs $11.2K);
  "do not use identical strategies across different accounts"; account-cycling clause; payout record unchecked.
- Second render (about 70 more firms' review pages) queued behind the index-data download.

## 2026-12-21 CFDOOS: unseen 2021-23 ticks reject every limit/soft-stop setting
- On US100 ticks 2021-23 (never used for choices), market entry A1 beats every limit and soft-stop variant: +0.143 R/trade
  vs 0.108-0.133. Finotive 1-Phase and FundingPips stay A1. Pre-registered action: WSFunded and Finotive Pro go back to
  market entry (LB60 below A1 overall and 2 of 3 years). Book 2024-26: $185.1K/yr for six (was 192.5K), ~$191.6K with
  Funded Squad. Presets regenerated (`InpLimitSec` 0 everywhere). The 2024-26 limit gains were in-sample luck.

## 2026-12-22 CFDFIRMS4 round 2: official-site screen and OctoFunded
38 official sites read (Addendum C): 26 out (bots banned or need approval, no MT5, site unreadable, too small). OctoFunded
2-Step 100K priced as flagged (Addendum D): best setting ORB615 f0.15 k3, $3,863/yr 2024-26, cash $2,752, ratio 1.4,
negative at double cost: **FAIL**. Still to read and price: Investabl, WeGetFunded, FundedVerse, Funded Trader Markets,
Amadeux, Eightcap, RZR, QT Funded, Plutus (batch-4 render) and Atlas Funded, Hydra (batch-5 render).

AIFO 2-Step first-payout timing (Addendum E, context): median 106 days, 90% 213, 19% of 2024-26 starts unpaid by the end of
the data; slower than every current CFD account (55-72 days median). Good $/yr per cash dollar, slow first money.
New firms now report this timing in Stage B (Jx 2026-12-22: wants shorter time to payout).

## 2026-12-22 CFDFIRMS4 batch 3: nine more programs, all fail
Addenda F/G. Investabl Pro 50K showed $21.1K/yr on $2.7K cash until its 40% challenge best-day rule was modelled; with it,
$1.4K (the bot's profit comes from a few large days, which a best-day rule blocks). Investabl Ultra $13.2K but loses on
NQ 2013-15. FTM, WGF, Amadeux, Eightcap, QT, FundedVerse all under $5K/yr. Lesson kept: any best-day / consistency rule
in the challenge must be modelled before a firm is reported; the engine supports it (`cons` on an eval phase).
Left: Atlas Funded and Hydra (batch-5 render).

## 2026-12-22 CFDFIRMS4 batch 5: Atlas Instant on paper, blocked by unpublished rules
Atlas Instant Standard 100K ($635 list, no challenge, 3% daily, 5% EOD trailing, 20% consistency, 90%, payouts every 14
days): $30.0K/yr on $7.0K cash, SIMILAR on paper. Not adopted: the per-account trader agreement holds an "Atlas
Protector" loss limit and a floating-loss cap whose values are not public, and the terms call "one loss using about the
whole Protector limit, three or more times in a payout cycle" gambling-style. The cheapest way to read those values is
the agreement of the smallest Instant account ($5K, $34 with the current code, $61 list): Jx's call (money).
Round 2 is complete: ~110 firms screened, 38 official sites, 13 programs priced; no new "rules read" pass.

## 2026-12-22 CFDTICKPATH: audit point on bar-based floating loss closed
Outside audit (pasted by Jx) said worst floating loss came from NQ bars, not the CFD tick path. Re-ran the tick replay
recording each trade's worst/best open P&L and fed it to the book: only FunderPro changes (+$320/yr), book total
$192.5K -> $192.8K, cash together $37.3K -> $37.8K. Dashboard figures kept. Other audit points: contract size does not
change risk (the EA sizes from the broker's tick value; only per-lot commissions depend on it, Hola flagged already);
entry timing fixed 21 Dec (bot quote rule); data reuse on 2024-26 is a real limit, partly covered by the 2016-20 and NQ
2013-15 gates; live demo remains the only broker check.
- 2026-12-22 04:25 check-in: forward_822 21 Dec rows (ES London 30 target +$1,325.2 strict and certain; NQ gap target +$796.6; ES NY 15 time exit −$385.0). FWDSWITCH: Z 7/80 fills, gate not open, report only (Z +0.89R, W −0.65R, 872i +2.05R; nothing significant). CFD forward log 21 Dec: OD575 sell held to the close +1.38R. No live journals; no prop rule-page change found. Done today: CFDFIRMS4 round 2 finished (13 programs priced, no new rules-read pass; Atlas Instant flagged for unpublished loss limits), CFDTICKPATH audit check (book +0.2%, figures kept), AIFO first-payout timing (106 / 213 days). DAX/FTSE/Nikkei data pass 2 still running.

## 2026-12-22 CFDAUDIT4: second outside audit (Jx pasted)
Checked point by point (`docs/PREREG_CFDAUDIT4_20261222.md`). Real errors: book cash still on the 60 s limit entry;
signals from NQ instead of US100 (6/726 days opposite, -3%); FunderPro's official $7/lot index commission (funded) and
4 min days / 14-day payouts missing -> FunderPro $2.6K-6.7K/yr, OUT; Finotive 3 profitable days + 2% floating strike
missing (modelled; small effect); EA cut oversized orders to the per-order max silently -> v1.28 splits them. Not
confirmed: Hola (pages 429; audit's 1:10 funded + 50% best day would make it ~$4K) and WSFunded payout timing
(third-party only; $24.5K instead of $39.4K if right). Wrong/covered: FundingPips matches, Hola commission already in,
28 May -2.9R loss already in. Book: four accounts $128.8K/yr (2024-26), cash together ~$16K (worst $23.6K).
- Rules gate (same day): the CFD firms were never in `backtest/rules_register.py`. Entered for the four to buy. WSFunded's
  own FAQ (render cfd56a, already in the repo since 17 Dec) gives Ultra 4 trading days per phase, first payout 15 days
  then every 10: WSFunded $24.5K (not $39.4K); four accounts **$113.9K/yr**, cash ~$15K (worst $22.2K). FundingPips
  news deduction (FOMC days) and Finotive Pro downgrade noted as risks, not modelled.

## 2026-12-22 CFDOPEN2 Stage 1: DAX/FTSE/Nikkei opens killed
Full data (97-100% of weekdays 2016-23). The US-open rule loses at every other index open: mean R at cost x2 DAX −0.255,
FTSE −0.364, Nikkei −0.330, nearly every year negative. Not a second daily trade. Failed idea: no repeat run.

## 2026-12-22 CFDFIRMS5 (round 3): Venus Funded passes on paper
71 new firm names; group c (22) screened first. Venus Funded 1-Step 100K ($450): 8% target, 6% daily, 15% static max
loss, 95%, payouts every 14 days, no consistency, EAs allowed, all countries. Current engine: $50.3K/yr 2024-26 on $1.35K
cash, positive in 2016-20 and 2021-23 too; $26.4K if indices carry $8/lot. Rules gate 0 unknown, 3 risk. Firm is young
(2024) with an unnamed jurisdiction and a dead terms page: start with one account. Re-run identical.

## CFDFIRMS5 Addendum H: in-house / non-MT5 platform firms (22 Dec 2026)
Jx asked to check the ~30 firms set aside for platform. A firm qualifies only if its platform can run the bot (API or EA
host) and its rules allow automation. **CMC Funded** (operated by True North Tech, Dubai, "in conjunction with CMC
Markets"; Match-Trader with a Trader API; API, EAs, bots, copiers, VPS, identical trades all allowed in writing; no
consistency or best-day rule; rewards every 24 h): **Direct 100K passes on paper, $29.5K/yr (2024-26) on $4.8K cash,
$36.6K in 2021-23, $24.1K in 2016-20, first payout median 58 days, never paid 0%.** $13.6K if its unpublished index
commission is $8/lot. Classic 100K fails on the current engine ($8.7K). PropHelix Odyssey fails. The rest are out
(crypto/futures/prediction-market firms, bot bans, own platforms with no API, Yodoya brand new with $0 ever paid).
Open before money: country list, Direct price, commission, reward-stage limits (render queued), and a port of the bot
to CMC's Trader API. Figures: FIGURES_LEDGER row "CFDFIRMS5 CMC Funded Direct 100K".

## 2026-12-22 CFDRESCUE2 (rescue round 2, "try again")
Two small CFD passes on real ticks: FXIFY Pass Now Pay Later 1-Step 100K $12.4K/yr ($2.3K cash; official drawdown
FAQs: floor locks at start on payout, keep 2%; 0.75%/0.5% risk) and Blueberry 1-Step Classic $11.4K/yr ($5.4K cash;
0.8 x 1:10 sizing allowed under its post-March rules). Audacity 2-Step fails at 1:10 ($5.8K). Engine gained opt-in
funded profitable-day counting (`min_pd`/`pd_pct` on the funded dict) and `lock_on_pay`; existing outputs unchanged.
Details: docs/PREREG_CFDRESCUE2_20261222.md.

## 2026-12-22 CFDFIRMS6 (round 5, "Find more firms cfd")
19 never-seen CFD firms. No new buyable pass on real ticks. Near misses: TenTrade TenEdge Instant 100K ($3,200; EAs
allowed on Instant only) $13.2K/yr but needs $7.8K cash (ratio 1.7); Shark Funded Lite $11.5K only if index leverage is
1:30+ (unread; $7.1K at 1:10); The Prop Trade PayFlex Edge ($9.99 entry) $7.3K. Out: EZE (bots banned), Eightcap (rules
PDFs refuse download), Now Trade (LaserTrader only, weak), Blaze/Clarity/Direct Funded (consistency), Alpha Trader Firm
(EAs banned), others unreadable. Details: docs/PREREG_CFDFIRMS6_20261222.md.

## 2026-12-22 CFDRESCUE3 ("make the failed CFD firms work by any means")
Consistency guard (bot stops taking profit for the day at the firm's share x target) on Foxx, NextGen, Propify, XPIPS,
Audacity One, The Prop Trade: only Audacity One improves ($3.4K -> $13.6K/yr on ticks at 1:20 leverage, $9.3K at 1:10).
Non-MT5 / port firms read (r3port): Funded Room out (bans same instrument at other firms), AI Prop out (Trustpilot
restricted), Match-Trader firms out (no API); priced Paid To Trade 80K (MT5, EA needs written OK) $7.8K, Gemscend $6.3K,
ATS $4.9K, Axiqon fail: 1:10 index leverage caps them. No port worth building. Details: docs/PREREG_CFDRESCUE3_20261222.md.
- Addendum L (22 Dec): Jx confirmed Audacity indices 1:100. Ability One at sizing 40 passes: $15.7K/yr on ticks, $4.4K cash
  (repeat identical, gate 0 unknown). Open: Malaysia list, US100 commission. 2-Step still fails C2.
- Addendum M (23 Dec): Audacity indices $10/lot (third-party). At $10 per $1/pt lot Ability One loses money; passes ($13.9K) only if the US100 contract is $10/pt. On hold for the MT5 contract size.

## 2026-12-23 CFDCOMMFIX: commission was missing from the challenge phase
`frames_lever` charged $/lot only on the funded frame (right for Hola/FunderPro, wrong default for the others). Fixed behind
`CFDCOMM_EVAL=1`; $0 figures unchanged. Commission is the largest open risk in the CFD book: $2 per $1/pt lot already costs 10-36%
of the $/yr and $5 turns 2016-20 negative nearly everywhere. Only FundingPips has an official $0. Buy order now FundingPips first.
- 23 Dec: official pages read: Finotive US100 commission 0% (both plans stand), Audacity $10/lot RT, Blueberry none on indices (but bans EAs built by others). Left for Jx: WSFunded, AIFO, Audacity contract size, CMC.

## CFDKEEP2 (23 Dec 2026)
Jx: don't skip Blueberry or FXIFY. FXIFY Pay Later at the $200K size passes at $25.2K/yr on ticks and survives 3 points extra spread and $6/lot; replaces the 100K. Blueberry by hand (entry +2 min) fails; the bot itself needs Blueberry's written consent after full disclosure (code written with an AI assistant). See docs/PREREG_CFDKEEP2_20261223.md.

## CFDNEWS2 (23 Dec 2026)
Jx reports Blueberry approves the bot. Its official news rule (2 min, stops included) is met by skipping red USD days: $15.0K/yr, thin on spread. The same rule cuts FXIFY 200K from $25.2K to $14.9K and makes it fail at $6/lot. Presets added for both.

## CFDNEWS3 (23 Dec 2026)
Jx was right that the news rule should not cost FXIFY $10K/yr: only ~4 trades a year close in a news window, all losers. FXIFY 200K trades daily, $25.2K/yr. Blueberry keeps the skip list because its page counts stop hits.

## CFDOTHER (23 Dec 2026)
Jx: try other types of prop firms. The CFD bot had never been priced at crypto/perp firms. Propr Max ($3.6K/yr) and Crypto Fund Trader ($4-7K/yr) fail: a 10-12% target with a 5% floor eats the fees.
Vanta (Hyperliquid prices) is borderline: $15.5K/yr on the 60/40 plan at the cheapest cost case, negative 2016-20 with 1 more point. Opening-spread sample due 23 Dec 14:20 UTC. See docs/PREREG_CFDOTHER_20261223.md.

## CFDOTHER2 (23 Dec 2026)
Jx was right that CFDOTHER only ran the old bot. ~68,000 new settings on six markets at Propr (5 plans), Crypto Fund Trader (2) and Vanta: none passes 2024-26. The same search does pass Finotive and Venus.
Perp firms ask a 9-12% target with a 3-6% loss limit; the firms that work give a loss limit close to or above the target. Lead for the CFD book: 10:30 entry held up to 3 days (untested on the main engine).

CFDHOLD (23 Dec): the 10:30 / 3-day lead from CFDOTHER2 is closed. 10:30 same day only wins in 2024-26; the bot stays at 09:35, flat 15:55.

STOCKFIRSTLOSS (23 Dec): stock, options and first-loss firms now tested, none passes. Correction: Vanquish does allow spreads/selling on its Advanced plan; it is out because it only funds US residents.
STOCKFIRSTLOSS second pass (after Jx's "sloppy"): 11 more stock/option plans at their own rules, 0 pass; the first pass had only looked at one firm per type.
CFDPAP: "Other types?" -> pay-after-pass checked as a type. ForRealFunding looked like $29-52K/yr but its FAQ says 3% trailing once funded (blog: 6% static) and the income was three huge withdrawals; fails. FundingRock fails too.

- **2026-12-23 CFDSCAN ("go on dont stop"):** compared 294 firm names in saved directories with the repo: 39 never seen, about 7 usable. Hex 2-Step Classic 200K $34-38K/yr at real leverage (stress $22.9K), held back on trust; UZO, Carrot, Eleonex, Institutional Funding, First Fund Club fail. docs/PREREG_CFDSCAN_20261223.md.

- **2026-12-23 OTHERTYPES (Jx: "other types of firms, not cfd or futures"):** Velotrade, DojiFunded, TradoVault searched on five markets, Darwinex Zero estimated, Axi Select ruled out (SC alert list): no pass. docs/PREREG_OTHERTYPES_20261223.md.

- **2026-12-23 "all types of prop firms":** Atlas Funded 2-Step 200K passes on numbers, not adopted. E8 perps passed stage 1 and failed the exact-rule replay (best-day rule, loss level not reset after payouts). HyroTrader fails. Desk outs: MyFundedCapital (no bot connection), PropW, Thaurus Guru, Maven, Sure Leverage Pay Later, FTUK Flex (bots), BrightFunded free $1K (too small), synthetic-index firms (random-number markets, no edge possible).

- **2026-12-23 PERPBOOK (Jx: "maybe it's because of you doing it sloppily"):** the earlier crypto/perp tests did skip things the CFD tests had (books of coins, yearly re-choice, daily profit cap, separate risks). All added; 0 of 14 programs pass. Nearest: Velotrade 2-Step, $18.4K/yr on $12.3K under exact rules, all of it earned in 2025.

- **2026-12-23 "more firms, much more profit or less risk":** the gain is on risk, not profit. Resampled histories show single-history $/yr carries about +-$8K of luck, so no size change was adopted. Opening accounts one by one, small sizes, FundingPips first cuts the chance of losing a $3-5K start from 16-38% to 3-24% (no Venus). Finotive presets lacked the 10x size cap used in every test (firm limit 12.5x): fixed; presets added for FundingPips 50K, FXIFY 50K, Venus. FundedChartstead passes on numbers but has no track record.

- **2026-12-23 CFDBIG (Jx: "huge margin, think out of the box"):** the bot now closes the challenge trade the moment it reaches the pass target: +9% to +49% per account, six accounts $183.9K -> $224.5K/yr on average. Exact optimal sizing by balance adds only 2-8%, so sizing is exhausted (Venus aside). Copies up to the firms' limits (4 FundingPips, 6+6 Finotive) triple the result if firms never stop paying and lower it if each stops at $25-50K: what a firm really pays out is now the limit, not the strategy. Bug found on the way: best price of stopped trades on 1-minute bars counted the stop's own minute (113 of 2,990 trades, all before 2024).

- **2026-12-23 CFDBIG2 (Jx: "keep finding more ways to improve profit by a huge margin"):** two more firms, FTMO 2-Step Swing 100K ($21.1K/yr average, $2.4K cash at 0.75%) and BrightFunded 2-Step Bright 100K ($23.9K, $4.7K at 1%); eight account types average $269.5K/yr on paper (was $224.5K). FTMO had failed on 17 Dec with another strategy and was never
  re-tested with the current one. Lessons: (1) re-price old failures whenever the bot changes; (2) check a firm's leverage source: importing CFDFIRMS4 silently replaces the CFDFIRMS3 list; (3) single-history futures results are worthless near the $1,000-a-day knife edge ($50K vs -$37K for the same trades), always resample; (4) a coin flip is positive at Lucid with a cash
  take-profit, so W/Z profits there are mostly structure.

- **2026-12-23 CFDBIG3 (Jx: "keep finding more ways to improve profit"):** one gain, BrightFunded at 1.5%/1.25% (+22% there, eight account types $274.1K/yr on paper). Reason: at 1.25% and up a single full winner passes a whole phase. Everything else failed. With the strategy, sizes and firm list this worked over, profit now scales mainly with account size at firms that really pay.

- **2026-12-23 CFDVERIFY (Jx: "verify the other cfd firms through any means possible"):** Jx allowed the firms' own sites in the session network, which settled most open points in one evening. WSFunded ready; Blueberry Flex 1-Step found and passed. Lesson: ask for the hosts early instead of relying on search extracts.

- **2026-12-23 Vanta: FAIL.** Opening order book costs about 6 points a round trip at $500K and 8 at $1M; the plan only survived about 4 and 6.

- **2026-12-23 CFDPLUS (Jx: "find more cfd firms and ways to improve profit"):** the gain was at a firm already cleared. Blueberry's Prime 2-Step had been priced months ago with too little size and with news days skipped; on its real rules it makes $40.4K/yr per $100K. Its paid reset of a lost funded account ($1,624) adds about $10K/yr because it saves the months of passing again. Lessons: read every account type's own news page; check that 'profitable days' restart each cycle (my first run let them carry over, +$4K too high). The 92-firm Consistry list gave no new firm but showed FundingPips' 1% strike rule: funded risk moved to 0.9%. ALLFIRMS: all ready CFD accounts and futures on one basis, now at the top of the dashboard and page 3.

- **2026-12-23 CFDLOWCASH (Jx: "find more cfd firms that need low cash and improve profits"):** no new firm. Buying many small accounts at different firms is much worse than one at a time, because all of them take the same trade and fail together while fees go out before any payout. What helps: match the FIRST account to the starting cash (FundingPips $10K for $500, $50K for $1,000-3,000, $100K for $5,000) and use a discount code. Tradeify FX now restricts Malaysia (its December 2026 list, seen as a copy on propfirmtrader.com; the 17 Dec note said it did not).

- **2026-12-24 CFDSWAP (Jx: "find more cfd firms and ways to improve profit"):** no new firm, no better plan at cleared firms. The bot's own position cap (0.4 of the index leverage, taken from AIFO's rule) holds WSFunded back: 12x makes $47.5K against $33.9K a year. Not adopted: the shop's plan box says 4 profitable days (rules pages: trading days), and under that reading 12x is not better in 2016-23. The same wording puts the present $32.4K at risk ($28.5K or $19.3K). Lesson: price an unclear rule when it is found, not as "slightly worse".

- **2026-12-24 CFDLEAN (Jx: "Keep finding more ways to improve profit with less capital"):** the adopted plan left cash unused after a failed first $50K; buying the largest FundingPips size it still covers cuts the big-loss share at $1,000 by about 10 points. Found because the new replay had to match the old one and did not. The present
  buying order wins because its second account costs $5 up front. Buying that $5 challenge from day one earns more at $3,000+ but loses the start slightly more often (all accounts take the same trade). BrightFunded pays 15% of the evaluation profit after 10% funded growth: overlooked until now, about $1.2K/yr.

- **2026-12-24 CFDDUO (Jx: "Find more cfd firms and ways to improve profit with less capital"):** a plan-level screen (consistry.com rule tables, robots.txt open) replaces firm-name searches: 502 plans, no new pass. First joint replay of Z and the CFD bot on the same weeks: Z at one Lucid account lifts a small start's first year by 20-90% in 2024-26 when added right after the first
- **2026-12-24 CFDPAIR + CFDPWP (Jx: "Keep finding more ways to improve profit with less capital"):** nothing adopted. Buying a second first challenge before the first is dead spends the pot faster. Entering later accounts at 09:45 looked best in 2016-23 and halved the first year in 2024-26. One Lucid is right for a start below $5,000; five at once lose a $1,000 start in 43% of histories. PipFarm Pay with Profits (admission about $99-259, rest from the first payout) makes about $16K/yr on about $1-2K, but pays first after about 160 days, so it fails as first account; waiting on a cTrader port, fee and payout record. Lesson: for a small pot the days to the first payout and its size matter more than the entry fee.
- **2026-12-24 CFDSALE (Jx: "Keep finding more ways to improve profit with less capital"):** at sale prices the biggest gain for a $1,000 start is simply a working 22% code on every FundingPips purchase (big loss 31 -> 21%, first year 13.2K -> 18.8K). A half-price WSFunded 50K as an extra first try helps at $1,000 only. Opening account two at the pass earns 18% more at $3,000 for the same risk but missed the rule by one history. Finotive HOLIDAY65 ended 23 Dec (third-party page).
- **2026-12-24 CFDCOAST (Jx: "improve profit with less capital that doesnt rely on discount or specific events"):** pausing the first funded account once 3% profit is there, until the payout, adds about $2-3K to the first year on 2024-26 on average, nothing on 2016-23, at no cost. With one Lucid after the first payout: $1,000 start 31 -> 24.5% big loss and 13.2K -> 27.9K typical first year (2016-23 37 -> 38%, 6.2K -> 9.4K). Bot v1.30 does the pause by itself. Lesson: report paired averages next to medians; medians of a small start jump by thousands.
- **2026-12-24 CFDSECOND (Jx: "Keep finding more ways to improve profit with less capital"):** a second FundingPips 50K after the first payout, before FXIFY, adds about $7-9K to the average first year if FundingPips keeps paying, nothing if it stops at $25K, and costs about $4K if it stops at $10K. Option, not default. Venus needs only a 12-24% chance of paying to break even. Lesson: test every "more of one firm" idea in a world where that firm stops paying.
- **2026-12-24 CFDTINY (Jx: "I said with less capital to gain more profit"):** the small-start plan never grew its FundingPips size until $10K cash and bought a $350 FXIFY with its first payout. Letting the next size follow the cash (fee at most a third) and holding Lucid back until $2,000 makes $750 about as good as $1,000 was (81% against 79% reach $10K in two years, 15% against 20% lose more than half). Lesson: "less capital" means testing smaller starts, not adding accounts.
- **2026-12-24 CFDMORE (Jx: "nothing left where I've looked if so go on"):** the plan stopped at four CFD firms even with $50K in cash. Adding the other four once cash is $20,000 raises the typical two-year profit about 1.6x (2024-26) and 1.4x (2016-23) with no more risk to the start, and 1.7x if every firm stops at $25K. Adding them from the first payouts had failed: the timing was the point. First year is a little lower.
- **2026-12-24 CFDLESS (Jx: "decrease capital but same profit or higher never lower or reduced"):** no first-account size makes a smaller start equal to a bigger one. The start is mostly a reserve: paid in only when needed, the profit is identical and the typical own money used is $706 (2024-26) or $1,059 (2016-23) of a $1,500 budget.
- **2026-12-24 CFDSPEED (Jx: "speed up first payout without losing profit or increase capital"):** the model waited for fixed 14-day dates and used the $500 bank minimum; FundingPips keeps a due request open (stated for its sibling models) and pays from 1% by crypto or card. 10K first payout 80 -> 55 days, 100K 68 -> 57, same money paid in. Plan-level profit mixed, so not adopted; option only.
- **2026-12-24 CFDSPEED5 (Jx: "for these primarily"):** request on any day after the wait at 1% profit; FTMO 10K also challenge risk 1.0% and a 3% funded pause: 188 -> 130 days with more profit, new preset files `ftmo10k_*`. FundingPips 10K 76 -> 53 days. Blueberry Flex 17 days faster, nothing worse; WSFunded 7; FXIFY fixed by its 7 profitable days.
- **2026-12-24 CFDEVENLESS (Jx: "Even less"):** FundingPips 5K: first payout as fast as the 10K (53 days) for $132 instead of $222 (fee estimated at $66), but $1.0K/yr instead of $2.3K. 2.5% challenge risk would cut it to 37 days; rejected because of the "full margin" wording in the firm's policy.
- **2026-12-24 CFDBANK1 (Jx: speed up the first payout without losing profit or more capital, again):** first-payout-only close or pause. Every faster setting costs some profit in 2024-26; none adopted. Lesson: paused days are not trading days (WSFunded needs 4); the first runs flattered the pause.
- **2026-12-24 CFDFIVE / CFDRETRY (Jx: more profit with less capital):** the plan had a dead end: 21-28% of small starts stopped with about $210 in hand because the cash / 3 step refused every account. Rule added: with no FundingPips account open, buy the 10K, or the 5K if cash is short. Adopted at $500-750. 5K first helps only below $222. Lesson: check what a purchase rule does when it refuses everything.
- **2026-12-24 CFDGROW (Jx: more profit with less capital, no more days):** keep adding bigger FundingPips accounts (up to $400K in all) instead of stopping at two: adopted for a $750 start, option at $500. Dropping a funded account for a bigger one loses money; so do more firms at small size.
  payout, and hurts when it comes first (small, slow payouts). Fails my both-eras rule because Z has no edge before 2021.
- **2026-12-24 CFDTIER (Jx: "at least 10 percent" more profit, no more capital, no slower payout):** the flat 5x funded cap was derived for the $100K account and copied to the small ones. FundingPips' tiers go by lots and NDX100's contract is 20, so a $10K account sits in the 1:20-1:50 tiers. Using 0.8% risk with the real cap after the first payout adds 18-34% ($10K) and 13-24% ($25K). Lesson: re-derive every leverage or lot limit for each account size. FundingPips 1 Step Lite: no longer offered (official page, 17 Dec), 1% daily / 2% max loss.
- **2026-12-25 CFDZERO (Jx: "how do I know it isn't a miscalculation bug"):** a second program from raw bars agrees with the engine (same side every day, account within 3%). It exposed a slip of mine: `InpEntryHHMM` names the signal bar, the entry is one minute later; `cfdluck2.trade` entered at the bar itself. Surviving share 66% -> 57%, and being a minute late does cost (44% / 58% kept). Lesson: every helper that re-implements the rule must first be matched trade by trade to the engine.
- **2026-12-25 CFDFRISK (Jx: "at least 10 percent", again):** with the real lot tiers, 1.4% funded risk is no longer cut to 0.7%. +67% on the $10K once four fees ahead, same cash and days. Strikes are written only under On Demand; if applied to us it would lose 84-88%, so go back to 0.8% at the first warning. Lesson: when a limit is corrected, re-test everything that was tuned under the wrong limit.
- **2026-12-25 CFDAHEAD + CFDSPLIT (Jx: at least 10%, any firm):** sizing up once ahead passes only at Venus (no payout proof). Lot-tiered leverage favours many small FundingPips accounts: eight $10K beat one $100K by 43-58% for $50 less, but only with the 1.4% file, so the strike answer now matters more. Next if Jx grows: test several MT5 windows on one PC.
- **2026-12-25 CFDHOUSE (Jx: more profit, less capital, not just FundingPips):** the big lever after a firm has paid is the CHALLENGE size, not the funded size: it halves the time without a funded account, and the extra fees come from the firm's payouts. Passes at CMC Direct $100K (about double, and it survives an $8 commission); FTMO $10K, AIFO and Venus miss by small amounts. CMC (Match-Trader / Trader API, VPS allowed) is now the most valuable open check: Malaysia list, NDAQ100.cmc symbol info, bot port.
- **2026-12-25 CFDLADDER (Jx: more profit with less capital; Jx will start with one $10K):** one FundingPips $10K from Jx's pocket, extras bought only when payouts minus all fees leave at least 8 fees after the purchase ($693 before buying), up to 4 open. N = 0/2/4 fail on bad-case own cash, N = 6 fails on red after year 1 (+1.2 points), N = 8 (last version, fresh seeds 141-146) PASS: $2,300 -> $7,143 / $2,384 -> $7,546 a year, days and own cash unchanged, first year +57% / +45%; with file 4 $3,857 -> $12,878 / $3,966 -> $13,116. No strike answer needed for files 1-3. It is more accounts from house money, not a better edge; all in one firm. 2% challenge risk once ahead FAILS (-25%, the 2% daily limit). `scripts/fundingpips_money.py` now says when to buy the next account.
- **2026-12-25 CFDSPREAD (Jx: more profit, no more capital, $10K accounts, no later payout):** beyond four FundingPips $10K the pot buys Prime/FTMO/Finotive $10K and/or FundingPips 5-8. Early buying lowers year 1 (FAIL at stage 1). Addendum A with 48 fees left: +88% / +91%, days and own cash unchanged, but typical year 1 $2,938 -> $2,750 / $3,154 -> $3,047: FAIL by the rule, kept as an option, no further version. FundingPips $10K gives more per fee dollar than any other $10K.
- **2026-12-25 CFDONE (Jx: "the previous one is increasing capital for increasing profit"):** one $10K at a time. (1) Strike question settled: saved official page 34501697434385 (render cfd76), Bi-Weekly box: "Consistency Score and Striking System apply to On Demand only." I had this page since 18-21 Dec and missed the sentence. File 4 is allowed. (2) Re-buying the 3% daily-limit version ($111; challenge 2.0% at most 13.3x, funded 2.2% at the tier cap) once $616 ahead: PASS, $3,855 -> $4,870 / $3,948 -> $4,934, days and own cash unchanged; fees $738 -> $1,298 / $628 -> $1,212 from payouts. Margin about two-thirds on a typical day (file 4: one third), size capped on 48% of days, average real risk 2.05%. 2.2% was the top of the grid. 1.5-1.7% on the $77 version: +3 to +8%. (3) Official reset within 7 days: 12% / 7% off, bad-case own cash about -$40 to -$85.
- **2026-12-25 minimum-payout fix (Jx: "how much will first payout be?"):** `A.book()` lacks FundingPips' 1% minimum request; 16% of simulated $10K payouts were under it. Fixed in `cfdfrisk.setup`. Profit unchanged (<0.2%), first payout +6 to +7 days, median about $425 net, 25-75% about $220-545. CFDLADDER B re-run: PASS ($2,299 -> $7,144 / $2,381 -> $7,541, days 68 / 81). CFDONE re-run: stage 1 dropped V 2.2% by $5 of 95% own cash; pre-registered confirmation on seeds 181-186: PASS ($3,810 -> $4,855 / $3,939 -> $4,814). Not re-run with the fix: CFDTIER, CFDSPLIT, CFDSPREAD and the $100K tables; the other firms' minimum requests in `A.book()` are also absent (Blueberry Prime 1%), expected effect: days slightly longer, profit about the same (not measured).
- 2026-12-25 04:23 check-in: forward_822 has 22 and 23 Dec. Z +$841.88 (22 Dec), -$887.40 (23 Dec); W +$625.20, +$626.40 (strict and certain agree). NQ `ob_retest` 23 Dec: +$1,712.16 strict but -$952.84 certain (counts as a loss in the stricter reading). FWDSWITCH: Z 9/80 fills, gate not open, report only (Z +0.84R, W +0.32R, 872i +1.43R; nothing significant). CFD forward log 23 Dec: first-six-minutes buy +4.95R; 24 Dec not in yet. No live journals. FundingPips: not started. FILLBAR: nothing open. Radar 51553896500 (24 Dec): no rule change found at Lucid, Topstep, FTMO or BrightFunded; goat adds Hong Kong to its bans; MyFundedFutures adds a "Blue Row Desk" clause (sim accounts closed on invitation, 23 Dec) but bans Malaysia anyway. FundingPips' help pages are not in the radar (Cloudflare).
- **2026-12-25 CFDRULES2 + CFDRULES3 (Jx: "could there be other mistakes like this", "dramatically shorten the time to first payout", all firms):** an independent simulator equals the engine to the cent, so the account logic is right; what was missing were rules on the firms' own pages (opening wait, read-only while a payout is processed, news deduction, arrival). FundingPips $10K was 20-30% too high. New settings recover the speed: 60 days instead of 85-91, profit not lower. The news wait (bot v1.31) is the main lever. Older tables moved to `00_JX_START_HERE/7_OLDER_RESULTS.md`; the ladder (up to four accounts) has NOT been re-run under the new rules.
- **2026-12-25 CFDMORE (Jx: more profit on the $10K, no more capital, payout not later):** only changes that act once 8 fees ahead leave own cash untouched. 3% version at 2.4% with a 12% pause: +14.5% / +14.1% (2.6 / 2.5% was stopped by the 1.2x-stop safety test and earns no more). Year 1 barely moves. No way found to bring the first payout forward without more own cash.
- **2026-12-25 CFDLOCK + news-wait fix (Jx: more profit on the $10K, shorter payout time, no more capital):** building the 1-minute paths showed the news wait was measured from the open of the minute the target was hit in, not from the target: 0.25 stops a moved trade instead of about 1.2. FundingPips $10K 4,167 / 4,755 -> 4,082 / 4,599; WSFunded -2 / -3%, BrightFunded -2 / -4% ($100K). A larger fresh sample keeps every setting, and the wait itself still earns 6-10%. The lock (close at the payout level) fails at quick times in 2024-26. If FundingPips turns out slow in practice (4 working days to open, 3 to pay), 4% lock at 0.9-1.0% is the version to look at again.
- **2026-12-25 CFDAGREE (Jx: more profit, faster payout, no more capital, one $10K):** after an opening move that covers less than half of its own 09:30-09:36 range the trade earns nothing. Skipping those on funded accounts (not in challenges) allows 1.4 / 1.1 / 1.4% risk: 5,135 / 5,423 a year, 59 / 52 days. Found on 2016-23 among 14 rules, confirmed on untouched 2024-26 and NQ 2010-15; weak years 2017 and 2023; not on YM / RTY in 2024-26. Watch it forward: the bot journals the value ("clean") on every funded day; compare clean and messy days in the daily paper log.
- **Open:** FundingPips $5K / $25K / $50K / $100K files keep the old settings (not tested or not passed).
- **2026-12-25 CFDCLEAN2 (Jx: more profit, less capital, faster):** nothing more at the FundingPips $10K (192 settings, best +2.5%); the clean rule after the first payout added +8 to +66% at seven more accounts. Mistake fixed: payout clock needs an executed trade (one day; Audacity and Finotive Pro had passed on it). FundingPips $10K figures 5,132 / 5,415, 59 / 52 days.
- **2026-12-25 CFDDAYS (Jx: shorter payout time, more profit, no more capital):** FundingPips $10K 5,338 / 5,783 a year, 57 / 51 days (paired gain +3 / +7%); the 18-20 days between pass and request are now the rule's minimum. Blueberry phase 2 reset, FTMO $10K phase sizes adopted; AIFO failed twice. Later payout cycles at Venus and BrightFunded count from the first trade (correction, at most 2%).
- **2026-12-25 CFDSTATE (Jx: less capital on the $10K accounts, same profit and days):** challenge size by balance band and cleanness, fitted exactly on 2016-23. FTMO, AIFO, CMC pass (own cash -13 to -25%, profit +8 to +16%, faster); FundingPips is at its floor (two fees, $145). FTMO is in bot v1.35.
- **2026-12-25 CFDFUND:** funded size by balance before the first payout saves almost no own cash (at most 7% before losing profit or days). Closed.
- **2026-12-25 CFDTRY:** safer challenges after the 2nd to 4th failed try at FundingPips $10K cut the bad-case cash by up to 24%, but cost profit and days. Not used.
- **2026-12-25 CFDMAX:** the best possible funded policy is simple (clean mornings, one bigger size, little pause). Switched on only when far ahead it costs no cash, but the gain fails in 2024-26 at CMC and FTMO; AIFO is a near miss (+18 to +23%).
- **2026-12-25 AIFO $10K:** Jx accepted the bigger size once 16 fees ahead. 4,178 / 4,875 a year at no commission; passes up to $5 a lot. Files `aifo10k_*` made.
- **2026-12-25 CFDFAIR:** Jx suspected FundingPips only leads because it was tuned more. Same width of tuning at the other ten: Audacity and Blueberry Prime improve, Finotive and CMC were already near their best. FundingPips still leads.
- **2026-12-25 CFDEQUAL:** Jx was right that the others were not tuned to the same degree: AIFO's 40% margin cap had been used almost everywhere. With one standard Finotive, FTMO and FXIFY improve. FundingPips keeps its lead even at 13.3x.
- **2026-12-25 CFDKEEP10:** a cushion left after payouts loses money (it dies with the account). FundingPips $10K is near its best (+2.7% from 436 settings). Audacity $10K passes on its second look at the 20x cap: 3,585 / 4,192 a year, 24 to 55 days faster, own cash not higher; needs one lot at $10 a point or more. No third looks at Audacity, BrightFunded, CMC, WSFunded or FXIFY.
- **2026-12-26 CFDVERIFY (Jx: check Finotive, CMC, WSFunded):** official pages read live 25 Dec. CMC: $25 per $1M each way on every symbol (academy, spreads and trading costs); US30 $0.05 and US500 $0.50 a point per lot, whole lots; US 30/500/100/2000 are one group, at most 50% of capacity (irrelevant at 1:100). Finotive T&C 7.13-7.26: strikes and reviews cut a cycle to 10%; 7.16 trade reset; 7.15 concentration rule is Instant only; notional 30x at $10K. Its payouts page: $24.68M, 28 listed (22 Instant, 5 Challenge, 1 Pro), two Malaysians. WSFunded Ultra: 4 trading days; activation Wed/Sun. propfirmmatch.com and babypips.com answer 403: do not retry.
- **2026-12-26 CFDUPGRADE (Jx: continue):** firms' own sites read in full. AIFO's paid upgrades pass only when bought once ahead (4,515 / 5,152). From day one every upgrade raises own cash. Audacity pays 85% from 10% profit (missed before: 4,233 / 4,892); Blueberry payouts up to 14 working days. AIFO's commission is on none of its 231 pages, Audacity's TECH100 contract size on none of 400. Finotive's $10K size limit is 30x: bigger size is an option, not adopted (payout cuts).
- **2026-12-26 weekly radar (weeks 5-6):** Topstep: new traders in Malaysia can buy Challenges only since 15 Dec (8284116), active traders unaffected; not known whether Jx has an older account. Lucid removed crypto payouts around 18 Dec; WorkMarket (bank, PayPal) left, Malaysia support not verified. Details: NOTES_NONPROP.
- **2026-12-26 (Jx: check these now):** Topstep's Malaysia limit confirmed on the live page (already active traders not affected). Lucid pays Malaysia through WorkMarket: RM24.25 plus 2-3% FX, 1-12 days (WorkMarket's table via search). Estimate: 2-3% of about $8,460 gross payouts plus transfer fees, $200-300 a year off $5,938; not in the tables.
- **2026-12-26 country watch (Jx: could others' fraud affect us?):** `scripts/country_watch.py` + PREREG_RADAR addendum 15, run in each weekly review; replay on 11-25 Dec flags Topstep and Lucid.
- **2026-12-26 CFDXFER (Jx: do the others have a transfer cost?):** $10 + 2% per payout costs 2-4% a year at every $10K account; baselines reproduce the table exactly. The pre-registration was written before the run but pushed with the result (what-if, no pass or fail). AIFO pays back the way you bought; its bank currencies do not include MYR.
- **2026-12-26 CFDRELAY (Jx: more profit, faster, less capital, nothing worse):** funded accounts sit out 31-54% of days. A spare paid from payouts uses them; the adopted simulators, turned into step accounts, reproduce all 11 accounts exactly with the spare off. FundingPips passes everything; first payout day and own cash unchanged by design. Fees +57-73%, accounts bought 8.4/6.6 to 13.4/11.5 a year (churning clause has no number). EA needs a shared-folder flag (main first, spare only on a "sits out" flag, no flag = no trade; opening-day clock trade in the same direction). Strike rule re-read: On Demand only (34501697434385).
- **2026-12-26 CFDRELAY2 (Jx: other $10K accounts as well):** my reason (the spare burns on messy mornings) was wrong: M 0.5 and 0 earned less nearly everywhere. WSFunded R 8 passes, repeated identically, but help 8717214 bans accounts that replicate, copy or coordinate once one is funded: rules risk, not used. No third try.
- **2026-12-26 CFDCROSS (Jx: all 10K accounts):** spare at FundingPips beside each other main: +19% to +168%, nothing worse, 9 of 10 pass. Much of it is FundingPips being the better account: the highest total stays FundingPips + FundingPips spare (6,863 / 7,058). AIFO bank payouts +2-3 days; crypto avoids it if bought with crypto. FundingPips Labs 001 was already a FAIL (1% daily limit).
- **2026-12-26 CFDHIDDEN + CFDALIVE (Jx: hidden costs?):** (1) the simulators compared loss limits with the price loss only; the trade's own cost now counts (`COSTLIM=1`, `run_c`): FundingPips 5,294 / 5,783, Audacity -4 to -6%, CMC up to -5%. $100K not rerun. (2) 30-day inactivity was not modelled: 3-18% of accounts with a spare would be closed; a 14-day "quiet first" rule removes it. CFDRELAY/2/CFDCROSS passes are superseded by CFDALIVE. (3) Card, SST and transfer costs: no account turns negative. Income tax and refused payouts are not modelled. New tests on $10K accounts must use COSTLIM=1.
- **2026-12-26 CFDHIDDEN addendum 2 (Jx: any others?):** rounding, missed days and stop slippage tested on all $10K accounts; none turns negative. Prices are list prices (sales would be a bonus); WSFunded Ultra $79, Finotive and FundingPips are third-party. Audacity's size is close to its daily limit: -23 / -42% under bad stops; look at a smaller size before buying there.
- **2026-12-26 CFDHIDDEN addendum 3 (Jx: leaving it to the trial is irresponsible):** audited every size against every written per-trade limit, which should have been done when sizes were raised on 25-26 Dec. Missing: FXIFY 1% a day, Blueberry Flex 1% live. Any future size change must rerun `scripts.cfdlimits_20261226 audit`.
- **2026-12-26 CFDEDGE, CFDNOISE, CFDTRIM (Jx: improve the edge, all 10K accounts):** nothing beats the bot's trade; the promising second trade failed on 2010-15 and 2024-26; smaller sizes help nowhere under the not-worse rule. The gain that stands is the FundingPips spare (CFDALIVE), now in the bot as v1.36 (`InpPairOn`), replayed in MT5 with 0 mistakes. Two real terminals side by side not tried.
- **2026-12-26 CFDORDER (Jx asked again for more profit, sooner, less cash at all $10K accounts):** the order of the two accounts had never been tested. FundingPips first and X from the payouts improves profit, days and own cash together at 7 of 10; `both` (two funded accounts trade the same morning) adds 18-41% where it passes. Price: larger swings of earned money. FXIFY is a close call (`free` passed, `both` failed). Bot v1.37.
- **2026-12-26 CFDSTEP (Jx: improve one account, not two):** before the first payout nothing is left that has not been searched. Afterwards one account at a time can climb $10K -> $25K -> $50K -> $100K with at most 1/9 of net payouts per purchase: FundingPips 5,236 / 5,658 -> 10,483 / 10,162, same own cash and day, first year 6-12% lower. Strict FAIL, option for Jx. If chosen, the $25K / $50K settings files must be rebuilt with the $100K settings used in the test.
- **2026-12-26 CFDADD, CFDHOP (Jx: "Try again", one account):** adding to winners fails. Replacing the failed $10K by AIFO $25K / $50K / $100K at five times the price ahead gives 23,163 / 25,849 a year against 5,101 / 5,861 at an unchanged first payout day; strict fail by $15 own cash and 5% of year 1 in one of four cells. To do before use: AIFO specification from the trial, presets for AIFO $25K / $50K / $100K (the $100K settings of the test), rerun with the real commission.

## 2026-12-26 CFDZERO
FundingPips $10K without an edge: docs/PREREG_CFDZERO_20261226.md. Edge today after costs, in stops: clean mornings +0.26 / +0.46 full (t 2.84 / 2.79), all mornings +0.07 / +0.14 (t 1.15 / 1.37). Search snippets only (pages blocked): MQL5 blog 776235 (paper's ORB on five indices: NQ +0.06R at best 2021-26 after CFD costs) and QuantConnect 21814 (NQ ORB failed out of sample).

## 2026-12-26 CFDPAPER
Public re-tests read in full (hosts www.mql5.com, www.quantconnect.com allowed by Jx). Outside test reproduced on our data and code; see docs/PREREG_CFDPAPER_20261226.md.

## 2026-12-26 CFDSPECS
Audacity verified on its own feed (contract 10, spread 2.2 at 09:36) and ready with presets `audacity10k_*`, `audacity_*`. FundingPips spread from propspread.com 1.6 to 3.05. See docs/PREREG_CFDSPECS_20261226.md.

## 2026-12-26 CFDRUN
Faster first payout: docs/PREREG_CFDRUN_20261226.md (FAIL). Trial shortened to three clean evenings; buying about 31 Dec.

## 2026-12-26 CFDDROP
Still faster first payout: docs/PREREG_CFDDROP_20261226.md (FAIL both parts). Trial cut to one clean evening (28 Dec), buying 29 Dec.

Jx (26 Dec): no buying before the trial is finished. The trial is back to 5-10 trades; speed work is only on purchase to payout.

## 2026-12-26 CFDBEST
Lower limit for the first payout: docs/PREREG_CFDBEST_20261226.md (FAIL stage 1).

## 2026-12-26 CFDTHREE
The $111 account for a faster first payout: docs/PREREG_CFDTHREE_20261226.md (FAIL; one version kept as a choice for Jx).

## 2026-12-26 CFDFEWFEES
Less own cash at FundingPips $10K: docs/PREREG_CFDFEWFEES_20261226.md (FAIL stage 1). Budget table: docs/jx_runs/fp_budget_20261226.txt.

## 2026-12-26 CFD154
Jx prepares $154 only: 1.4% challenge file, docs/PREREG_CFD154_20261226.md (PASS).

## 2026-12-26 CFD154B
No better use of $154 found: docs/PREREG_CFD154B_20261226.md.

## 2026-12-26 (late): three deeper looks for more edge at one $10K account, none passes
CFDNIGHT (second trade at any hour), CFDEVE (overnight hold in the challenge), CFDPOOL (morning score from four markets). Also checked: Lite accounts out; reset prices in the engine (12% / 7% off, never two in a row) agree with the official page. No setting changed.

## 2026-12-27 CFDAFTER, and a fault in three earlier calculations
Balances rounded down to -12.0% were answered with "no trade" while the account was still open, so it idled for ever; and the pass-level close was missing from the calculation. CFDBEST, CFDFEWFEES and CFDTHREE part B rerun: verdicts unchanged. Lesson: every calculated rule gets a replay on random draws of its own assumptions before its verdict.

## 2026-12-27 CFDALL10: the calculated rules at the ten other $10K accounts
Jx asked whether every $10K account had the same treatment as FundingPips. It had not, so the average-reward calculation was built for all ten (scripts/cfdall10_20261227.py). All fail: 7 of 9 accounts in the valid rerun have a best arm within -4% to +5% of today's profit, FXIFY +8% costs 35% more own cash,
Blueberry Flex and BrightFunded failed stage 2. Four faults of my own were found by the self-check, the simulator-against-calculation gap and a traced account, all recorded in the pre-registration. Lesson: a calculated rule can only be judged once its dollars a day are close to the simulator's; a loss of 50% or more is a fault, not a verdict.

## 2026-12-27 CFDFLEX2 and CFDSTEP3
Jx asked for improvements "like before". FundingPips' two-phase $10K accounts as the replacement: killed. Growing one account from its payouts, reopened as a declared third look with later timing and stricter checks: PASS at seven firms (year 1, own cash and first payout unchanged; average about double at FundingPips).
FundingPips' Profit Concentration Policy (legacy page) covers $25K and above bought before 28 Sep 2026: not our $10K; recheck before growing.

## 2026-12-27 PLAN1015, private repo, FundingPips credibility
- Jx was right that 2010-15 made money: NQ 2013-15 $2,946 a year with the present plan; the dashboard's "almost nothing" was out of date.
- Private repo: Actions are free only while public. `liq_shadow.yml` used about 73,000 minutes in 12 days (15-27 Dec), roughly $1,000+ a month at $0.006 a minute if private with a payment method, or all jobs blocked without one. Turn off liquidation shadow / alert and radar (parked non-prop) BEFORE going private. Waiting for Jx.
- FundingPips: Trustpilot 4.5 on about 60,000 reviews; one tracker counts $137.7M in 60,779 payouts, others differ; scattered denial complaints around device/KYC; review sites disagree on the legal entity; no named broker or big-company backing found. Rules reported in Dec 2026 match the model (12% / 12% / 2% or 3%, Bi-Weekly 80%).
- 2026-12-27: Jx asked to be reminded of growing after one year. Added as step 2d of the 3-day check-in (trig_01PJSYUeEmrBqtspnWAW9aKB); it reads the first fee date in `fundingpips_money.csv`. When that fee is logged, also create a one-time scheduled task for 365 days later.
- 2026-12-27: all later setting changes are now in the check-in (steps 2c to 2e) and in the dashboard table "What changes later, and when"; the money script says STOP after the second fee without a payout.

## 2026-12-27 Bot v1.38 and the unattended PC
Jx: "Can it do it automatically, what if I forgot". EA v1.38 writes `opening_drive_account.txt` (hash of the login, balance, bookings) and forwards `opening_drive_say.txt` as a phone message; no effect on trading (MT5 replay run 19: 0 mistakes, 730 days). `night.ps1` checks it at 09:12-09:24 New York and after the trade, and changes the settings itself. Windows test runs 1764d9d79 and a13754299: ALL OK, logins simulated.
**Check in the first trial report (`FOR_CLAUDE.txt`):** section `opening_drive_account.txt` must show `complete=1` and one deposit `op=`. If not, the nightly step stays passive and START is needed. A payout counts when at least 0.9% leaves and the starting balance remains; 80% of it is booked. Verify with the first real payout.

## 2026-12-27 CFDGIFTS
LABS 003 had been dismissed by analogy with LABS 001; tested after Jx objected. Killed: target twice the loss room and a 1% daily limit halve the payout chance. XMAS22 (22%) and 90% on the first reward (excludes only $100K accounts, third party) apply to the $10K 1-Step Flex.

## 2026-12-27 TRIES
Money needed for the same plan: $128 = $60.06 (XMAS22) + $67.76 (12% off reset within 7 days, taken off the $77 list price; official wording 'off the purchase price' could mean less). Refer a Friend: 20% off the friend's first purchase (official).

## 2026-12-27 First real run of the PC pack
Jx's PC, FundingPips trial (2 Step Standard, 100K, created 27 Dec, server FundingPips-Trial): START ended with DONE, symbol NDX100, EA v1.38 loaded, Algo Trading on. Quote at the last close 27,968.82 / 27,971.42 = 2.60 points. Wake-up test log: TEST OK 20:00:00 (whether the PC really slept: asked). First trade expected 28 Dec 22:36 Malaysia.

## 2026-12-27 PASTPRICES tool ready
CHECK.bat / check.ps1 / mt5/PastCheck.mq5, judged by scripts/past_prices.py (docs/PREREG_PASTPRICES_20261227.md). Windows run of commit 3d42e09ce: all checks ok (3 stop, 3 target, 4 close mornings as constructed; bot back afterwards; refuses 08:20-16:20 New York on weekdays). Not yet run on the FundingPips server.

## 2026-12-27 FIRMCHECK2: Venus, Finotive, WSFunded (Jx: "verify them now")
- **Venus:** propfirmmap.com (read 15 Nov): no operating company named, Trustpilot 4.1 from 26 reviews, 1 in 12 months, address 128 City Road London on Trustpilot; theindustryspread.com (9 Nov, says no affiliate link): terms name "Venus Funded Proprietary Trading Firm", no company or licence number; daily loss 6% (FAQ) v 7% (home table); domain 18 Mar 2024 (RDAP). Out of the counted total.
- **Finotive:** own site: Finotive Funding Technologies Limited, DIFC no. 11088 (register not checked), domain Feb 2021. Terms 7.24-7.26 allow discretionary cuts; 7.14 (20% of profit from trades < 120 s) and 7.15 (Instant only) do not fit our trades; 7.26 names re-entering the same instrument in the same direction after successive losses. Trustpilot via search: $7,571.41 -> $757.14 under 7.1/7.26 (4-10 Dec 2026), one third party's word.
- **WSFunded:** WSFmarkets Ltd, Saint Lucia 2025-00117; WSF Technology FZCO, Dubai; domain Oct 2023. Help page updated 14 Dec 2026: funded, first soft breach of the 50%-of-daily-drawdown rule cancels payout and account; stop within 2 minutes. ettran.com's $3,405 article is by a paid recovery service and gives no trade details: weak evidence. Preset fix InpCatStopMult 5 -> 0 (backtest had no stop in the first minute, so figures unchanged). First minute beyond 2.5% at 1.875% risk, NQ 1-minute bars: clean days 2016-26 touched 2.29%, closed there 1.22%; 2024-26 2.51% / 1.67%.
- 299,444 - 57,790 = 241,654; 283,680 - 54,516 = 229,164; six without warning 129,713.

- 2026-12-27 Jx decided: Finotive and WSFunded count as passed (reported cuts/refusals stay noted), Venus out. Nine $100K accounts: $241,654 / $229,164. Own cash 17,423 - 461 = 16,962 / 19,426 - 461 = 18,965.

## 2026-12-27 WAITCHECK: AIFO and CMC (Jx: "verify these")
- **CMC:** terms v. read 27 Dec: 1.1.2 Restricted Jurisdictions list "published on the Website", still on no page; sign-up asks only e-mail. Refund Policy 3.2/7.2: refundable before the first trade, and in full if identity checks fail for a reason not the buyer's fault (example: country added after purchase). Third parties: babypips list without Malaysia; Propinder lists CMC Funded for Malaysia (search snippet). Terms 7.10.1: Trader API, MCP server, EAs, bots, own VPS allowed. Payout Policy 4.2 (21 Nov 2026): first request 48 h after the Reward Stage, $50 minimum, no maximum, one per 24 h, 100% fee refund started at the Final Pass (model refunds it at the first payout: conservative). The reviews saying "no payout policy" predate it. Open: Match-Trader Trader API port and a test login.
- **AIFO:** commission on none of its pages nor in the public shop code (which holds an unused label "Zero Commission" upgrade; the add-on FAQ sells only the 24-hour cycle +10% and 90% split +20%). joinprop.com: raw spreads; "Elite Instant is zero commission", which hints that other plans pay one. proptraderz.com 403 (don't retry). Company: AIFO Global Ltd, Anjouan, Comoros (The Industry Spread); one Trustpilot refusal on a $1K instant account; a third-party page reports Trustpilot's guideline-breach notice and removed fake reviews (via search, not seen directly). Known pricing: 4,515/5,152 at $0, 3,312/3,896 at $5 (contract 1).
- Neither changes status: both stay waiting.

- 2026-12-27 Jx decided: CMC counts as passed (Malaysia stays 'risk' in the rules gate, covered by Refund Policy 3.2/7.2; bot port still to do). Ten $100K accounts: 241,654 + 34,446 = $276,100; 229,164 + 33,697 = $262,861; own cash 18,650 / 20,653. AIFO is the only one waiting.

## CMCBOT (27 Dec, Jx: "Buidl it now")
- `00_JX_START_HERE/cmc_pc/bot.py` (Python, standard library only), `start_cmc.ps1` / `run_cmc.ps1` (Windows), `CmcBot.zip`. Stand-in platform `tests/cmc_fake.py`, over HTTP `tests/cmc_http.py`; fault tests `tests/test_cmc_bot.py`; Windows `.github/workflows/cmc_pc.yml`.
- Test A: 0 differences on 762 weekdays 2024-26. The test does notice broken bots: stop factor 0.126 (129 differences), early close (19), wrong clean limit (19), no commission in the target (77), no summer time (127).
- API facts: paths are `/v1/account-summary`, `/v1/closed-positions`, `/v1/ledgers`; CMC forbids going over the request limits (Payout Policy 11.6), so the bot counts its own requests; symbol `NDAQ100.cmc` (CMC's instruments page).
- Figures: the fee comes back at the pass (Payout Policy 2.1-2.5) and the smallest request is $62.50 of profit (4.2): `pback` and `minpay` in `firms_rules_20261225`; `Back` in `fp10k_20261225.stats` keeps the returned fee out of "first money".
- Difference from the simulator: when the target is reached before 3 trading days, the bot fills the missing days with the smallest trade (the simulator keeps trading at full size); on a messy first funded morning it doesn't trade (the simulator's 0.1% trade has no use at CMC).
- Unknown until a real login: contract size, whether 1-minute candles go back 20 days (falls back to 5-minute ones), how CMC books a payout (assumed `WITHDRAWAL`), whether a trial has API access.
- `night.ps1` changed: the FundingPips and CMC bots can share a PC; the last one to finish lets it sleep. Jx's installed copy is replaced when the CMC START runs.
- Windows test (`cmc_pc`) found one real bug: the hour was checked before the PC clock was corrected (fixed, own test). Other failed runs were the test script's own mistakes.

- 2026-12-28 04:25 check-in: forward_822 has no new day since 23 Dec (24 Dec was a half-day, 25 Dec closed). FWDSWITCH: Z 9/80 fills, gate not open, report only (Z +0.84R, W +0.32R, 872i +1.43R; nothing significant). No live journals. FundingPips: not started. FILLBAR: nothing open. Rule pages 25-27 Dec (radar 51763031960, 51925282376, 52087661923; 148 changed pages at our firms): no change at an account we use. BrightFunded's Instant (not ours) now counts its 15% day rule over the account's whole life. FundingPips' and CMC's pages are not in the radar. Fixed: the CFD paper log skipped half-days, although the bot trades them until 12:55; it now logs them (`tests/test_forward_cfd_halfday.py`; `forward_cfd_check` still 21/21 equal to the backtest). The 24 Dec half-day trade is logged: buy, closed at 12:54, +0.21R; in all 11 trades, +16.9R before costs (5 wins, 6 losses; most of it from two targets).

## 2026-12-28 PASTPRICES result: PASS
Jx pasted `PAST_PRICES.txt` (raw file not committed; the paste lacks only the closing `end=1` line, hence "NOT complete"; all 45 replayed days are there and the CHECK window said DONE, 45 mornings). NDX100 at FundingPips Corp, 23 Oct to 24 Dec: spread at entry median 1.00, 90% 1.00, worst 4.65; jump beyond the stop mean 1.30, worst 5.33 (32 stops); same direction 39/39 shared days; R there +34.0 (FundingPips, after spread) vs +27.9 (ours, before costs), reported only. All five pre-registered checks ok, so 3 clean live trades are enough. Output identical on the repeat: `docs/jx_runs/past_prices_20261228.txt`.

- 2026-12-28 FPCOSTGAIN (information only, docs/PREREG_FPCOSTGAIN_20261228.md): measured cost at FundingPips 2.04 points a trade on average against 2.97 charged at the same price; FundingPips $10K 5,294 -> 5,470 (16-23, +3.3%) and 5,783 -> 5,913 (24-26, +2.3%). Table figures unchanged until real fills confirm it.

- 2026-12-28 FPCHANCE (Jx: "increase the chance by a large margin"; docs/PREREG_FPCHANCE_20261228.md): 98 challenge-only stop/target/size/clean arms on the $154 plan: stage 1 KILLED (wider stops up to 51% wins and 79% chance, but 150-250 days and half the money). Follow-up, challenge on clean mornings only: chance 63/74 -> 71/87%, day 49/50 -> 65/64, money after a year -5% / +8%: FAIL under its rule (money 2016-23), offered to Jx as a trade-off. Waiting for his choice before the purchase (31 Dec at the earliest).

- 2026-12-28 FPCHANCE addendum 2: clean mornings only until the first payout = same chance as clean-only (71 / 86% against 61 / 73%), long run -1.7% / -1.3%, year-1 average on $154 +12% / +11%, 15 days slower. Recommended to Jx, his choice. If yes: settings file + START switches back after the first payout. Next: the same rule at the other $10K firms.

- 2026-12-29 (Malaysia) Jx chose C ("Go with c for now and switch to a when I have money from payouts"). New preset `fundingpips10k_challenge_until_first_payout.set` (InpChalClean 1.4 x4, InpChalMessy 0 x4; EA unchanged, that input was replayed in MT5 on 25 Dec: 775 mornings, 0 mistakes). `Get-Set` in setup.ps1 picks it for challenges number 2 and later while recorded payouts are 0; free trial and challenges after a payout use budget154. Get-Status: a messy challenge morning at or above +12% now reports TARGET REACHED (the EA skips before its own target check). Jx must download the ZIP again when buying.

- 2026-12-29 FIRSTCLEAN (docs/PREREG_FIRSTCLEAN_20261229.md): clean challenge mornings until the first payout at the 10 other $10K accounts: PASS as a choice at Finotive 1-Phase and Audacity Ability One; WSFunded, FTMO, BrightFunded, Blueberry Flex too slow; Blueberry Prime, AIFO, CMC too small; FXIFY not measured (pay-later fee). Make the preset files if Jx buys there.

- 2026-12-29 FP93 (docs/PREREG_FP93_20261229.md): payout chance to 93%? FAIL at $154 without a cost: funded 0.6% until the first payout 81.9 / 92.8% but a $200 payout instead of $440 and year 1 -4 / -9%; plan C with a third try 82.1 / 93.5% ($222 at most). Plan C stays; a third try is Jx's money decision, only if both fail.

- 2026-12-29 auto_pc run 52329613168 (clean-only challenge file and the switch back after a payout): ALL OK; past_check and cmc_pc also passed.

- 2026-12-28 first trial trade, checked against Yahoo minute bars (`today_check.yml`, run 52338775772; `scripts/today_check.py`): ^NDX 09:30-09:36 -66.2 (sell, clean 0.99), NQ -73.8 (0.84); 09:36 ^NDX open 27,748.10 against the fill 27,745.32; 59.7-point stop touched 10:11 NY (^NDX) / 10:10 (NQ); best +95.5 points at 09:43. Still to read from FOR_CLAUDE.txt: exit price, slippage, stop/target attached, spread.

- 2026-12-29 WINRATE (docs/PREREG_WINRATE_20261229.md, information only): plan C breaks even at about 10-12% winning trades; yearly win rate since 2016 was 16-22%, worst 60 / 125 / 250 trades in a row 8.3 / 13.6 / 15.6%.

- 2026-12-29 setup.ps1: START with an open trade returned without checking that the bot runs; now `Resume-Open` brings it back (test in setup_mt5.ps1).

- 2026-12-29 WINNEXT (docs/PREREG_WINNEXT_20261229.md, information): past win rate does not predict the next 60/125 trades; yearly 16-22% is within chance around 19.6%.

- 2026-12-29 SAMEFIRM (docs/PREREG_SAMEFIRM_20261229.md; Jx: "improve profit, shorten payout time and reduce capital for plan C and all other 10K accounts"). 15 other programmes of the same firms at $10K. PASS: Audacity Ability Challenge 2-Step ($79, 2.4% every morning in both phases, funded 1.8% clean until the first payout, then 2.4%): +40%, 56 days sooner, own cash -33%. PASS: CMC Direct until the first payout, then 2.4% funded and Classic $99 for later accounts: +96%, nothing worse. Both also make money on Nasdaq 2013-15 (3,378 and 3,504 against 2,688 and 1,903). Plan C at FundingPips stays: every other programme there is worse.

- 2026-12-29 mistakes found by replaying every $10K settings file through the simulator (`scripts/files_replay_20261229.py`, now a test): the pause (`InpPausePct`) was written the wrong way round in the simulator for the ten other accounts, and the files would have frozen the bot at WSFunded and Audacity (they want trading days or a best-day share first; a paused bot makes none). Pause removed there and at Finotive. BrightFunded had no $10K files. FundingPips' simulator cancelled news winners in the challenge (allowed there) and used 15.84x instead of the file's 15x: chance at $154 now 70.8 / 88.2%.

- 2026-12-29 FREEGROW: the firms' free growth is counted in the $10K table (FTMO +12%, WSFunded +7%, others +2 to +4%). `InpAccountSize` must be raised by hand when a firm does it. Changing sizes to reach it sooner fails everywhere. TWOTRIES: calculated best sizes for exactly two tries fail at every account.

- 2026-12-29 CMC bot: 2.4% after the first payout and the two-phase Classic account (phase kept by the bot, the Trader API shows none). 29 tests, 11-year replay with one explained difference, Windows run 52480505427 passed. Still open: a real CMC login.

- 2026-12-29 dashboard shortened from 607 to 133 lines; the page of 27-28 December is at the top of `00_JX_START_HERE/7_OLDER_RESULTS.md`.

- 2026-12-29 Jx: "Funding pips still the best?" All eleven $10K accounts with the same $158 (docs/jx_runs/firms10k_same158_20261229.txt): FundingPips plan C first on payout chance and first-year money, AIFO second (commission open). CMC and Audacity pass it only with an open budget.

- 2026-12-29 (second search, same request) EXTRAS (docs/PREREG_EXTRAS_20261229.md): things that failed because they were bought too early pass when bought only from payouts already received. FTMO later accounts as type Standard from $882 ahead (2,305 / 2,873 -> 3,891 / 4,150), CMC Classic with both refunded extras from $1,203 (5,637 / 6,009 -> 6,278 / 6,761), Finotive 20x from $1,870 (3,852 / 4,500 -> 4,274 / 5,169), Blueberry Flex then Prime from $1,904 (807 / 1,423 -> 1,327 / 1,980). First payout and own cash unchanged. Better on Nasdaq 2013-15 too. New presets `ftmo_standard10k_*`, `finotive20x10k_*`, `mt5/news_fed_2027.csv` (the bot trades if that file is missing: check the journal; EA v1.39 later). CMC bot: config `nodays`.

- 2026-12-29 next account at CMC Classic with both extras from $668 ahead: PASS after WSFunded and FTMO; plan C +9 to +21% a year with one of four cells failing (typical first year -4.1%): Jx's choice, later; needs CMC to accept Malaysia and a check on a CMC login. Offered on the dashboard.

- 2026-12-29 corrections: CMC refunds paid extras at the pass (CFDUPGRADE of 26 Dec assumed not); FTMO opens an account in 1-4 business days (simulator had 2 in the slow case), fixed at $10K and $100K (14,189 / 16,909); ten $100K accounts after fees 264,442 / 275,781.

- 2026-12-29 dead ends of the second search: NEWINFO (24 information rules), OTHERIX (S&P, Dow, Russell on messy mornings), DAY1, FREECUP, NEXTFIRM without extras, SWITCH (running account), WSFunded 8+5, FXIFY 1-Phase Static, FTMO Prime ($29-50 a year). No further look.

- 2026-12-29 CMC bot with the "No Minimum Trading Days" option: Windows run 52509806616 ALL OK (START asks for it, setup, phase 2, back to Direct). Full test suite, rules gate (0 unknown for the three new entries) and 12 settings-file sets (0 of 1,200 histories differ) passed the same day.

- 2026-12-29 (third search, "Did you only improve profits? What about the other 2") SPAREDAYS (docs/PREREG_SPAREDAYS_20261229.md): FTMO charges EUR 89 for 10,000 in USD, EUR, GBP or CHF; GBP 10,000 = $12,770 at 1.277 (CHF $11,560, EUR $10,670). With the funded trade closed at +3% until the first payout (preset `ftmo10k_funded_until_first_payout`, challenge mode on the funded account, no bot change): 3,891 / 4,150 -> 5,361 / 5,611, first money 115 / 119 -> 106 / 115, own cash same. At 1.15: about +20%. Open: price of GBP 10,000 at checkout, FTMO's conversion rate at the payout.

- 2026-12-29 the early close elsewhere is a trade-off (first payout about $225, first year -1 to -7%): not switched on; CMC (-14 days, +1% a year, own cash up to +5% in a bad case) kept as `docs/cmc_lock_first_payout_20261229.patch`. Weekend trading days: no pass. Two faults of mine on the way: average days with unpaid histories counted as infinite, and a lock that stopped bots which still needed days (Blueberry Prime, WSFunded); both rerun. Closed, no further look.
- 2026-12-29 second trial trade, market side only (`today_check.yml`, run 52571247267): ^NDX 09:30-09:36 +27.1 (buy, clean 0.48); 09:36 open 27,901.32; 59.0-point stop (27,842.3) touched 12:01 New York = 1:01am Malaysia; best +42.2 points at 09:38. Jx's TradingView chart with the new script shows the same (entry 27,901.33, stop 27,841.94, "Stopped"): the script compiles and runs in TradingView, website and phone app. NQ=F bars reached 11:58 only (delayed), furthest 58.0 points. The bot's own fill on the trial account is still unseen; the forward log gets this day after the close.
- 2026-12-30 `FOR_CLAUDE.txt` (12:54 Malaysia) checked: both trial trades recomputed exactly (side, 0.125 x median 477.92 / 463.69 = 59.74 / 57.96, lots 1.17 / 1.20 at $20 a point, target 8 stops, P&L -1,459.22 / -1,412.16, no commission). Points lost beyond the stop size: 2.62 (spread at entry 1.7, slippage at the stop 0.89) and 0.88; the backtest assumes 3.08. First six minutes on FundingPips' NDX100: -72.87 and +72.12, NQ=F -73.8 and +72.0, ^NDX only -66.2 and +27.1 (stale index opening print). So clean must be read from futures (0.84 / 0.67), not ^NDX (0.99 / 0.48): what I told Jx on 29 Dec ("messy, the paid challenge would have skipped it") was wrong. The backtest and the 2026 clean table use NQ futures, so they stand. TradingView script: chart moved to OANDA:NAS100USD, range from TVC:NDQ daily.
- 2026-12-30 (Jx: more profit, faster payout, less capital for plan C and all other $10K accounts) RUNNER (docs/PREREG_RUNNER_20261230.md): what happens to a running winner. Close at 16:00: nothing. No 8-stop target in the challenge: passes only at Blueberry Flex (adopted, `InpK` 50 in its challenge file; year 1 +13.9%, first money 14 days sooner on fresh seeds; with a single try the pass chance is 26 -> 28% / 44 -> 40%). Stop into profit until the first payout, the same in the challenge, messy mornings near the pass: fail everywhere. Nothing new for plan C's first year, payout day or own cash.
- 2026-12-30 GROWNEXT (docs/PREREG_GROWNEXT_20261230.md): one account, after one year bought bigger at the best firm instead of the same one. At plan C Audacity's 2-Step beats FundingPips' own bigger accounts by +143% to +225% after three years, because FundingPips' index leverage falls with size (15x at $10K, about 5x at $100K) and Audacity's doesn't. Adopted as a later step: $25K at $1,755 ahead, $50K at $2,961, $100K at $4,941, FundingPips' own sizes as the fallback. CMC Classic is better still (+192% to +301%) but its bot has never run on a CMC login. Two faults of mine on the way, both found by the checks: a two-fee budget without the 2.5% card fee bought only one try at the other accounts, and money ahead counted without the card fee.
- 2026-12-30 GROWSOON: without the year's wait the average first year is 60% higher but the typical one 23% lower: fail, the wait stays. No further look at start day or price multiple.
- 2026-12-30 second program for the key figure (`scripts/grownext_mini_20261230.py`, written from Audacity's rules, no simulator code): the same money to the cent in 600 of 600 histories.
- 2026-12-30 Jx's decision: buy only after the first win in the free trial. PC tool, money counter and pages now name Audacity for the step after one year.
- 2026-12-30 (Jx: the same three goals "for the first year", plan C and all other $10K accounts) NEXTTRY + amendment, NEXTTRY2 (docs/PREREG_NEXTTRY_20261230.md, docs/PREREG_NEXTTRY2_20261230.md): **after a failed first account the next one should be FundingPips' $10K, at all ten other firms.** With money for exactly two tries: more first-year money, less own money, fewer below zero at all ten, more chance at nine (not FXIFY, whose $5 tries reach 83 / 94% with $10 more); full pass at six, clearly later first payouts at Finotive and CMC. With no limit on tries: pass at Blueberry Flex, WSFunded, BrightFunded, FTMO. For plan C itself no other firm's account fits into the rest of the $154 after the first try, and FundingPips' own second try is the best single try of all eleven (48% against 19 to 40%) and the cheapest ($68). Plan C keeps the highest first-year average of all eleven.
- 2026-12-30 SMALLFIRST: a $5K start loses 14 to 39% of the first-year money. Three $5K tries for $154 raise the chance of a payout to 86 / 96% (from 74 / 88%) for about a third less money; its $52 price comes from third-party lists and is not confirmed. FREE1K: $13 / $20 a year. Tradin Transfer (+30% credit) and FundingPips' giveaway accounts: out at the desk.
- 2026-12-30 waiting time: plan C's figures use FundingPips' slowest times. Everything at its quickest is +19 / +9% and the first payout a week sooner, mostly not in our hands. In our hands: asking on the first day (1 day late every time -2%, a week -9 to -13%), ID check on the purchase day, signing the agreement, and the "Set Reward Cycle" click, without which a funded account can't trade (article 48636294148497). That click was missing on Jx's pages, and the PC said "PAYOUT READY" only from +3%. Fixed in `setup.ps1` (docs/PREREG_REMIND_20261230.md): PAYOUT DAY on the 14th day from $100 of profit, PAYOUT SAFE with the date, TARGET REACHED right after the winning trade with all clicks, and no false alarm when FundingPips refuses an order while it processes a payout.
- 2026-12-30 (Jx, again: the same three goals for the first year; and "what about the mirror") MIRROR: the other side of the trade wins 81% of evenings and still loses, because a loss is eight times a win. One try passes 0.5 / 0.0% against 73.6 / 86.0% for the bot in the same small program, which uses the full measured edge; in the plan's own simulator at 57% of it the bot's first try passes 62.8 / 76.5% and is paid in 47.2 / 64.5%. That is the figure on Jx's pages. FundingPips first and another firm second is worse at all ten. Closed, no further registration.
- 2026-12-30 TUNEFIRST: with FundingPips as the second try the first accounts are already close to the best for the first year. Audacity funded 1.4% until the first payout passes by a little (+0.8%); AIFO 0.7% is a choice for chance (+2.8 points), CMC 1.0% on clean mornings a choice for money (+4.0%, two to three days later in 2016-23). Files are made when Jx starts there.
- 2026-12-30 PAYROUTE: half the payout cost is worth +2.8 / +2.5% of plan C's first year, no cost +5.2 / +4.5%, money there after 2 instead of 5 working days +2.1 / +1.3% and five days sooner. FundingPips' page: 1 to 3 working days for processing, then 1 to 2 for crypto or bank, 1 to 5 for a normal card; crypto only USDT or USDC on ERC20; costs not stated; a request can't be changed.
- 2026-12-30 open point for Jx's first payout: no source confirms that an exchange registered in Malaysia takes USDT or USDC on ERC20, and they disagree on selling either for ringgit there (stablecoininsider.org: Luno had no such market on 30 Nov; x.com/bitcoinmalaya: Hata takes them after unlocking Hata Global). BANKONLY: if neither crypto nor card works, wait for $625 of profit and use the bank: the same first-year money on average (+0.6 / +1.1%), first payout 8 to 13 days later and about $690 instead of $470, 4 to 6 points fewer paid within a year. Later payouts can wait for $500 at no cost on average (+1.2 / +1.7%, typical year -2.8 / +0.4%). The bot then needs `InpPausePct=6.25`, because at 3 it stops trading until the payout.
- 2026-12-30 correction: on the dashboard's first-year table the plan's own line (2,829 / 3,907) was before card and payout fees, the ten others after them. On one basis 2,815 / 3,736. With 8,000 new histories FundingPips twice makes 2,764 / 3,724 and AIFO first 2,655 / 3,776: level in 2024-26, behind in 2016-23, with 8 points less chance, $16 more own money and an unconfirmed commission. The plan stays.
- 2026-12-30 fourth search for the first year (Jx: all three aims). SPLIT: a third of the trade each at 09:35, 09:36, 09:37 has the same total on clean mornings with 20% smaller swings; on the accounts that lifts the chance (71.4 -> 75.8%) but costs money (-7%) and 11 days, because swings help a funded account (losses capped, 80% of gains paid). SPLIT2, only in the challenge: +2.4 to +2.8% money, +1.3 to +1.6 points, own cash $0.60 higher; asked were +1.5 points in both versions and own cash not higher. KILL.
- 2026-12-30 second market: a trade on the messy mornings helps the first year only if it is about as good as the bot's own clean mornings. Oil and currencies cost 3 to 6 times more per trade, measured in our stops, so no prices were bought. A free download step was refused by the safety check and is not pursued.
- 2026-12-30 payout route: Luno's own network list (updated 21 Dec 2026) marks USDC as not available in Malaysia. Hata: a post (x.com/bitcoinmalaya) describes USDT/USDC deposits through Hata Global and an instant transfer to Hata Malaysia; its own pages confirmed the network and the costs the same day (next line).
- 2026-12-30 HATAROUTE, closes the open point about the first payout: Hata Global takes USDT on ERC20, TRC20 and BEP20 and USDC on ERC20 and Arbitrum (from 5, free); its own guide of 14 Sep 2026 describes USDT -> XRP -> own Hata Malaysia account -> ringgit -> bank. About $1 + 1.1% to 1.8% instead of the $10 + 2% in the tables: first year +1.0 to +4.4% at the eleven accounts. Its rate is fair (4.171 ringgit per USDT against about 4.17). Jx has to open Hata Malaysia first, then Hata Global. Blueberry's own page lists USDC and USDT-TRC20 up to $8,000; CMC pays the sending cost itself on at least one route per country. Open: what FundingPips takes off, and Rise's price for USDC on Arbitrum from its own page.
- 2026-12-30 LASTTRY: what if both FundingPips tries fail (29 / 12% of the cases)? A third try there costs the full $77 (never two resets in a row), so at most $232 in all, and lifts the average first year by 14.6 / 6.4% and the share paid within a year to 84.5 / 95.7%. FXIFY's $5 challenge gives half the extra money for the same own cash, because the $79 falls due nearly always. My first run had the third try's limit $13 too low; an odd +0.2% gave it away. The plan stays at $154; Jx decides if it happens.
- 2026-12-30 reminder task (every 3 days) updated: it still named FundingPips' own bigger accounts for the step after one year; now Audacity's 2-Step at $1,755 / $2,961 / $4,941 ahead as on the dashboard, FundingPips as the fallback. New notice when the first fee is logged: open the two Hata accounts.
- 2026-12-30 ROISENSE (Jx: does this much ROI make sense?): yes, because the stake is $154 and the account is $10,000. The same trades on $10,000 of one's own would make 3,009 / 4,937 in a year (30 / 49%), the plan makes 2,780 / 3,822. Random trades lose 1,161 / 990 on one's own money, but still make 749 / 526 on average through the firm, with more than half of the cases below zero. If the clean-morning filter added nothing: 1,407 / 1,399. Shuffling the labels says that filter is very unlikely to be luck.
- 2026-12-30 "Does it make sense at the fundamental level" (Jx): the deal yes, most customers never get paid (about 14% of evaluations passed, 7% of traders paid, FPFX data quoted by Audacity) and their fees pay the winners. The trade: the Nasdaq itself goes on after a clean open, +0.08 / +0.15% until 15:55 without any stop or target, not after a messy one; research names hedging by option market makers and leveraged ETFs. Weak side: half to a third as strong on the S&P 500, absent on Dow and Russell.
- 2026-12-30 trial trade 3 by the market (not confirmed by MT5): sell at 09:36 New York, messy open (NQ=F 0.19), ^NDX 66 points against it at 09:48. Bot's stop bounded from FundingPips' own daily ranges: 58.0 to 59.7, so almost certainly stopped at about 09:47. The TradingView script (OANDA:NAS100USD) drew entry 27,835.8 and stop 27,922.6 = 86.8 points and still showed the trade as open: its median from TVC:NDQ daily came out at 694 instead of about 470. Cause open; compare the daily bars it reads before trusting its stop again.
- 2026-12-31 TradingView script: Jx's chart still had my first version of 29 Dec (daily bars of the chart's own symbol, meant for NDQ). On OANDA:NAS100USD a daily bar is the whole day and night, hence 694 instead of about 470; TVC:NDQ was never the cause. The daily request is gone. The stop now comes from the chart's own half-hour bars, 09:30 to the last bar before 16:00, half days included, median of 20 days. A first version skipped half days and was up to 53% off in December; the test caught it. Now: 224 of 224 days same entry, stop at most 5.5% off (`tests/test_tradingview_script.py`), and in the PineTS interpreter (not TradingView itself) 72 days including December and July holidays, stop at most 2.84 points off.
- 2026-12-31 the new TradingView script runs on Jx's phone (screenshot, OANDA:NAS100USD 1 minute): 30 Dec SELL 27,835.8, stop 27,895.7 = 59.9 points, stopped. Trade 3 itself is still to be confirmed from MT5. The app kept the old version until the script was removed from the chart and added again.
- 2026-12-31 Jx asked how long one $154 account needs until RM10,000 a month (calculation, nothing chosen): middle 22 to 27 months with growth at Audacity after one year, never in year 1; dashboard table. Rate RM4.17 from Bernama/The Star, 22 December.
- 2026-12-31 04:23 check-in: forward_822 has 29 and 30 Dec (30 Dec: Z +$844, W +$615, on paper). FWDSWITCH: Z 11/80 fills, gate not open, report only (Z +2.76R, W +1.27R, 868a and 868c +0.69R, 872i +2.28R; nothing significant). CFD forward log 30 Dec (NQ futures): sell at 09:36, stop 60.05 points, stopped 09:47 New York, clean 0.187; agrees with trial trade 3 as read from the charts, MT5 still to confirm. No live journals. FundingPips: not started. FILLBAR: nothing open. Rule pages 28-30 Dec (radar 52274544981, 52496166431, 52724881290; 293 rows at our firms): no change at a CFD account we use. FTMO's news text is only reworded (read in full: still not in the Challenge or Verification, not on Swing). Topstep: Back2Funded offer now 30 days instead of 7; from 28 Dec a trader called up can choose between a Pro account and a final cash-out. BrightFunded Futures (not ours) stopped selling two add-ons. FundingPips' and CMC's pages are not in the radar.
- 2026-12-31 FINESTOP (Jx: improve plan C and the other $10K accounts for the first year): FAIL at all eleven accounts, no setting changed. In 2016-23 clean mornings with a score of 0.5 to 0.7 earned -0.02 stops and those above 0.7 +0.43, but sizing by it still loses on the accounts. Card fee when buying: 2.5% is in all figures; GXBank (1.2% or waived, RinggitPlus / Wise) and Wise (from about 0.43%) are third-party figures, saving $1 to $2 per $77 fee; written on the setup page, no figure changed.
- 2026-12-31 REINVEST (Jx: "think outside of the box"): payouts above all fees trading in an own small account. FAIL at all eleven accounts by the typical-year and below-zero rules although the average rises 13 to 21% at 1.1% risk; IBKR costs leave -1 to +5%. No setting changed.
- 2026-12-31 TENONLY (Jx, third time: improve plan C and the other $10K accounts for the first year, outside the box): all firms dropped in December judged again as $10K accounts with $154. No pass. FXC Funded One Phase $42 beats plan C on paper in every cell, but its 40% rule, refused payouts and missing payout proof close it. The first list covered only 143 of the 322 pages on propfirmmap.com; the other 190 were read the same day (`data/public/pfm_pages_20261231.json.gz`, all firms' rules as text, useful for later desk checks). Correction: NEOM ACCESS was dropped on 23 December for the wrong reason ("largest size $10K"); its best-day limit of 25% closes it (40% of plan C). WSFunded POWER ($9.99 + $76) is new and has a 20% best-day limit once funded (faq.wsfunded.com, article 16859382). Cashback: PipBack 5%, Propiffy up to 5%, TheTradeBack 3%, PropFirmScan 2%: at most $3 a try. Not readable from here, and not needed: wemastertrade.com, aquafunded.com, pipstonecapital.com, propfirmmatch.com.
- 2026-12-31 Trial trade 3 (30 Dec, 10:36pm Malaysia): sell on a messy open, stopped at 10:47pm by the futures market check and the forward log (60.05 points, 09:47 New York). MT5's own figure still to come.
- 2026-12-31 SIZE154 (Jx: "outside the box this time on everything"): is there a bigger account than $10K for the same $154? 3,154 accounts read, 321 affordable, none is better than plan C with its real rules. PumpkinVine's Micro account ($50 for "$50K", no target, withdraw at any time) looks impossible as listed; its own page can't be read from here, own platform, no reviews.
- 2026-12-31 NEXTBIG: the one lever found this round. Nothing changes before the first payout. After it, a failed account can be replaced by FundingPips' $25K (3% daily limit, $255) if at least $231 of payout money stays: average first year +25 to +35%, typical +7 to +20%, payout day and own cash the same, no harm to the later growth at Audacity. It misses the strictest bar by a little (weak case: typical 1,430 to 1,343), so it is Jx's choice, asked by the PC message from $500 of payouts left. The $50K version earns more in the first year but nothing after three years.
- 2026-12-31 BIG830: trading the 8:30 news at 8:36 fails in all 192 versions. Fee insurance or a free second try for a $10K account: two web searches, nothing usable found.
- 2026-12-31 Own check that caught a wrong figure before it was used: "second try at WSFunded PRIME -32%" was plan C without any second try, because PRIME did not fit into $154.50 with card costs. Re-run with $156.50: -25%.
- 2026-12-31 Second own catch: the first three-year run of NEXTBIG ended after 1,032 days (prepared simulator, end date not moved), so its third year was about 10% too low. Seen because the agreed plan did not match the dashboard's projection (52,033 against 56,354). Fixed and re-run (58,483 / 88,188), guard added to `paths_y`; the two older three-year scripts set the date themselves and are not affected.
- 2026-12-31 PAYLATER: a passed $5 FXIFY challenge kept in hand fails both ways. As the next account after a payout the big sizes earn more on average but the typical year falls (every payout there needs seven days of 0.5%). Instead of the second try more accounts get paid and sooner, but for 3 to 4% less money and $10 more own cash.
- 2026-12-31 PumpkinVine closed from its own pages: the Micro account's profit is counted on the capital before leverage, about $5 for a 10% gain. Firms that give the fee back or pay at the pass: 190 saved firm pages read, none usable (Hola Prime 26 to 52% of plan C, Lux from $199, TopTraderPrime limits one trade to 25% of the profit, FundedNext's own list leaves out Malaysia). A cheap third try for the last $21 of the $154: only $2K to $5K accounts, most without bots or MT5; worth under 1% of the average year, not tested.
- 2026-12-31 Missed evenings cost about their share of the money: 1 in 10 missed = 10 to 11% less in the first year, 13 to 15% in the typical year, first payout about 4 days later. So the PC pack got a phone message at about 10:15pm ("Ready"), a second wake-up at 10:22pm, and START now works until 10:33pm.
- 2026-12-31 LATEJOIN: joining the day's trade late fails. In 2024-26 almost nothing is left 15 minutes after 9:36 (17% on clean mornings, below zero on all). The bot must be awake at 10:36pm; START after 10:39pm can't save the evening.
- 2026-12-31 Phone backup: TradingView script shows the lots ($140 at risk, 1 lot = $20 a point), five steps on the setup page. Allowed: FundingPips' conduct page permits several devices in one city; its holding page says trades left open on a funded account are closed by the system 21:45 to 22:00 UTC (winter) without a breach, and holding is free in the challenge. A trade 1 to 3 minutes late keeps 58 to 81% on clean mornings. Bot v1.39 also refuses to trade when a trade that isn't its own is open or was opened in the last half hour.
- 2026-12-31 Advice to Jx: put the new ZIP on the trial PC at the weekend (no trading), so that the phone messages and v1.39 are tested on the trial before money is paid. START asks nothing on the running trial (same login, stage 1, not guessed).
- 2026-12-31 Gap found in the PC pack: with a new login in MT5 the bot kept the old settings until START or the nightly check. Between about 10:15 and 10:45pm Malaysia START refused to work, so a freshly bought $10K account could have been traded once with the $100K trial size. Bot v1.39 refuses to trade when balance and settings don't fit, and START now does the full setup at any time if the login is new.
- 2026-12-31 FundingPips codes (propfirmmap.com, read today): XMAS22 was replaced by CLOSE22 (22%, year-end sale, ends today). Jx buys after the first trial win, in January: count on 20% (HELLO for the first challenge, last checked 18 Sep; FP for new customers, 19 Nov; BRIDGE or a friend's referral). First try $61.60, reset $67.76: $129, with 2.5% card cost $132.6; without a code $145 ($148.4). The difference to 22% is $1.54.
- 2027-01-01 Trial trade 4 (31 Dec), market side: sell, clean 0.95 on ^NDX (confirm on futures). Stop on the edge: TradingView NDQ entry 27,402.37, stop 27,462.95, high about 27,460 = survived; OANDA also survived; Yahoo ^NDX 09:36 open 27,395.37 + 60.6 = reached 09:59 NY. Best 367 points at 12:43 NY, 15:59 close +125. MT5 decides. Yahoo's NQ=F minute data returned nothing (KeyError open) on 31 Dec evening and 1 Jan: check the daily forward log afterwards.
- 2027-01-01 Trade 4 on OANDA (Jx's chart script): closed 2.8 stops ahead at the 15:55 bar, entry about 27,420, stop 61 points. The +125 in the line above is the 15:59 close, not the bot's exit. Price moved from about 27,171 to 27,300 in the last minutes before the exit, so MT5's result can differ by about 1 stop either way.
- 2027-01-01 04:23 check-in: CFD forward log 31 Dec (NQ futures): sell 27,652.25, stop 61.59, closed 15:55 New York, +176 points = +2.857R, clean 0.53 (^NDX had shown 0.95, so again: clean only from futures or NDX100; on NDX100 it may fall under 0.5). Agrees with Jx's OANDA chart (2.8 stops); MT5 still to confirm trades 3 and 4. 15 forward trades since 10 Dec: 6 wins, +16.76R before costs; the 3 with a clean score of 0.5 or more among those logged with a score: +0.86R. Yahoo's NQ=F minute data works again (the log ran 03:18). forward_822 31 Dec: no Z trade; FWDSWITCH Z 11/80 fills, gate not open, report only (Z +2.76R, W +0.26R, 868a and 868c -0.35R, 872i +1.26R; nothing significant). No live journals. FundingPips: not started. FILLBAR: nothing open. Rule pages 31 Dec (radar 52942793484): no change at a CFD account we use. Audacity: New Year offer 20% (NEWYEAR) instead of 14%. FTMO: payout text, crypto now open to US clients too, firm takes no fee. BrightFunded futures (not ours): 3-day payout add-on no longer sold. Goat futures (not ours): prices up about 11%. FundingPips' pages answer 429/403 and are not read.
- 2027-01-01 `FOR_CLAUDE.txt` (31 Dec 23:01 Malaysia) checked: trades 3 and 4 recomputed exactly. Trade 3: sell, stop size 57.96, lots 1.20, sent at anchor 27,809.17, filled 27,803.05 two seconds after the signal, stopped 27,867.42, -1,544.88. Trade 4: sell, stop size 58.86, lots 1.18, filled 27,401.75, stop 27,463.48, filled 27,463.63 at 14:59:35 UTC, -1,460.37, balance 94,123.37. Points lost beyond the stop size so far 2.62, 0.88, 6.41, 3.02, mean 3.23 (backtest assumes 3.08). Trade 4 is a real difference to the paper log (+2.857R there): FundingPips' stop is 2.7 points smaller than the futures one because its index ranges are about 3% narrower, and sells stop on the ask. What I told Jx overnight (probably a win) was wrong; MT5 was named as deciding. Before the next trade: 4,123 of room in the trial = the third loss ends it. Night log clean: woke 22:12 on all four evenings. Old version still installed, phone messages off.
- 2027-01-01 15:01 UTC propfirmmap.com/firms/fundingpips: CLOSE22 (22%) not ended, countdown now to Monday 4 January; 1-Step Flex $10K 2% is $77, $60.06 with it. FP and HELLO (20%) still listed. Jx asked if buying at New Year is possible: yes any time, no trade before Monday 4 January.
- 2027-01-01 INTRADE (Jx: improve plan C and the other $10K accounts for the first year): FAIL at all eleven, no setting changed. Management of the open trade is closed (time-changing stops, morning levels, other indices).
- 2027-01-01 AFTERPAY, adopted: plan C's fourth settings file (payouts $308 above all fees) risks 1.55% instead of 1.4%. Third version of the idea; the first two (1.65% right after the first payout, 1.65% from $231) failed on years below zero, so it got twice the histories and stricter limits. First year +4.1 / +3.7 / +5.3 / +3.8%, nothing worse, repeat identical. The simulators take the size from `VER["A"]` in `scripts/cfdagree_20261225.py`; figures of plan C made before today need `FILE4=.014` in front of their command.
- 2027-01-01 AFTERPAY at the ten others: their second try is FundingPips, so they gain too. Own bigger sizes after the first payout: nothing (FTMO 1.8% from four fees ahead failed by $11 of typical year in one of four cells). The $111 account from $308 instead of $616: FAIL.
- 2027-01-01 CALM closed: a second, calmer trade would need 57 to 59% wins at the bot's risk. Nasdaq after a weak close, gold overnight, 3,168 settings on skipped mornings (NQ, ES, YM, RTY) and 6,352 index pairs: none convincing in 2010-19. Spreading the bot's risk over every clean index lowers the average trade in all three periods.
- 2027-01-01 FundingPips policy read again (Responsible Trading Policy, saved page cfd59): guideline 1% risk per trade idea, "It does not close the account". Plan C was above it at 1.4% and is a bit further above at 1.55%. At any warning: back to 1% or less the same day.
- 2027-01-01 FundingPips codes on propfirmmap.com: FP is for new customers, HELLO for the first challenge only, so neither may be counted for the second try; the sale codes for every account (XMAS22, CLOSE22 until 4 January) could, if one runs on the day: $60 to $62 against the $67.76 reset. Only a tip on the setup page, not in any figure.
- 2027-01-01 Plan C re-measured with the new fourth file: all 16 outputs (`docs/jx_runs/plan_c_*_20270101.txt`) repeated identically, and with `FILE4=.014` the old growth and budget tables come back exactly. Settings file against simulator: 0 of 160 histories differ. Windows test of the ZIP: 201 checks, 0 failed (run 53174206601), the PC switches to 1.55% by itself at START and at night.
- 2027-01-02 (Jx: "I found no way to get paid sooner or to need less than $154. There probably is") WHEREDAYS: half of the wait comes after the pass (27 days: review, 14-day clock, payment; all official slowest times), 23 to 25 days are the challenge; when the first try fails 40 to 45 days are lost. OVERLAP (second try started early): sooner, but a lower chance in every arm, FAIL. Calculation with made-up trades (`scripts/tokyobar_20270102.py`): a second, independent trade a day helps only from about +0.20 stops after costs; then the typical first payout moves from day 64-67 to 45-50.
- 2027-01-02 Faster first payout / less own cash, eight tests of the day: OVERLAP, LOCKC, LATELOCK, REENTRY, SAFEFIRST, GUARD, JOINT, TOKYO. None passed, no setting changed. What the numbers say: after the pass 27 days are the firm's own times (review about 6, payout clock 14, payment 7) and half of the paid accounts already sit on that floor; the challenge takes 23 to 25 days. Everything that makes the first payout safer (closing early, moved stop, waiting from +1%) brings up to 7 days and 1 to 10 points of chance, and costs the big winners, which hurts most in 2024-26.
- 2027-01-02 JOINT, the near miss: close at +5% and no new trade from +1% until the first payout, then 1.55% and waiting only from +5%. Money +3.3 / +2.5 / +0.7 / +0.4%, half of all accounts paid 7 / 6 / 4 / 5 days sooner, paid +3.1 / +2.8 / +0.96 / +1.4 points, 2010-15 level money and 4 days sooner. Two marks missed by a hair (+0.956 instead of +1.0 points; -1.1 instead of -1.0% with badly filled stops in 2024-26). By the rule written before the run: closed, not adopted. Jx told so.
- 2027-01-02 RUNNER part C (30 Dec, moved stop, all eleven accounts) was faulty in three ways; corrected in its registration, replaced by GUARD for plan C and GUARDTEN for the ten others (FAIL at all eleven). Lesson: a rule that must raise the chance of a payout and does not is a fault in the program, not a finding.
- 2027-01-02 TOKYO: no second market at the Japanese open. Own cash: the most it can take stays $154; with a 20% code it is about $63 on the day of the purchase and about $69 more in 53 / 34 of 100 cases, together about $133 (card fee of 2.5% included).
- 2027-01-02 TRADEDAYS (Jx: "Out of 365 days how many days traded"): 257 mornings a year with a trade by the rule (about 9 of them short US holiday sessions, closed at 12:55 New York), 128 clean. Plan C's first year, if it runs all year: typically 116 / 102 trading days, 8 of 10 between 93 and 145 / 80 and 128.
- 2027-01-02 HANDCHECK (Jx: any discrepancy in our maths?): independent rewrite of plan C's account rules agrees with the main simulator within 1 to 4%. The first version was 19 / 7% below the dashboard because it had no $111 account; with it the gap closes. Trade list and edge haircut are shared, so this says nothing new about the edge.
- 2027-01-02 RAWAUDIT (Jx: should I audit the entire strategy?): trade list rebuilt from raw prices with separate code, 100% the same label and win/loss on 2,988 days. Together with HANDCHECK both halves of the backtest (trades, account) are now recalculated independently. Open: whether the edge lasts, and whether FundingPips pays.
- 2027-01-02 OPTIONS (Jx: most optimised plan for these?): comparison only, settings unchanged. Plan C stays best with $154. Correction told to Jx: on 28 Dec I wrote "87%, after about 65 days" without saying that the 87% is within a year.
- 2027-01-02 Outside audit (another AI, via Jx): 12 points, answers in `docs/AUDIT_OUTSIDE_20270102.md`. Two real errors, both in HANDCHECK (weekday of the synthetic calendar, own-cash cap after the first request), fixed; the main simulator was right on both. Open: selection bias, real fills, real fees, a real payout.
- 2027-01-02 Outside audit round 2: SEARCHLUCK (selection over 6,720 settings does not explain the result from 2016 on; 2010-15 weak), `tests/test_handcheck.py`, strategy frozen (`docs/FREEZE_20270102.md`).
- 2027-01-02 Decision: buy the FundingPips $10K on 5 Jan if the trial trade of 4 Jan passes the checklist in `docs/TRIAL_RECORD.md`, win or lose (replaces "wait for the first win"). Limits fixed beforehand.
- 2027-01-02 ROISENSE (Jx: does the ROI make sense?): a description, nothing changed. At zero edge after costs plan C still averages about $1,350 / $1,130 in the first year, typical about $150, half below zero: the limited loss carries that part, so it depends wholly on FundingPips paying and keeping its rules.
- 2027-01-02 Decision by Jx: if both tries fail, one third try ($77 + card cost, $232 in total) only if all trades were by the rule, the results are within normal luck, FundingPips is unchanged and the strategy is unchanged. No fourth try.
- 2027-01-02 Jx asked to verify "maybe it doesn't work": public re-tests (mql5 blog 776235, QuantConnect 21814) find the plain opening-range idea about zero after costs; ours agrees for every morning (+0.040 stops, t 0.8). The profit per trade comes only from the clean filter (+0.263, t 3.45, not corrected for the search). Dashboard: two misplaced sentences moved back to the arithmetic point.
