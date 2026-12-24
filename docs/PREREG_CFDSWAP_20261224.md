# CFDSWAP (24 Dec 2026): does a cleared firm sell a better plan than the one we picked?

Jx: "Find more cfd firms and ways to improve profit". Copies at one firm and new small firms failed; swapping the PLAN at a firm that is already cleared adds no new firm risk.
One account per plan slot: a winner REPLACES the present plan (WSFunded bans copying between funded accounts; copies at one firm failed CFDBIG Addendum E).

## Desk check before this test
- WSFunded Instant Pro ($55K/yr, "rules incomplete"): OUT. Official FAQ (24 Dec): "EAs or cBots cannot be used on Instant plans (Standard / Pro)"; 15% best day.
- Velaris Markets Instant (Dec 2026: 4% static loss, no target, $2,200 for $50K): OUT on arithmetic and trust. The fee exceeds the $2,000 loss room; unregulated; index leverage unread.
- Instant Funding IF Evolve: 40% best-day rule and 1:5 funded indices (third party): OUT. Alpha Direct: EAs disabled: OUT. Maven, MyFundedCapital, Upside Funding: best-day or bot rules: OUT (as before).
- E8 Zero: no MT5: OUT. No other new launch found in seven searches; the three comparison sites list no name the repo lacks.

## Candidates ($100K; source)
| Candidate | Fee | Challenge | Funded | Sizing | Replaces |
|---|---|---|---|---|---|
| WSFunded Stellar (official FAQ + new-traders page + blog) | 659 (list; 629 shown) | 8% then 5%, 4 days each, 4% daily, 12% static | 4% / 12%, first review 30 days, then 15, 80% | 4 (indices 1:10) | Ultra |
| WSFunded Rapid (official FAQ) | 529 | 10%, 4 days, 4% / 6% static | same, first 30 then 10 days, 80% | 4 (1:10) | Ultra |
| WSFunded Power (official FAQ) | 9.99 + 540 on passing | 6%, 4 days, 3% / 6% static | 3%, 6% trailing on balance (no lock), 14 days, 20% best day, 3 days of 0.5%, 80% | 4 (1:10) | Ultra |
| FundingPips 2-Step Standard (third party) | 652 | 8% then 5%, 3 days each, 5% / 10% static | same, 14 days, 80% | 20 / 5 as the present plan | 1-Step Flex |
| FundingPips 2-Step Flex (third party) | 555 | 10% then 8%, 1 day, 4% / 12% static | same, 14 days, 80% | 20 / 5 | 1-Step Flex |
| Finotive 2-Step (third party) | 595 | 7.5% then 5%, 2 days of 0.5% each, 4.5% / 9% static | same, 7 days, 2 days of 0.5%, 80%, strikes as 1-Phase | 10 | 1-Phase |
| Finotive 2-Step Pro (Terms, third party) | 744 | 7.5% then 5%, 5% / 10% static | Pro engine of FINPRO | 10 | 1-Phase Pro |
| FXIFY Two Phase Classic (third party) | 549 | 5% then 10%, 4 days, 4% / 10% static, daily on balance | same, 14 days, 25% best day, 80% | 4 | Pay Later 200K |
| Blueberry Instant Elite (official guide; price third party) | 2,800 | none | no daily, 10% trailing on equity to the start, 14 days, 5 days of 0.5%, 80%; skip news days | 4 (1:10) and 8 | Flex 1-Step |

Stellar's page shows 4% daily in the table and the blog but "5%" in one sentence: 4% is used. The new-traders page may be older than the home page, which does not list Stellar: **on sale = to be checked**.

## Rule, data, costs
Bot unchanged (OD575 f0.125 k8, one US100 trade a day, flat 15:55, closes at the challenge target). Engine and basis of `allfirms_20261223` (200 resampled histories, 2016-23 and 2024-26, cost 0.0075% + 0/+1/+2 points).
Risk grid: challenge 1 / 1.5 / 2%, funded 0.5 / 0.75 / 1 / 1.25%. Caps: WSFunded Power 1% (1% per idea) ; WSFunded others 2%; FundingPips funded 0.9% replaces 1 and 1.25 (strike trigger 1%); Blueberry 1.25% (1.5% hard limit).
Trailing plans keep part of the profit in the account at each payout, otherwise the floor sits on the balance: Elite 5% of size, Power 3% (fixed now, not tuned).
Choice: highest mean on 2016-23 at +1 point (60 histories). 2024-26 is never used to choose.

## Verdict
PASS as an account: the usual CFD bar at +1 (2024-26 mean >= $10K, >= 2x median cash, <= 10% losing histories, 2016-23 >= 0, > 0 at +2).
SWAP only if it passes AND beats the present plan (same basis, adopted settings) by at least 10% in both pools at +1 and on 2024-26 at +2, with median cash at most 1.5x.
A swap also needs a second replay written without the shared engine (within 5%), an identical re-run, the 22-point rules gate, and presets.

## When each input is known
Direction, stop: at 09:35 (previous 20 sessions, first five minutes). Size: phase of the account before the entry. Target close: live price against the balance before the trade. Payout: closed balance, days and best day so far.
News days: published calendar. No trade dropped or merged by a later outcome.

