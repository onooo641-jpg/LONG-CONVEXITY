# PREREG CFDRULES6 (2026-12-17): FXIFY Pro 2-Step and FunderPro Classic on their own rule pages

Written and pushed before running. Engine, data and per-account settings as `docs/PREREG_CFDIMPROVE_20261217.md`
(NQ 1-minute proxy for US100, settings from `docs/jx_runs/cfdfirms3_choice.txt`, cost 0.0075% of price, news rule on,
no 60-second hold needed at either firm).

## Why
The official pages read today (renders cfd71/cfd72, `data/public/prop7_render_cfd7{1,2}.json.gz`) show rules the
CFDFIRMS3/CFDIMPROVE model of these two programs did not have:
- **FXIFY 2 Phase Pro** (fxify.com/faqs/all-faqs/two-phase-pro/...): max $4,000 profit per trading day (then closed out
  for the day); first two payouts capped at 5% of the initial balance, profit above the cap removed; 3 profitable days
  (>= 0.5% of the initial balance at 17:00 New York) per stage and before a payout; first payout >= 10 days after the
  first trade; one active account per size; copy trading not allowed on 2 Phase Pro unless it is the master account.
  Leverage indices 10:1 (assessment rules page).
- **FunderPro Classic** (support.funderpro.com 378023, 412020, 418449, 421458, 422676; funderpro.com/economic-calendar):
  on funded accounts without the Swing add-on, opening, closing or holding a position from 2 minutes before to 2 minutes
  after a listed event is restricted. Listed events for all assets: NFP, Retail Sales, CPI, PPI, GDP, Core PCE (08:30),
  ADP (08:15), ISM Manufacturing (1st business day 10:00), ISM Services (3rd business day 10:00), FOMC (14:00).
  With Swing: news allowed, indices leverage 1:10. Funded accounts: margin per asset class <= 20% of the starting
  balance (so usable leverage on the funded account = 0.2 x leverage: 6 without Swing, 2 with Swing). Challenges: no
  margin cap; Classic indices 1:30. The Swing add-on price is not stated on the pages read.

## Exact rules tested
Common: entry, stop, target, flat 15:55 exactly as CFDIMPROVE. Challenge risk {1.0, 1.25, 1.5}% with funded 1.0%,
choice by the best worst-3-year mean 2016-23 (CFDIMPROVE part P rule, same adoption test).

**A. FXIFY Pro 2-Step 100K.** Previous model plus: `day_cap` 0.04 of size in every phase (a day's profit above $4,000
does not count); funded payout caps [$5,000, $5,000] for payouts 1-2, excess removed; `min_pdays` 3: a phase passes and a
payout is paid only after 3 days with closed profit >= 0.5% of size since the phase start / last payout. Leverage 10.

**B1. FunderPro Classic 100K, no Swing.** Challenge leverage 30, funded leverage 6 (20% margin cap x 30). Funded
account: no trade on a day whose holding window (entry to 15:55) contains a listed all-asset event: ISM Manufacturing
(1st weekday of the month), ISM Services (3rd weekday), FOMC decision day (`data/public/fomc_hist.json` +
`fomc_calendar.json`, 2016+; no FOMC list before 2016, so the 2013-15 check skips ISM days only). 08:15/08:30 events are
before entry and need nothing. Challenge: news allowed, no skips.

**B2. FunderPro Classic 100K, with Swing.** Challenge leverage 10, funded leverage 2 (20% x 10), no news skips. Fee as
modelled (+0%) and +30% (price unread; context range).

## When each input is known
Enter / size / exit: as CFDIMPROVE (bars closed at the decision time; 20-day median range from prior days).
News-day skip: event calendars are published in advance (ISM by business-day rule, FOMC schedule a year ahead), known
before entry. Day cap, payout caps and profitable-day counts: applied by the firm at the time; the simulator applies them
to closed results in time order. No selection by later outcomes.

## Pass rules (unchanged)
C1-C4 as CFDFIRMS3 (2016-20 >= 0 and 2021-23 >= 0; NQ 2013-15 >= 0; 2x cost 2024-26 > 0; 2024-26 >= $10K/yr and $/yr
per cash >= 2). SIMILAR = PASS and >= $15K/yr and ratio >= 4. FunderPro's figure = the better passing of B1 and B2 (+30%).
Results replace the CFDIMPROVE figures for these two programs; a pass is re-run once and must be identical.

## Result (`docs/jx_runs/cfdrules6_20261217.txt`, re-run identical `cfdrules6_rerun_20261217.txt`)
Control reproduced CFDIMPROVE FXIFY 1.25% exactly (30,916 / 5,391).
- **FXIFY Pro 2-Step: FAIL** at every challenge risk (1.0%: 2024-26 -$1,437/yr, cash $11,381; 2016-20 and 2021-23
  negative). Context, one rule at a time (`cfdrules6_fxify_context_20261217.txt`): the $4,000 daily profit cap alone
  turns it negative (2024-26 $1,273, 2016-20 -$6,711); payout caps alone $17,090; 3 profitable days alone $22,466.
  The strategy's money is in a few days that win 6-8%; a 4% day cap halves them.
- **FunderPro Classic B1 (no Swing; funded skips ISM/FOMC days, funded leverage 6): SIMILAR**, challenge risk 1.50%:
  19,979 / 37,649 / **32,810** a year, cash **$2,695**, ratio 12.2, 2013-15 $12,521, 2x cost $26,310; 86 funded days
  skipped in 2024-26. Higher than CFDIMPROVE's $29,233 because the challenge's 1:30 leverage (official) lets the 1.5%
  challenge risk size fully.
- B2 (Swing; funded leverage 2 from the 20% margin cap): $10,519 PASS at +0% fee, $9,782 FAIL at +30%. Not used.
- FunderPro figure: **B1, $32,810/yr on $2,695**. EA: news file with ISM (10:00) and FOMC (14:00) times plus
  `InpNewsHold`=true and `InpMaxLev`=6 on the funded account (v1.21).
