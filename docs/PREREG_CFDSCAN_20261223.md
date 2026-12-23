# CFDSCAN: firms overlooked by earlier lists (Jx: "Go on dont stop", 23 Dec 2026)

`scripts/planscan_20261223.py` lists every saved plan whose loss limit is >= 0.8 x the total target. Of these, two firms had been set aside without reading the right product:
- **UZO (uzo.com)**: killed 15 Dec as a futures firm with no NinjaTrader route; its **CFD** side was never read. MT5, "Expert advisors, trading bots ... permitted" with own settings, indices 1:60, Malaysia not in its restricted list (all official, saved pages).
- **Carrot Funding**: filed as crypto-only; its site now lists indices. Own terminal, bots reported not allowed, so entries by hand.

## Rules used
UZO CFD 100K (help 18698783, 15519439, 15519530, 15932220; prices and caps from review sites):
| Plan | Price now | Target | Daily / max | Funded payout |
|---|---|---|---|---|
| One Step | $200 | 6% | 3% / 6% trailing on equity, locks at start | from 1%, best day <= 20%, on demand, 90% |
| Two Step | $199 | 6% + 4% | 4% / 8% static | same |
| One Step Flex | $384 | 9% (help; site says 7%) | 3% / 6% trailing | from 3%, 4 days >= 0.5%, every 14 days, no best-day rule, 80% |
| Two Step Flex | $356 | 6% + 4% | 3% / 6% trailing | same as One Step Flex |
- Each payout at most $1,500 / 2,200 / 3,000 / 4,000 (then 4,000); profit above it is treated as lost. Flex caps unread: same assumed.
- "Passing on one or very few trades" is banned: every phase takes at least 5 trading days here. Single-trade loss limit 1.5% (Flex funded) / 3%: cells above 1.25% funded risk are not used.
- Sizing 24 (0.4 x 1:60) and 4 (a review reports hidden lot caps). Best-day plans with and without a day cap of 20% x 6%.
Carrot 100K (rulebook): 1-Phase $799, 10%, 4% daily / 8% static; 2-Phase $699, 5% + 10%, same; funded 4% / 8% trailing that locks at the start with the first payout, on demand, 80%, no best-day rule; leverage 5x (sizing 5). Kill-only (no bot).

## Test
As CFDPAP: setting on 2016-23, risk grid on 2016-23, then 2024-26 ticks. Pass: ticks >= $10K/yr, ratio >= 2, 2016-20 and 2021-23 >= 0. A UZO pass must also hold at +2 points in both phases and at the list price (5x, "80% off" may end).
UZO trust flags to report with any result: several payout-refusal reviews, a cap one reviewer says was not disclosed, terms that call it a simulation service and not a prop firm.

## Results A (23 Dec)
UZO: all 12 cells lose or earn < $2K/yr even after the risk search (payout ladder starts at $1,500). Carrot: best $2,293/yr on $7,215, 2016-20 negative. **Both FAIL.** No ticks needed.

## Addendum B (written before running): four firms never seen before
Found by comparing 294 names in saved directories with this repo. Sites can't be opened from here (network block), so rules come from web search quoting the firms' pages (O) or reviewers (R). Everything below is "rules from search": a pass is only provisional.
| Plan | Fee | Targets | Daily / max static | Funded | Open points |
|---|---|---|---|---|---|
| Eleonex Static Flex 2-Step 100K | $429 (O) | 10% + 5% (O; a second table on the page says otherwise) | 5% / 10% (O) | every 14 days, 80%, no best-day rule on 2-step (R), fee back with first payout, 5 profitable days in phase 1 and 3 per payout at >= 0.5% (R) | bot needs prior approval (R); cTrader/TradeLocker; index commission 0 (R) |
| Eleonex Static Prime 2-Step 75K | $380 assumed | 8% + 5% (R) | 6% / 12% (R) | same; no news trades when funded | same |
| Hex 2-Step Classic 200K | $921 list, ~$368 on sale (R) | 6% + 4% (O) | 4% / 8% (O) | every 14 days, 90%, no best-day rule (R); closing at 2% floating loss, so funded risk <= 1.25% | site and review disagree on targets: 8% + 4% also priced; PropFirmMap grade D |
| Institutional Funding 2-Step 100K | $420 (R) | 10% + 8% | 5% assumed / 10% | every 14 days, 80% assumed | bot and best-day policy unread |
| Institutional Funding 1-Step 100K | $620 (R) | 10% | 4% / 6% | same | same |
| First Fund Club Two Step 100K | $500 assumed | 10% + 5% (O) | 4% / 8% (O) | first any time then every 30 days (R), 75% (R) | own strategies allowed (R); cap unpublished |
Sizing 4 and 12. Same pass bar. Ticks then the stress S0-S10 of `scripts/cfdpap_20261223.py` for any candidate.

## Addendum C (written before running): Hex at its real index leverage
PropFirmMap: Hex indices 1:20 in the challenge, **1:10 funded**, $0 index commission. So sizing 8 (challenge) / 4 (funded). The lev12 rows are void for Hex. Risks: 1.5% challenge; funded 0.5% (as lev4) and 0.75%. Setting: the bot's (OD575 f0.125 k8). Prices $368 and $921; targets 6+4 and 8+4. Stress S0-S10 as before; the decision row is S10 (+2 points and payouts <= 5%).

