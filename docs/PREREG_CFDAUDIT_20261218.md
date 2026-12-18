# PREREG CFDAUDIT (2026-12-18): is the CFD shortlist's high ROI a bug?

**Question (Jx: "the ROI is very very high, I don't want it to be just a bug overinflating the value").** Do the CFD
shortlist figures (docs/CFD_EA_SETUP.md, "Settings after CFDIMPROVE") survive (a) pessimistic fills, (b) a bad-tick check,
and (c) a plain-arithmetic sanity check of where the money comes from?

Already done before this test (not repeated): independent replay written from the rules matched the firm simulator to the
dollar (CFDVERIFY V1); random-direction coin flip (V2); never-used years NQ 2013-15, ES/YM 2010-15, RTY (CFDSCALE);
real US100 CFD prices 2024-26 = 104% of NQ (CFDVERIFY Addendum C partial). No look-ahead: the stop uses the median range of
the 20 *previous* days (`rolling(20).median().shift(1)`).

**Code read before this test (desk check, 2026-12-18):** the fill walker fills stops exactly at the stop price even when a
1-minute bar opens beyond it, fills targets when the bar's high/low merely touches the target, and enters at the signal
bar's close with no entry slippage. Those are the three places the figures can be optimistic. The prop-account simulator
(`firm_sim`) books losses at breach, pays only positive closed balance, removes the paid balance, charges a fee per
account; no bookkeeping error found.

**Programs and settings (frozen, as adopted in CFDIMPROVE / Addendum A; per-program choice file cfdfirms3_choice.txt):**
Finotive 1-Phase Pro, Finotive 1-Phase, Hola Prime 1-Step Fly (+20% fee), FundingPips 1-Step Flex (eval 1.5%), FunderPro
Classic (eval 1.5%; CFDIMPROVE engine, not the CFDRULES6 news variant), WSFunded Ultra (H2 hold, eval 1.5%), Funded Squad
1-Step Lite (H2 hold). Funded risk 1%. Data NQ 1-minute, windows 2016-20, 2021-23, 2024-26, plus 2013-15.

**Decision times:** unchanged from CFDIMPROVE (direction and entry at the close of the entry bar; stop/target fixed at
entry; exits from later bars only; account state from closed trades only).

## Variants (each adds to the previous one)
- **A0 control:** must reproduce CFDIMPROVE 2024-26 $/yr exactly (39,806 / 36,102 / 29,080 / 22,896 / 29,233 / 37,646 /
  20,220). A mismatch stops the test until explained.
- **A1 stop gaps:** if the bar that hits the stop (or the 1st-minute check of the hold rule) opens beyond the stop, the
  exit is at that bar's open.
- **A2 + stop slippage:** every stop exit a further 0.01% of price worse (~2 NQ points today).
- **A3 + targets must trade through:** a target fills only when the bar goes 0.25 points beyond it.
- **A4 + entry slippage:** entry 0.005% of price worse (~1 point). A4 is the "everything pessimistic" figure.
- **A5 bad-tick check (on A4):** a target hit whose bar range is > 8x the median 1-minute range of that day's post-entry
  bars is counted as a stop instead. Report how many trades this touches.

## Sanity checks (report only)
- **S1 own money:** the same trades on a plain $100K account at 1% risk, no firm: $/yr and worst drawdown per window.
- **S2 where the money comes from:** per program in 2024-26: accounts bought/yr, payouts/yr, average payout, and
  (payouts / split) divided by the S1 own-money profit.

## Reading (fixed now)
Per program, 2024-26 $/yr under A5 vs A0:
- >= 60% of A0 and 2013-15 >= 0: **robust to fills** (figures stand, quote A5 as the cautious figure);
- 30-60%: **fill-sensitive** (quote A5; the demo must measure real slippage before buying more than one account);
- < 30% or <= 0: **OUT until the demo shows real fills** match A0.
No program is promoted by this test; it can only lower or remove.

Costs, windows and firm rules are those of CFDIMPROVE. Failures recorded once; the figure set adopted afterwards is re-run once.