## Result of the plan test (24 Dec, `docs/jx_runs/cfdswap_20261224.txt`)
No swap. WSFunded Stellar passes as an account but earns 0.40x of Ultra (indices 1:10 hold the size back); Rapid 0.35x; Power fails. FundingPips 2-Step Standard / Flex earn 1.01x / 0.96x of the present plan with more cash. Finotive 2-Step and 2-Step Pro 0.96x.
FXIFY Two Phase Classic and Blueberry Instant Elite fail. The plans in use stay.

# Part 2, SIZE CAP (written before running, 24 Dec)
The bot caps a position at 0.4 x index leverage. That factor comes from AIFO's rule (more than 40% of margin in one instrument is gambling) and was used at every firm; Blueberry already runs at 0.8 (CFDRESCUE2).
Question: what does a cap of 0.6 or 0.8 x leverage earn at the other firms where the cap binds?
- Accounts and caps: WSFunded Ultra (1:20) 12, 16; Stellar (1:10) 6, 8; Rapid 6, 8; BrightFunded (1:20) 12, 16; FXIFY Pay Later 200K (1:10) 6, 8; FTMO Swing (1:15) 9, 12. FundingPips, Finotive (published 12.5x notional limit), Venus: not binding or already at the limit.
- Risk grid per cap: challenge 1 / 1.5 / 2% (FXIFY, BrightFunded up to 1.5%; FTMO 0.75 / 1%), funded 0.5 / 0.75 / 1 / 1.25% (FXIFY up to 0.75%, FTMO 0.75 / 1%). Choice: highest mean on 2016-23 at +1 (60 histories), cap included. 2024-26 never chooses.
- Bigger positions suffer more from bad fills, so the comparison also runs at +3 points.
- **Better** = at least 10% above the account's present setting in both pools at +1 and on 2024-26 at +2, not below it at +3 (2024-26), median cash at most 1.5x, and the usual CFD bar.
- **Adopted only where the firm publishes a number and we stay under it.** WSFunded: at most 70 index lots per idea on $100K (official FAQ) and 2% risk per idea; at 16x and an index of 25,000 that is 64 lots of contract size 1.
  FXIFY, FTMO and BrightFunded ban "overleveraging" without a number: their results are information for Jx, not a setting.
- A setting that is adopted needs a re-run, a second replay without the shared engine (within 5%), and a preset change (InpMaxLev only).

**Part 2 first run (24 Dec, `docs/jx_runs/cfdcap_20261224.txt`, repeat identical).** Better by the rule: WSFunded Ultra 12x (1.43x) and 16x (1.59x), Stellar 8x (1.14x), BrightFunded 12x (1.33x). FXIFY 6x / 8x (1.74x / 2.07x) and FTMO 9x / 12x (1.5x) earn more but need 1.5-1.75x the cash.
The second replay first differed by 8-31%: it kept trading full size after the target until the 4 minimum days were done. The bot stops at the target and the missing days are filled with one tiny trade each (2_BOT_SETUP, as at FTMO).
Corrected to that: all 24 cells within 0.5% (`docs/jx_runs/cfdcap2_20261224.txt`).

## Addendum (24 Dec, before running): WSFunded's 60-second rule at the bigger cap
WSFunded bans trades under 60 seconds, so the bot acts on no stop or target in the first minute. That was never in this engine, and a first-minute move beyond the stop costs more at a bigger cap.
Test: the same WSFunded cells with the hold (2024-26: tick rows with h2 = 1; 2016-23: 1-minute bars, exit at the first bar's close if it is beyond the stop or target), caps 8, 12, 16 (Ultra) and 4, 8 (Stellar), risks 2% / 1.25%.
Adopt the bigger Ultra cap only if, all with the hold, it is at least 10% above 8x in both pools at +1 and on 2024-26 at +2, not below at +3, cash at most 1.5x. **If both 12x and 16x pass, 12x is adopted** although 16x earns more: it uses 60% of the margin instead of 80%.

**Hold result (`docs/jx_runs/cfdcap3_20261224.txt`, repeat identical):** 12x 47,540 / 43,657 / 37,789 / 34,120 (+0 to +3), 1.45x / 1.46x / 1.49x of 8x, 2016-23 1.20x, cash 1.17x; 16x 1.58x. Both pass; second replay within 0.5%.

## Check before adopting (24 Dec, written before running): "minimum profitable days: 4"
The home page's plan box says 4 minimum *profitable* days; the help pages say 4 trading days per phase. Price the worse readings with the hold: (a) 4 days of at least 0.5% profit in each challenge phase, (b) the same plus 4 such days for every payout.
Under each, 12x must still be at least 10% above 8x at +1 in both pools, or the cap stays at 8x.

**Result (`docs/jx_runs/cfdcap4_20261224.txt`): FAIL by this rule, the cap stays at 8x.** 12x against 8x at +1 (2024-26 / 2016-23): trading days 1.45x / 1.20x; (a) 1.42x / 1.09x; (b) 1.38x / 0.98x.
Level at +0 / +1, 2024-26, 8x: 33,943 / 30,160 as modelled, (a) 28,520 / 24,120, (b) 19,278 / 15,903. So the wording also decides the present figure.
Evidence for trading days: the Ultra help article, the FAQ's Ultra spec and the help site's challenge list; the 0.5% profitable-day rule is spelled out only for Instant and one-phase funded accounts. Against: the shop's plan box.
Conditional: 12x if the account's own dashboard counts trading days. The preset and the table were changed to 12x before this check and changed back.