## Addendum D (written before running): Institutional Funding at its listed terms
PropFirmWay: 2-Step $420, 10% + 8%, 4% daily / 10% static; Standard 2-Step $550, 10% + 6%, 5% / 10%; 70% split, 7 minimum days per phase, 5 days before a payout. Batch 33, sizing 4 and 12, risk grid, ticks, stress (S7 = 70% is now the base).

## Results B-D (23 Dec)
- **Hex 2-Step Classic 200K, real leverage (8 challenge / 4 funded), bot setting, 2024-26 ticks:** funded risk 0.5%: $37,695/yr on $2,208 (targets 6+4) or $34,341 on $3,680 (8+4); S10 (+2 pt, payouts <= 5%) $22,929 / $22,486; at the $921 list price $34,997 / $30,871. Risk 0.75%: $42,266 / $37,851. $6/lot fails in 2016-20 (index commission reported as $0). **Passes the numbers; NOT adopted:** rules come from search, Malaysia unconfirmed (its list has 22 countries, 4 seen), Trustpilot 3.1 (39 reviews) with several payouts refused or accounts closed right after the first request, PropFirmMap grade D. If every account closed after one payout (S9: $14,056, 32 accounts x $368, 9 payouts) it still breaks even with about 23% of those payouts honoured.
- The first grid/tick rows for "Hex ... lev4" ($28,167) used that cell's own entry setting (f0.15 k6); the stress rows use the bot's setting and are the ones quoted.
- **Eleonex:** Static Flex 100K $10,966 (sizing 4) / $9,033 (12), 2016-20 negative at +1/+2 points; Static Prime 75K $9,778 / $13,559, passes only with 1:30 index leverage and fails at +2 points. **FAIL** (also: bot needs prior approval; cTrader/TradeLocker only).
- **Institutional Funding** at its listed terms: 2-Step $8,238 / $17,569, Standard 2-Step $7,763 / $22,703 (sizing 4 / 12); fails at +1 point in 2016-20 and needs unread 1:30 leverage and bot policy. **FAIL.**
- **First Fund Club** Two Step: $6,075 / $12,851 on bars, 2x cash or 2013-15 fail. **FAIL.**

## Desk check of the last unseen names (23 Dec, from web search)
Out: Bridge Funded (Trustpilot 2.0, non-payment complaints; DXtrade), SFX Funded (best day 15-25%; sources disagree on bots), JoinX Capital (own web platform; funded gain capped at 4% a day). The Upside Funding (8% + 5%, 4-5% daily / 8% static, Match-Trader only): the MT5 bot can't run there, so not priced. Axion Funded, BloomFunded, Traders Launch: no rules found.

## Addendum E (written before pricing, 23 Dec): Atlas Funded evaluations, batch 34
Why now: round 4 (Addendum H of CFDFIRMS4) priced only Atlas Instant, because the 1-Step / 2-Step cards did not render, and stopped on the unpublished "Protector" value. Both are now readable
(saved atlasfunded.com pages of December, plus search extracts of help.atlasfunded.com): **the Protector closes all trades when net open loss reaches 2% of the start balance on a funded account (split 50% after; second time = breach)**, and it does not apply in the evaluation.
| Program | Fee (45% code / list) | Targets | Daily / max | Funded |
|---|---|---|---|---|
| 2-Step 100K | $244 / $443 | 8% + 5%, 3 days >= 0.5% each | 5% / 10% static | 90%, first payout 14 days after funding then every 14, 5 days >= 0.5% per payout, no best-day rule, no cap found, fee back at 3rd payout |
| 2-Step 200K | $449 / $816 | same | same | same |
| 1-Step 100K (price unread: 2-Step price assumed) | $443 | 10%, 3 days | 4% / 7% static | same |
| Access 200K | $5 + $945 at pass | 3% | 5% / 10% trailing equity | 3% / 6% trailing equity, 100K best day 20%, first 28 days |
Leverage: indices 1:20 evaluation, 1:10 funded (docs page via search), so sizing 8 and 4; the grid also runs 4 throughout. Protector: funded risk per trade above 1.5% is not allowed in the grid cap (one stop must stay clear of 2%).
Steps, choices and pass bar as in this file: setting and risk chosen on 2016-23, 2024-26 ticks, then stress S0-S10 with the bot's own setting. **Verdict cell = list price, sizing 4, S2 (+2 points) and S6 (payouts <= $10,000) must both pass.** Known when: all inputs at 09:35 NY.
Compliance facts (terms, trading rules): EAs allowed with no approval on the rules page, but terms 5.1 says "ask before you rely on one"; copying between an Atlas account and an account at another prop firm is banned **even when both are yours**; profit of trades opened or closed within 5 minutes of red news is removed (funded); trades under 3 minutes lose their profit (funded); country list unread.

