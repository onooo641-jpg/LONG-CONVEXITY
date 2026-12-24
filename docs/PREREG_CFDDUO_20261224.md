# CFDDUO (24 Dec 2026): more CFD firms, and more profit with less capital (Jx)

## Search first
- Every plan rule table on consistry.com (502 plans, 92 firms) and every firm name on propfirmstats.com was compared with this repo (`docs/jx_runs/cfdplans_20261224.txt`). Plans with a loss limit at least as big as the
  target that were not priced before: **out at Stage 0** Lark 1-Step Max (no MT5; one trade losing over 1% is a breach), Alpha Funded 1-Step Lite and Evertrader (bots banned), Fintokei StartTrader (Malaysia not accepted), Propanium
  Boost (3% daily profit cap), FunderBlu and OneFunded (bots banned), TopTier Flex (2% daily profit cap), Funded Friday (bots banned), SGB (Iran).
- **Free competitions** (never tested before): Audacity, FundingPips and OneStopProp ban bots in them, FundedFast runs on its own app and ranks by consistency, Pipster has no MT5. Audacity's current leader is up 325% on $100K: out of reach at our risk. KILL at Stage 0.
- **BrightFunded Trade2Earn** (official page): 0.2 tokens per $100,000 traded on indices, win or lose, challenge and funded. Prices only in the dashboard. Program totals: 175,000 tokens earned, 250 free evaluations redeemed, so at most about
  700 tokens each on average. The bot trades about $0.8M one way a day: 400-800 tokens a year. A free bonus of perhaps one evaluation a year; nothing to test.

## Part A: two firms never priced (rules from review sites; own sites not reachable here, so never better than "waiting")
| Plan (100K) | Fee | Target | Daily / max | Funded |
|---|---|---|---|---|
| Evercrest 1-Step Standard | $479 (35% code exists) | 10%, 3 days | 4% / 6% static | every 14 days, 80%, min 1%, fee back after 4 payouts |
| Evercrest 2-Step Plus | $779 | 8% + 5%, 3 days | 4% / 10% static | same |
| TopTier (TX3) Pro Challenge | $499 assumed | 10% + 5%, 3 days | 5% / 10% static | on demand (weekly here), 80%, min 2%, best day <= 30%, no trades around news |
Index leverage not published: sizing 4 and 8. Setting search and pass bar exactly as `cfdswap_20261224` (risk on 2016-23 at +1; pass = 2024-26 at +1 >= $10K, >= 2x cash, losing <= 10%, 2016-23 >= 0, still positive at +2).
Known problem at Evercrest: sources disagree on whether bots are allowed, and one review found its terms, price page and help pages contradict each other with the binding agreement unpublished.

## Part B: one Lucid Flex 50K with Z next to the small CFD start
Why: all CFD accounts take the same trade; Z is another signal at another kind of firm, with small fees (about $80 a try). Jx plans to run Lucid anyway.
**Data:** Z's trades (Lucid's rules, $1,300 risk, as the published figure) taken from the **same source weeks** as each CFD history, moved by the same days. Check first: one Lucid account gives $6,367/yr (2024-26) and $2,205 (2016-23) before
$588/yr CrossTrade and currency cost; published 5,938 and 1,513. Lucid costs here: $49 a month while the slot is open, 2% currency cost as everywhere (repo's FX), first fee paid at purchase. The slot re-buys itself; it closes for good if cash cannot pay a fee.
**Plans** (base = adopted plan with the leftover rule; a Lucid payout counts as a payout):
- L1: Lucid from day one if at least $160 is left after the FundingPips purchase; otherwise after the first payout.
- L1r: the same, but only if the cash left also covers one more FundingPips account of the start size.
- L2: Lucid alone until its first payout (or its slot closes); then the present plan.
- L3: Lucid as the second account, right after the first payout.
- L4: Lucid last, after the four CFD accounts are open.
**Known at each decision:** cash, list prices, own accounts' state. **Choice per start** ($500, $1,000, $1,500, $3,000, $5,000) on 2016-23, seed 1, +1: lowest big-loss share among plans whose median first year is not below the present one's.
Because Z's edge exists only from 2021 (known, #869), a second reading is printed as information: the plan with the lowest big loss on 2024-26. It decides nothing.
**Adopt for that start** if on 2024-26 seed 1 and both pools with seed 2 the big-loss share is never higher and the median first year never lower, and on average big loss falls at least 3 points or the first year rises at least 10%. Passed plans are re-run.

## Results A and B (24 Dec)
- **A:** Evercrest passes on numbers at sizing 8 ($29.3K / $29.8K at +1 on about $7.1K cash) and barely at sizing 4 ($10.8K / $10.3K); TopTier Pro fails (10.5% / 29% losing). **Evercrest is not added:** sources disagree on bots and on whether it offers indices at all,
  the binding agreement is unpublished, and traders report refused payouts of $50,417 and about $107,000 (third-party reports, not verified). Payouts are praised in most Trustpilot reviews.
- **B: not adopted at any start.** Chosen on 2016-23 seed 1: L4 at $1,000, L3 at $1,500 and $3,000, present at $500 and $5,000. On 2016-23 seed 2 big loss rises: 34 -> 36%, 26 -> 30%, 8 -> 11%.
  On 2024-26 L3 helps on both seeds: $1,000 32 -> 28% and 30 -> 28%, first year 13.3K -> 25.0K and 13.2K -> 25.6K; $1,500 20 -> 16% and 16 -> 15%, 23.0K -> 31.8K and 23.3K -> 35.7K; $3,000 8 -> 4% and 8 -> 8%, 31.5K -> 36.5K and 29.7K -> 38.8K.
  Starting with Lucid (L2) is far worse at every start below $5,000; Lucid from day one (L1) is worse at $500 and $1,000.

## Part C (written before running): is "one new account per payout" too slow?
A Lucid payout also unlocks the next CFD account, so part of L3's gain may be the faster unlocking. The unlock limit itself was never varied (CFDLEAN C varied order, reserve and full-size cash).
**Plans** (no Lucid, reserve 2x open fees and everything else as adopted): U2 = two new accounts per payout received; U9 = after the first payout no limit except the reserve.
Same choice and adoption rule as Part B, for every start. Also printed as information: L3 with Lucid's payouts not counted for unlocking (L3n).

## Result C (24 Dec, `docs/jx_runs/cfdduo_C_20261224.txt`): NOT adopted
2016-23 seed 1 chose the present plan at every start (among present, U2, U9). U2 / U9 raise big loss at $1,000 by 1-6 points and at $5,000 by 0-4 points for 10-30% more first-year profit from $3,000 up.
L3n (Lucid's payouts not counted) keeps most of L3's gain on 2024-26 (first year 20.7K / 22.3K at $1,000 against 25.0K / 25.6K, big loss the same 28%), so the gain is mainly the second signal, not faster unlocking.
