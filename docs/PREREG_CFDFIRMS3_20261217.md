# PREREG CFDFIRMS3 (2026-12-17): more CFD firms with FundingPips-like returns, on the current engine

**Why (Jx, 2026-12-17):** "Find more cfd firms with similar profits to this now" (FundingPips 1-Step Flex: $21.0K/yr per
account in 2024-26 on $1.3K cash, ~16x).

**Gap this fills.** CFDDEEP4 priced 49 CFD programs as PASS, but on the old engine (fixed 20-point stop, CFDDEEP rules,
no news rule, FundingPips at 1:20). Only five of them were carried into the current engine (CFDSCALE volatility stop,
per-account steady choice, confirmed rules: CFDBEST Addendum A / CFDBEST2). The other ~40 have never been priced on the
current engine. This test prices them all the same way, so they can be compared with FundingPips like for like.

**Programs.** Every program in CFDDEEP4 Part L section 1 (`docs/jx_runs/cfddeep4l_20261217.txt`), rules as defined in
`scripts/cfddeep_firms_20261217.py`, `cfddeep3`, `cfddeep4f`, `cfddeep4g` (official pages where read, PFM otherwise; the
source of each is in those files), except:
- OUT already: TFW Rapid PRO (EA pre-approval, copy-trading clause), Goat HERO (fails on official rules), WSFunded Instant
  Pro (EAs banned on instants), FundingPips Zero and Leveraged Instant (instant rules incomplete).
Rule changes applied before running (facts confirmed on official pages this week):
- Every FundingPips program: index leverage 1:5 (dynamic leverage on indices since 16 Mar 2026).
- Every Goat program: index leverage 1:8; Goat Premium daily profit cap $4K (as CFDVERIFY Addendum B); Goat 1-Step $3K.
- Funded Squad: 1.5% maximum floating loss on funded (float_cap 0.015).
Risk per trade 1% of the account (0.75% where the funded rules carry a floating-loss cap of 1% or less), sized as
min(risk / stop, leverage x account / price). Cost `SC.COST_FRAC` (0.0075% of price round trip). The 10:00 news rule
(profitable exits 09:55-10:05 New York on calendar days get zero) applies to every program.

**Strategy grid and choice (each decision uses only bars closed at its time).** The CFDBEST grid: 650 settings (families
OD, ODF, ODT, ORB, GAP, GAPF; entry times; stop f x median 20-day RTH range known at the previous close; target k x stop;
flat 15:55). Each program picks its own setting by steadiness on NQ 2016-2023 only: highest mean of its 3 worst calendar
years (each year a fresh start), ties by the 8-year mean (CFDBEST Addendum A rule). 2024-26 is read once after the choice.

**Executable.** `scripts/cfdfirms3_20261217.py`: day-by-day setups from `scripts/cfdbest_20261217.family_setups`, trades
walked bar by bar, each account walked trade by trade by the CFDDEEP generic simulator `firm_sim` (fee, evaluation,
funded, payouts, breach -> buy again). Decision times: entry at the signal bar close (inputs: bars up to it and the
20-day range known at the previous close); size at entry (stop and price known); exit by stop/target/15:55 as bars
arrive; buy/pass/payout/breach by the account state at each trade. No trade is dropped or chosen by a later outcome.

**Control.** The four current programs (FundingPips 1-Step Flex, Funded Squad 1-Step Lite, Goat Premium 2-Step, Finotive
2-Phase Pro) run through the same code. Their figures are compared with the replay engine's (`cfdmix4`); any gap is
reported, not hidden.

**Pass criteria per program (one account, $/yr after split and 1.5% FX, cash = worst dip of cumulative cash):**
- C1 in-sample: 2016-20 >= 0 and 2021-23 >= 0 (fresh account each window).
- C2 never used: NQ 2013-01-01..2016-01-01 >= 0.
- C3 2x cost: 2024-26 > 0.
- C4 money: 2024-26 >= $10,000/yr and 2024-26 $/yr / 2024-26 cash >= 2.
**PASS** = C1-C4. **SIMILAR to FundingPips** = PASS and 2024-26 >= $15,000/yr and ratio >= 4.
Each PASS is labelled by its rule status: "rules read" (bots and Malaysia confirmed on official pages in CFDDEEP Stage 0)
or "flagged" (priced as if allowed; the open point is named). A flagged SIMILAR program is not bought until its official
pages are read; if they differ from the model, it is re-priced once by an addendum written before the re-run.

**Reported, not gating:** coin flip (200 runs, seed 1) for SIMILAR programs; neighbour cells of each choice; calendar
years 2016-26. All programs share one signal family, so more firms add accounts, not diversification.

**Repeat run.** Programs that PASS are re-run once and must match; failures are recorded once (Jx, 2026-12-15).

## Addendum A (2026-12-17, after the run, before this check): index leverage sensitivity (context, not gating)
Most SIMILAR firms' index leverage is from PFM/third-party pages (1:20-1:30 modelled); FundingPips turned out to be 1:5
on its own page, and one third-party page gives WSFunded Rapid 1:10 on indices. With 1% risk and a stop of ~0.1 x the
day range, the leverage cap binds below about 1:7, so the figures depend on it. Check: every SIMILAR and PASS program
re-priced with its saved choice at index leverage min(modelled, 10) and min(modelled, 5); report 2024-26 $/yr, cash,
ratio and whether C1-C4 still hold. Verdicts above are not changed by this context; a program's official leverage, once
read (render cfd67), decides which column applies.

## Rule facts read after the run (render cfd67, `data/public/prop7_render_cfd67.json.gz`)
- WSFunded (official help article, 10 Nov 2026): indices 1:10 on all 1-phase plans (RAPID, FLASH, POWER), 1:20 on CLASSIC
  (2-phase); ULTRA row cut off in the render (PFM: 2-step 1:20). -> WSFunded Rapid at its official 1:10 FAILS C2.
- Atmos (official help): indices 1:10 on 2-Step Standard and Instant; "EAs are allowed". Modelled at 1:8, so conservative.
- FXIFY (PFM leverage table): indices 1:10 on 1-step and 2-step -> FXIFY 1-Phase Static FAILS C2 at 1:10; Pro 2-Step stays
  SIMILAR. EA pre-approval still open (Stage 0).
- Finotive (PFM leverage table): indices 1:10 on 1-step and 2-step (1:5 instant). At 1:10, 1-Phase and 1-Phase Pro stay
  SIMILAR; **2-Phase Pro (in the current book) misses C2 by $186/yr** (NQ 2013-15 -186) -> swap it for 1-Phase Pro.
- Hola Prime (PFM): indices 1:20 on 1-step/2-step (official site 429 again; EA add-on price still unknown).
- Leveraged (PFM): indices 1:8 (between the 1:10 SIMILAR and 1:5 PASS columns). Official site timed out.
- Monevis: homepage shows 1:6 only for the $3K Instant plan; 1-Step index leverage not on an official page (third-party
  1:20). At 1:10 it stays SIMILAR ($36.0K), at 1:5 too ($20.0K).
- FunderPro T&C: bans EAs that replicate trades among multiple clients and third-party tick/HFT EAs (own EA not banned);
  Malaysia status is broker-decided (unknown-current). No index leverage found (1:10 column: $24.9K SIMILAR).
These use the Addendum A columns already computed; no re-pricing was needed.