## Result E (23 Dec): Atlas 2-Step 200K passes on numbers, NOT adopted
Verdict cell (200K, list $816, sizing 4): ticks 2024-26 $31,555/yr on $1,632; S2 $14,940 (2016-20 $94); S6 $23,136: **both pass**. Repeat run identical. 100K fails S2 (2016-20 -$106). 1-Step 100K and Access fail S2 or C1 (Access: cash $6.7K, ratio 1.7).
Fails at $6/lot commission (S3: $6,615, 2016-20 -$7,504; index commission unread, one directory gives $3/lot for forex), with a 3% trailing funded limit (S8), and at one payout per account (S9 $9,954, just under the $10K bar).
Not adopted because: (1) many refused-payout reports in its reviews (one-sided rule, "gambling style", IP), about 34% one-star in one summary; (2) it bans copying trades to another prop firm even between own accounts, so the same bot cannot run at FXIFY and Atlas; (3) Malaysia and index commission unread. Listed in Jx's part C.

Follow-up (23 Dec, search extracts, third party): tradingpilot.com lists 9 banned countries without Malaysia and $0 index commission; Atlas's blog says $3/lot without naming the asset. help.atlasfunded.com/prohibited-practices (official) confirms the cross-firm copy ban "even when both accounts are yours", by tool or by hand. Status unchanged: passes on numbers, not adopted.

Correction (23 Dec, Jx asked): Atlas terms 5.1, saved copy: "Copying trades between an Atlas Funded account and an account at another prop firm, in either direction and by any method, even when both accounts are yours." It bans copying; it does not say whether one EA deciding independently on each account is copying. Reason (2) above ("the same bot cannot run at FXIFY and Atlas") was too strong: it is an unresolved payout risk.
Same point at the others (official pages, saved): FXIFY allows copying out to other accounts, copying in needs a 30-day statement and approval; Finotive allows the trader's own trades to be copied in from another prop firm (terms 7.10); FundingPips allows copying out, bans copying in; Venus: trade copiers between own accounts only (other firms not mentioned). So run the EA separately on each account and use no trade copier.

## Addendum F (before running, 23 Dec): firms whose loss limit is as big as the target
Search by the shape that wins. Facts are search extracts of each firm's own site (sites blocked here).
**Desk outs:** Alpha Trader Firm 1-Step Lite (bots banned at every stage), Top One Trader 2-Step PRO v2 (EAs only during the challenge), Funding Your
Trades (EAs only in the challenge; 30% best day), AquaFunded 2-Step Elite (Malaysia: instant accounts only, $50K total; no VPS), FunderBlu
(5 funded days of 0.5%, split cut after 1% floating loss, open loss limit 2%), Orion Funded Nova (autonomous bots banned, 20% best day), TradePath (6% limit).
Funded Daily: no rules found anywhere.
**Batch 35:**
| Program | Rules used | Unread |
|---|---|---|
| FundedChartstead Elite One-Step 100K | 8% target, no daily limit, 10% static, 3 days; every 14 days, 80%; EAs allowed | price ($600 assumed; "from $55" for the smallest), index leverage, Malaysia |
| Dolvero 2-Step 100K | 10% / 5%, 5% daily, 10% static, 5 days a phase; every 14 days, 80%; $549 refunded with payout 2; 2% max risk per trade (cap 1.5%); EAs after a 24-48 h review | index leverage, Malaysia; news ban 30 min each side of red news unless the add-on is bought |
| Forex Funds Flow 2-Step 100K | 10% / 5%, 4% daily, 12% static, 3 days; every 14 days, 75% (a review says 65% at first: used 65%); EAs with approval; one funded 100K | price ($550 assumed), leverage, news rule |
Each at sizing 4 (index 1:10) and 8 (1:20). Same steps and bar as Addendum E; verdict cell sizing 4 at +2 points and payouts <= $10K.
A pass is not adopted before price, leverage, Malaysia and payout record are read.

**Addendum F result (23 Dec).** `docs/jx_runs/cfdscan6_{grid,ticks,stress}_20261223.txt` (bot setting OD575 f0.125 k8 in the stress file; the ticks file uses the programme's own Stage A setting for FundedChartstead sizing 8, hence $45,645 there vs $35,572).
- **FundedChartstead sizing 4:** $14,787/yr on $1,800; S2 $10,873 pass, S6 $14,787 pass, S1 $9,369 just under the bar, $6/lot fails. Sizing 8: $35,572 on $3,000, S2 $25,726, S6 $28,667.
  Verdict cell passes, **not adopted**: no reviews, company or payout record found; price assumed; leverage and Malaysia unread. No repeat run needed until adoption.
- **Dolvero sizing 4:** $10,883; S2 $5,359 with 2016-20 negative: FAIL. Its rules page caps indices at 10x while its table says 1:100; at 1:20 it would be $19,040 (S2 $13,199, S6 $14,784). Also bans "coordinated strategies across your own accounts".
- **Forex Funds Flow sizing 4:** $10,229; S2 $5,634: FAIL; sizing 8 also fails S2 and S6. Reviews report a 19-20 day outage with payouts unpaid (Jul-Aug 2026).
