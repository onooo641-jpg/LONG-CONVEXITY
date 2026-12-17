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
