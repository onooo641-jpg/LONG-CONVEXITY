# PREREG PROPSEARCH10 (2026-12-15): more prop firms that pass for Z, Topstep's ROI as the bar

Written before any figure in this file. Jx (2026-12-15): "So only 3 passes? Find more through any means … don't waste time on
rerun if it doesn't pass the first run" and "find and target those which has the same advantage as lucid since it produces
much higher roi but topstep roi is the baseline".

## Why a Z-only re-pricing is a new question
Every firm priced in PROPSEARCH8/9, EODREPRICE and LUCIDLIKE2 was judged on the cell chosen by 2021-23 among Z / W / Session.
W was chosen at most firms and failed. Jx now runs **Z only** (his decision, made before and independent of these firms), so
the Z cells were never judged as a verdict. The same 2016-26 data is reused; the strategy is fixed in advance, not picked by
result. Lucid's edge (LUCIDLIKE A) is mostly a loss limit judged on closed balance, then low/one-time fees, so close-only
firms are listed first, but every modelled firm open to Malaysia with bots allowed (or unclear, priced as allowed) is re-priced.

## Stage A: every already-modelled firm, Z only (script `scripts/propsearch10_20261215.py`)
- **Book:** Z, certain-only fills (FF.build), $900 and $1,300 risk, each figure the worse of on-time and 1 minute late.
- **Firms and models (each firm's own script, unchanged; breach basis as its register entry / BREACHAUDIT):**
  Topstep 50K (`C892.TS_RULES`, baseline), Lucid (reference), TTP Prime (reference, `ttp_reopen`, Daily Pause on),
  DayTraders EOD $99, Elevate X TrueEdge Standard (equity breach, $1,000 DLL), FTMO Futures Growth / Pro (as modelled:
  open-P&L breach; close-only reading printed as information), BluSky Launch (1 account: 3-breach rule), Boxcar Prime,
  Finotive 1-Step, TradeDay EOD / Intraday, Bulenox Opt 2 (close-only) Momentum / Qualification, FFN STEADY (verdict plan,
  Promotion Review), NextPropTrader, IQ Capital (soft DLL).
  Left out with reason: Traders Launch and Livox (Z already negative in every window on their own scripts), Goat (Malaysia
  restricted at checkout, Jx), Blueberry (BlackArrow only), E2T Access (separate engine; −$ on every cell in #882).
- **Account counts:** 1 account and the firm's cap (5; FTMO 3; BluSky 1).
- **Windows:** 2021-23 (VALIDATE) and 2024-26 (HOLDOUT, headline). Cash = max hole over both windows, worse-of.
- **Risk choice per firm:** the $900/$1,300 cell with the better 2021-23 worse-of figure at the cap count (knowable at
  2024-01). Nothing is chosen on 2024-26.
- **PASS (all three, on the chosen cell at the cap count):** 2024-26 ≥ $3,000/yr; 2021-23 ≥ $0; and ROI (2024-26 $/yr ÷
  max cash) ≥ Topstep's ROI for Z at the same risk and account count in the same run. No cash cap (Jx: Topstep ROI is the
  baseline); cash is printed.
- **Decision timing:** entries/exits from the Z book (bar-close signals); breach, payout and reset decisions inside
  `recycle()` see only trades closed so far; the risk choice uses 2021-23 only.
- **Costs:** each script's own (commission, CrossTrade $588/yr per user or the firm's API fee, FX).
- No coin flip (Z's coin flip is known: no edge; the firm structure is the payer). No repeat run for fails (Jx, 2026-12-15).

## Stage 0 for firms not yet modelled (render job, `.github/prop7_render_request.txt`, keys `ps10*`)
- Re-check the Malaysia lists of MFFU, FundedNext Futures, Tradeify, Alpha, Goat (lists change; MFFU reversed its bot ban
  in July 2025) and Apex's bot policy; directory pages for names not in the repo (10FOUR, Hong Kong, founded 2026, is one).
- KILL on: Malaysia restricted, full automation banned, not CME futures, closed. A survivor gets a register entry and is
  priced exactly as Stage A (own addendum, written before its figures).

## Records
Output `docs/jx_runs/propsearch10_20261215.txt`; ledger, CANDIDATES and NOTES_JX rows. A PASS is re-run once (identical) and
goes into Jx's one batched question with its $/yr; nothing is bought.
