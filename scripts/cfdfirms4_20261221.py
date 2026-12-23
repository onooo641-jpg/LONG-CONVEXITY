"""CFDFIRMS4 (docs/PREREG_CFDFIRMS4_20261221.md): new CFD firms on the CFDFIRMS3 executable, same grid, choice and gates.

    CFDF4_BATCH=1 uv run python -u -m scripts.cfdfirms4_20261221 | tee docs/jx_runs/cfdfirms4_b1_20261221.txt
    CFDF4_BATCH=1 VMODE=rerun ...   # re-run of the saved choice (PASS programs must match)
"""
from __future__ import annotations

import os

import scripts.cfdfirms3_20261217 as F3
from scripts.cfddeep_firms_20261217 import K, ev, fu

# name -> (rules, index leverage used for sizing, risk per trade, source note). Rules from official pages read in
# data/public/prop7_render_cfd82...json.gz (render 2026-12-21).
BATCH = {
    "1": {
        # aifo.com/challenges/two-step-challenge (fee, 8%/5%, 5% daily, 10% static, 3 days, biweekly 80%),
        # aifo.com/faq/what-products-and-leverage (2-Step indices 1:50), restricted-trading FAQ (>40% margin in one
        # instrument = gambling): sizing leverage 0.4 x 50 = 20.
        "AIFO 2-Step 100K": (dict(size=K, fee=449.0, evals=[ev(.08, .05, .10, min_days=3), ev(.05, .05, .10, min_days=3)],
                                  funded=fu(.05, .10, ("every", 14))), 20, .01, "official; lev 0.4 x 1:50"),
        # aifo.com/challenges/one-step-challenge ($489, 10%, 3% daily, 6% static, 2 days, biweekly 80%); "other account
        # types" indices 1:10 -> 0.4 x 10 = 4.
        "AIFO 1-Step 100K": (dict(size=K, fee=489.0, evals=[ev(.10, .03, .06, min_days=2)],
                                  funded=fu(.03, .06, ("every", 14))), 4, .01, "official; lev 0.4 x 1:10"),
    },
    "2": {
        # Addendum D. octofunded.com 2-Step table and rulebook (render data/public/prop7_render_cfd85amx_n24.json.gz):
        # 100K step 1 10%, step 2 5%, 5% daily, 10% static (floor 90% of initial, never moves), 3 days per phase,
        # no consistency, funded first payout after 14 days then weekly, 80%, fee refunded with the 1st payout,
        # leverage 1:100 on every program; list price $688 (sale $529). Sizing leverage 0.4 x 1:100 = 40 is not used:
        # 20 as for AIFO 2-Step (margin rule unknown). FLAGGED: EAs run "on the platform or through the OctoFunded
        # Robot API"; MT5 only under "other platforms"; Malaysia list (Terms) not read.
        "Octo 2-Step 100K": (dict(size=K, fee=688.0, refund_after=1,
                                  evals=[ev(.10, .05, .10, min_days=3), ev(.05, .05, .10, min_days=3)],
                                  funded=fu(.05, .10, ("every", 7))), 20, .01, "official; flagged (platform, Malaysia)"),
    },
    "3": {
        # Addendum F (render data/public/prop7_render_cfd86ftm_..._cfd86plu.json.gz, 2026-12-22). Fees at list price.
        # FTM 1-Step Nitro 100K: $622 list, 10% target, 4% daily, 6% "trailing lock" (read: trails, locks at the start
        # balance), funded 45% consistency, 5 days, on-demand, min reward 1%, fee bonus with the 3rd reward, funded
        # leverage 1:20 (2nd column), 80% (up to 90%) less Rise 2%. Eval 50% consistency NOT modelled (optimistic).
        "FTM 1-Step Nitro 100K": (dict(size=K, fee=622.0, refund_after=3, evals=[ev(.10, .04, .06, trail=True, min_days=0)],
                                       funded=fu(.04, .06, ("ondemand", 5, 0.0, .01), split=.8 * .98, trail=True,
                                                 cons=.45, min_pay=.01)), 20, .01, "official; eval consistency not modelled"),
        # FTM 2-Step Plus 100K: $998, 8% then 5%, 4% daily, 10% static, 3 days per phase, funded 5 profitable days
        # >= 0.5%, on demand, 70% less Rise 2%; Shield: floating loss over 1% cuts the split -> risk 0.8% and a 1%
        # floating loss counted as a lost account (pessimistic).
        "FTM 2-Step Plus 100K": (dict(size=K, fee=998.0, refund_after=3,
                                      evals=[ev(.08, .04, .10, min_days=3), ev(.05, .04, .10, min_days=3)],
                                      funded=fu(.04, .10, ("ondemand", 5, .005, .01), split=.7 * .98, float_cap=.01)),
                                 20, .008, "official; Shield 1% floating rule -> risk 0.8%"),
        # Investabl 1-Step Ultra 50K: $559 list, 10%, 3% daily (day-start equity), 6% max, no best-day limit, 3 days,
        # payouts on demand after 3 profitable days, 80% less 3% payout fee, no refund, indices 1:20.
        "Investabl Ultra 50K": (dict(size=50_000, fee=559.0, evals=[ev(.10, .03, .06, min_days=3)],
                                     funded=fu(.03, .06, ("ondemand", 3, .005, .01), split=.8 * .97)), 20, .01, "official"),
        # Investabl 1-Step Pro 50K: $549, 8%, 4% daily, 8% max, best day 40% (eval; NOT modelled), rest as Ultra.
        "Investabl Pro 50K": (dict(size=50_000, fee=549.0, evals=[ev(.08, .04, .08, min_days=3)],
                                   funded=fu(.04, .08, ("ondemand", 3, .005, .01), split=.8 * .97)), 20, .01,
                              "official; eval 40% best day not modelled"),
        # WeGetFunded 2 Etapes 100K: EUR 498 + EUR 199 activation (x1.15 USD), 8% then 5%, 5% daily, 10% static,
        # 5 days, funded 30% consistency, payouts once a month (16th to month end) after >= 7 days, at most 50% of
        # profit, caps $2.5K / 3K / 3.5K (3.5K assumed after). Eval 40% consistency NOT modelled.
        "WGF 2-Step 100K": (dict(size=K, fee=573.0, activation=229.0,
                                 evals=[ev(.08, .05, .10, min_days=5), ev(.05, .05, .10, min_days=5)],
                                 funded=fu(.05, .10, ("every", 30), cons=.3, min_days=7, pay_frac=.5,
                                           caps=[2500.0, 3000.0] + [3500.0] * 200)), 20, .01, "flagged"),
        # Amadeux 2 Etapas 100K: EUR 449 (x1.15), phase 1 8% (phase 2 5% ASSUMED), 5% daily, 8% static, 4 days,
        # 80%, payouts 28 days then 14 (modelled every 14), 100% refund on the 1st, 1:100. Countries not read.
        "Amadeux 2-Step 100K": (dict(size=K, fee=516.0, refund_after=1,
                                     evals=[ev(.08, .05, .08, min_days=4), ev(.05, .05, .08, min_days=4)],
                                     funded=fu(.05, .08, ("every", 14))), 20, .01, "flagged"),
        # Eightcap One Phase 100K: $659, 10%, 4% daily (previous-day balance), 8% static, 5 days, 30% profit
        # distribution, 80%, 1:100. EA rule and payout cycle NOT read (14 days assumed).
        "Eightcap 1-Phase 100K": (dict(size=K, fee=659.0, evals=[ev(.10, .04, .08, min_days=5)],
                                       funded=fu(.04, .08, ("every", 14), cons=.3)), 20, .01, "flagged"),
        # QT Two 100K: $675 list, 8% then 5%, 4% daily, 8% max, funded 80% every 14 days, 4 days at +0.5%, 1% max
        # floating loss (risk 0.8%; breach counted as lost, pessimistic). EA rule NOT read.
        "QT Two 100K": (dict(size=K, fee=675.0, evals=[ev(.08, .04, .08), ev(.05, .04, .08)],
                             funded=fu(.04, .08, ("every", 14), min_days=4, float_cap=.01)), 20, .008, "flagged"),
        # FundedVerse EA 1-Step 25K (only size priced on the page): $227, 10%, 3% daily, 8% trailing on equity locking
        # at 96%, 30% consistency and 8 days (eval and each cycle; eval consistency NOT modelled), payout 21 business
        # days then every 14 (modelled 14), at most 3% of the account per cycle, 80%, no refund, margin <= 30% at 1:30.
        "FundedVerse EA 1-Step 25K": (dict(size=25_000, fee=227.0, evals=[ev(.10, .03, .08, trail=True, lock=-.04, min_days=8)],
                                           funded=fu(.03, .08, ("every", 14), trail=True, lock=-.04, cons=.3, min_days=8,
                                                     caps=[750.0] * 300)), 9, .01, "official"),
    },
    "3g": {
        # Addendum G: Investabl Pro 50K with its 40% best-day rule modelled (engine evals take "cons"): in the
        # challenge only, and in challenge + funded (funded best-day rule not stated on the page; conservative).
        "Investabl Pro 50K bd40": (dict(size=50_000, fee=549.0, evals=[{**ev(.08, .04, .08, min_days=3), "cons": .4}],
                                        funded=fu(.04, .08, ("ondemand", 3, .005, .01), split=.8 * .97)), 20, .01, "official"),
        "Investabl Pro 50K bd40 funded too": (dict(size=50_000, fee=549.0, evals=[{**ev(.08, .04, .08, min_days=3), "cons": .4}],
                                                   funded=fu(.04, .08, ("ondemand", 3, .005, .01), split=.8 * .97, cons=.4)),
                                              20, .01, "official; funded best day assumed"),
    },
    "5": {
        # Addendum H. atlasfunded.com Forex Instant (render data/public/prop7_render_cfd87atl_cfd87hyd.json.gz and
        # cfd85alp_n14): no evaluation; 50K card 3% daily ($1,500), 5% max trailing (EOD; read: locks at the start
        # balance); 5 trading days per payout, every 14 days, 90%; EAs allowed on funded; $100K list $635 ($349 with
        # the 45% code). The card's consistency is 20% on Instant Standard and none on Instant Zero; which of the two
        # the $635 card is was not readable, so both are priced. Index leverage not read (20 assumed). Countries not read.
        "Atlas Instant Zero 100K": (dict(size=K, fee=635.0, evals=[],
                                         funded=fu(.03, .05, ("every", 14), split=.9, trail=True, basis="balance",
                                                   min_days=5)), 20, .01, "flagged"),
        "Atlas Instant Standard 100K": (dict(size=K, fee=635.0, evals=[],
                                             funded=fu(.03, .05, ("every", 14), split=.9, trail=True, basis="balance",
                                                       min_days=5, cons=.2)), 20, .01, "flagged"),
    },
    "6": {
        # CFDFIRMS5 Addendum D. venusfunded.com home configurator ($100K 1-Step $450 list; render
        # data/public/prop7_render_cfd94ven.json.gz) and /faq (render c91cmcfunded_n22): 1-Step target 8%, daily 6% of
        # the initial balance below the higher of balance/equity at 17:00 NY (FAQ; site table says 7%, stricter used),
        # max loss 15% static on equity, no minimum days in the challenge, funded 5 trading days (per payout cycle,
        # conservative), payouts 14 days after the first funded trade then every 14 days, 95%, no consistency, 1:200
        # (sizing cap 20 as every firm). Fee refund at first scale-up not modelled. Commission not read ($0 here).
        "Venus 1-Step 100K": (dict(size=K, fee=450.0, evals=[ev(.08, .06, .15)],
                                   funded=fu(.06, .15, ("every", 14), split=.95, min_days=5)), 20, .01, "official; commission unread"),
    },
    "7": {
        # CFDFIRMS5 Addendum E. everfunded.com/challenges and /challenges/1-step (render c91bloomfunde_n23): 1-Step 100K
        # $915 list (site-wide 70% code -> $274.50, not used), 10%, 3% daily (00:00 server equity snapshot), 6% static,
        # 3 min days, funded 3% / 6% static, 80%, payouts every 14 days (first after 14), best day <= 35% of profit at
        # payout (payout gate, not a breach), fee refund after the 4th payout (not modelled), FX 1:30 (indices not
        # stated: sizing cap 12 = 0.4 x 30). Malaysia (Terms 13.2) and commission not read.
        "EverFunded 1-Step 100K": (dict(size=K, fee=915.0, evals=[ev(.10, .03, .06, min_days=3)],
                                        funded=fu(.03, .06, ("every", 14), cons=.35)), 12, .01, "official; Malaysia unread"),
    },
    "8": {
        # CFDFIRMS5 Addendum G. fundedright.com (render c95fundedrigh_n14): Two-Step 100K $450 RRP, 8% / 5%, 5% daily (vs prior
        # close, live equity), 7% static, indices 1:10 (sizing cap 4), 80%, no consistency (FX/CFD), EAs allowed on Two-Step.
        # Lock upon payout: floor moves to the starting balance at the 1st payout (floor_after_pay=0), so 3% is left in the
        # account at every payout (buffer=.03, pre-registered). Payout cycle not read: 14 days assumed. Platform cTrader/DXtrade.
        "Funded Right Two-Step 100K": (dict(size=K, fee=450.0, evals=[ev(.08, .05, .07), ev(.05, .05, .07)],
                                            funded=fu(.05, .07, ("every", 14), floor_after_pay=0.0, buffer=.03)), 4, .01,
                                       "official; cTrader port needed; payout cycle assumed"),
    },
    "9": {
        # CFDFIRMS5 Addendum G. wilsonblanccapital.com (render c95wilsonblan_n14): Two Step $100k ELITE $475, 8% / 5%, 5% static
        # daily, 7% static (8% option not used), indices 1:10 (cap 4), 80%, no consistency on funded, automation allowed
        # subject to the prohibited-trading policy, Malaysia listed among served countries. First payout on demand, then
        # bi-weekly: modelled as every 14 days. Lock upon payout as Funded Right (floor_after_pay=0, buffer=.03).
        "Wilson Blanc Two Step 100K": (dict(size=K, fee=475.0, evals=[ev(.08, .05, .07), ev(.05, .05, .07)],
                                            funded=fu(.05, .07, ("every", 14), floor_after_pay=0.0, buffer=.03)), 4, .01,
                                       "official; cTrader port needed"),
    },
    "10": {
        # CFDFIRMS5 Addendum H. cmcmarketsfunded.com (render c91cmcfunded_n23): Classic 100K $499 (8% / 5%, 5% daily on equity,
        # 10% fixed, 3 days per phase); Direct 100K price not captured, $599 assumed (10%, 4% daily, 6% fixed, 3 days).
        # Fee refunded at pass (modelled at the 1st payout). Rewards from $50 once every rolling 24 h, 80%, no consistency,
        # no best day, no profitable days; leverage 1:10-1:500 same price (sizing cap 20); Trader API, EAs and bots allowed.
        # Both routes "lead to the same reward stage", whose limits are not stated: primary = the tighter 4% / 6%,
        # context = 5% / 10%. Commission "applies" but is not published; restricted list not captured.
        "CMC Funded Classic 100K": (dict(size=K, fee=499.0, refund_after=1, evals=[ev(.08, .05, .10, min_days=3), ev(.05, .05, .10, min_days=3)],
                                         funded=fu(.04, .06, ("every", 1))), 20, .01, "official; commission unread; reward-stage limits assumed 4/6"),
        "CMC Funded Classic 100K (reward 5/10)": (dict(size=K, fee=499.0, refund_after=1, evals=[ev(.08, .05, .10, min_days=3), ev(.05, .05, .10, min_days=3)],
                                         funded=fu(.05, .10, ("every", 1))), 20, .01, "context: reward-stage limits 5/10"),
        "CMC Funded Direct 100K": (dict(size=K, fee=599.0, refund_after=1, evals=[ev(.10, .04, .06, min_days=3)],
                                        funded=fu(.04, .06, ("every", 1))), 20, .01, "official; fee assumed"),
    },
    "11": {
        # CFDFIRMS5 Addendum H. prophelix.com (render c91prophelix_n23): Odyssey $139, six evaluation stages ($10K..$500K) of 6%
        # target, 4% daily, 8% max, no minimum days, 1:30 (cap 12), funded $1M, rewards 100%, on request. Stages modelled at
        # one size (all limits are % of balance and risk is 1%). Milestone rewards and refund ignored. Own automation only
        # "where the product rules allow it": rules gate risk. TradeLocker (public API).
        "PropHelix Odyssey (to $1M)": (dict(size=1_000_000, fee=139.0, evals=[ev(.06, .04, .08) for _ in range(6)],
                                            funded=fu(.04, .08, ("every", 1), split=1.0)), 12, .01, "official; automation unclear"),
    },
    "12": {
        # CFDFIRMS5 Addendum I: rules from an outside AI review Jx pasted (22 Dec), citing plutustradebase.com FAQ and
        # PropFirmMap; NOT official reads (rules status stays "third-party" until the official pages are read).
        # Index leverage unverified for all four: sizing cap 8 (0.4 x 1:20). EUR at 1.17.
        "Plutus Two-Step 100K [3rd-party]": (dict(size=K, fee=350.0, evals=[ev(.08, .05, .10, trail=True, lock=1e9, min_days=4),
                                                                              ev(.06, .05, .10, trail=True, lock=1e9, min_days=4)],
                                                   funded=fu(.05, .10, ("every", 14), trail=True, lock=1e9)), 8, .01,
                                              "3rd-party: EUR 299; 10% trailing (lock unknown: never); 80% assumed (up to 95%)"),
        "Plutus Freedom 100K [3rd-party]": (dict(size=K, fee=700.0, evals=[ev(.10, .03, .10)],
                                                  funded=fu(.03, .04, ("every", 1), trail=True, lock=1e9, buffer=.03)), 8, .01,
                                             "3rd-party: EUR 598; funded 4% trailing, 3% buffer, daily payouts; funded daily 3% "
                                             "assumed; Skill Score withdrawal cap not modelled"),
        "Minta 2-Step 100K [3rd-party]": (dict(size=K, fee=489.0, refund_after=3, evals=[ev(.10, .05, .10, min_days=3),
                                                                                            ev(.05, .05, .10, min_days=3)],
                                                funded=fu(.05, .10, ("every", 14), first=21)), 8, .01,
                                           "3rd-party: indices 1:20, $5/lot RT (Stage B context), EA add-on price unknown, "
                                           "2% combined open risk (bot 1%)"),
        "The Funded Pro 2-Step 100K [3rd-party]": (dict(size=K, fee=375.0, evals=[ev(.08, .05, .10, min_days=3),
                                                                                    ev(.05, .05, .10, min_days=3)],
                                                         funded=fu(.05, .10, ("every", 14), first=21)), 8, .01,
                                                    "3rd-party: EA policy unknown; split 70-80% (80% used)"),
    },
    "13": {
        # CFDFIRMS5 Addendum J (22 Dec): fee ASSUMED $499 for both (no published 100K price); Propanium rules from its
        # official TWO_STEP_PRIME page; Moneta from the second outside review (official MY 2-Step page + fxempire).
        "Propanium Two-Step Prime 100K [fee assumed]": (dict(size=K, fee=499.0, evals=[ev(.05, .04, .07), ev(.05, .04, .07)],
                                                              funded=fu(.04, .07, ("every", 1), split=.9, buffer=.04, day_cap=.05,
                                                                        float_cap=.02, min_days=3)), 20, .01,
                                                         "official rules; 7% max modelled static; 3 profitable days assumed"),
        "Propanium Two-Step Prime 100K EOD trail [fee assumed]": (dict(size=K, fee=499.0,
                                                              evals=[ev(.05, .04, .07, trail=True, lock=1e9), ev(.05, .04, .07, trail=True, lock=1e9)],
                                                              funded=fu(.04, .07, ("every", 1), split=.9, trail=True, lock=1e9, buffer=.04,
                                                                        day_cap=.05, float_cap=.02, min_days=3)), 20, .01,
                                                         "if 'Equity, EoD reset' means the 7% trails end-of-day equity"),
        "Moneta 2-Step 100K [fee assumed, 3rd-party]": (dict(size=K, fee=499.0, evals=[ev(.05, .04, .08, min_days=3), ev(.10, .04, .08, min_days=3)],
                                                              funded=fu(.04, .08, ("every", 14), split=.88)), 10, .01,
                                                         "indices 1:25 and $0 index commission per fxempire; EA rule third-party"),
    },
    "14": {
        # CFDFIRMS5 Addendum K (22 Dec): third outside review (pasted by Jx); third-party rules, not official reads.
        "Hyper Funding Downforce Pro 2-Step 100K [3rd-party]": (dict(size=K, fee=499.0, evals=[ev(.08, .04, .10), ev(.05, .04, .10)],
                                                                      funded=fu(.04, .10, ("every", 14), split=.85)), 8, .01,
                                                                 "indices leverage unknown (sizing 8 = 0.4 x 1:20); payout 14 days assumed; EA rule unknown"),
        "FundingRock 2-Step 100K [3rd-party]": (dict(size=K, fee=245.0, evals=[ev(.06, .03, .06), ev(.06, .03, .06)],
                                                      funded=fu(.03, .06, ("every", 14))), 20, .01,
                                                 "promo $245 (list $350); indices 1:100; TradeLocker/cTrader (bot rewrite); EA rule unclear"),
        "FundingRock 2-Step 100K list price [3rd-party]": (dict(size=K, fee=350.0, evals=[ev(.06, .03, .06), ev(.06, .03, .06)],
                                                      funded=fu(.03, .06, ("every", 14))), 20, .01, "list price $350"),
    },
    "15": {
        # CFDFIRMS5 Addendum L (22 Dec): fourth outside review: Downforce Pro 2-Step 100K $399 (Standard $279), 5 min days, up to 90%.
        "Hyper Funding Downforce Pro 2-Step 100K $399 [3rd-party]": (dict(size=K, fee=399.0, evals=[ev(.08, .04, .10, min_days=5), ev(.05, .04, .10, min_days=5)],
                                                                      funded=fu(.04, .10, ("every", 14), split=.85)), 8, .01,
                                                                 "indices leverage unknown (sizing 8); payout 14 days and 85% assumed; EA rule unknown"),
    },
    "16": {
        # CFDFIRMS5 round 4 (22 Dec): official pages read (render cfdr4new). Malaysia unread for both (rules gate: risk).
        "Lark Beta Build 001 100K": (dict(size=K, fee=329.0, evals=[ev(.09, 1.0, .04)],
                                          funded=fu(1.0, .04, ("every", 7))), 8, .01,
                                     "official: 9% target, 4% static, no daily, max 1% per trade, weekly rewards, EAs allowed; "
                                     "200 keys only; split unknown (80% kept); index leverage unknown (sizing 8)"),
        "FXIFY Pass Now Pay Later 1-Step 100K": (dict(size=K, fee=5.0, activation=569.0, evals=[ev(.05, .04, .08, trail=True, lock=1e9)],
                                                      funded=fu(.04, .08, ("every", 1), split=.9, trail=True, lock=1e9, min_days=7)), 12, .01,
                                                 "official: $5 + $569 on pass, 5% target, 4% daily, 8% trailing (lock unknown: never), 1:30, "
                                                 "EAs permitted; funded 7 profitable days >=0.5% (modelled as 7 days: optimistic), 1% per symbol per day"),
    },
    "16d": {
        # DIAGNOSTIC ONLY (not a verdict): FXIFY PNPL with the 8% max static instead of trailing, to locate the tick failure.
        "FXIFY Pass Now Pay Later 1-Step 100K": (dict(size=K, fee=5.0, activation=569.0, evals=[ev(.05, .04, .08)],
                                                      funded=fu(.04, .08, ("every", 1), split=.9, min_days=7)), 12, .01, "diagnostic: static 8%"),
    },
    "17": {
        # CFDFIRMS5 round 4 (22 Dec): official pages (renders c4fxc, c4afc).
        "FXC Funded Two Phase 100K": (dict(size=K, fee=324.0, evals=[ev(.10, .05, .10, min_days=2), ev(.08, .05, .10, min_days=2)],
                                           funded=fu(.05, .08, ("every", 14), first=3, caps=[5000.0], min_days=2)), 20, .01,
                                      "official: 10%/8%, 5% daily, 10% static (8% funded), 1:100, EAs and news allowed, Malaysia not "
                                      "restricted; first payout after 2 qualifying days capped at 5% (excess lost), account resets "
                                      "after every payout, then every 14 days; 80%; weekend flat; max open risk 3% funded"),
        "Alpha Forex Capital Pro One Phase 100K [funded rules assumed]": (dict(size=K, fee=549.0, evals=[ev(.10, .05, .10)],
                                           funded=fu(.05, .10, ("every", 7), split=.9)), 8, .01,
                                      "official challenge: 10%, 5% daily, 10% max, EAs allowed, weekly payouts, 90%; funded rules "
                                      "('stricter risk controls') and index leverage not published (sizing 8); Malaysia not stated"),
    },
    "18": {
        # CFDFIRMS5 (22 Dec): CMC Funded Direct at its official 100K fee ($549, cmcmarketsfunded.com/challenges, render
        # cfd96cmc); batch 10 assumed $599. Everything else as batch 10.
        "CMC Funded Direct 100K $549": (dict(size=K, fee=549.0, refund_after=1, evals=[ev(.10, .04, .06, min_days=3)],
                                        funded=fu(.04, .06, ("every", 1))), 20, .01, "official"),
    },
    "19": {
        # CFDRESCUE Part B (docs/PREREG_CFDRESCUE_20261222.md): consistency-rule firms, official pages (renders c4*).
        "Foxx 1-Step 100K [flag]": (dict(size=K, fee=609.0, evals=[{**ev(.07, .04, .08, min_days=1), "cons": .25}],
                                         funded=fu(.04, .08, ("every", 7), cons=.25)), 8, .01, "flagged: payout rules partly read"),
        "NextGen Standard 2-Phase 100K [flag]": (dict(size=K, fee=529.0, evals=[ev(.10, .05, .10, min_days=3), ev(.05, .05, .10, min_days=3)],
                                         funded=fu(.05, .10, ("every", 14), cons=.30)), 4, .01, "flagged: payout cycle assumed"),
        "Propify 2-Step Flex 100K [fee assumed]": (dict(size=K, fee=499.0, evals=[{**ev(.08, .05, .10, min_days=5), "min_pd": 5, "pd_pct": .001}, {**ev(.05, .05, .10, min_days=5), "min_pd": 5, "pd_pct": .001}],
                                         funded=fu(.05, .10, ("every", 14), cons=.35, min_days=5)), 20, .008, "flagged: price not read"),
        "XPIPS 2-Step 100K [fee assumed]": (dict(size=K, fee=499.0, evals=[ev(.08, .04, .10, min_days=3), ev(.05, .04, .10, min_days=3)],
                                         funded=fu(.04, .10, ("every", 14), first=30, cons=.20, min_days=3, caps=[5000.0] * 3)), 12, .01,
                                         "flagged: price not read; 20% rule approximated"),
    },
    "20": {
        # CFDRESCUE addendum 2 (22 Dec): official rules (render rsc2). Blueberry help centre "Overview of the 1 Step Plan":
        # 10%, 4% daily, 6% static, 3 active days with >= 0.5% equity profit (challenge and each funded cycle), indices
        # 1:10 (sizing 4), 80%, first reward 14 days after the first funded trade then every 14 days, funded 1.5% per
        # trade idea (grid cap). Fee $605 from the 17 Dec listing (not re-read). Audacity Ability One page: 10%, 3% daily,
        # 6% static, 0 days, live-stage consistency 50%, bi-weekly, 75% (85% when a cycle makes > 10%), $549; index
        # leverage not published (sizing 8).
        "Blueberry 1-Step Classic 100K official": (dict(size=K, fee=605.0, evals=[{**ev(.10, .04, .06, min_days=3), "min_pd": 3, "pd_pct": .005}],
                                         funded=fu(.04, .06, ("every", 14), min_days=3)), 4, .01, "official; fee from 17 Dec listing"),
        "Audacity Ability One 100K official": (dict(size=K, fee=549.0, evals=[ev(.10, .03, .06)],
                                         funded=fu(.03, .06, ("every", 14), split=.75, cons=.5)), 8, .01, "official; index leverage unread"),
    },
    "21": {
        # CFDRESCUE2 (docs/PREREG_CFDRESCUE2_20261222.md).
        "Audacity Ability Challenge 2-Step 100K official": (dict(size=K, fee=549.0, refund_after=1,
                                         evals=[ev(.10, .075, .15, min_days=4), ev(.05, .05, .10, min_days=4)],
                                         funded=fu(.05, .10, ("every", 14), first=14, split=.75)), 8, .01,
                                         "official; index leverage unread (sizing 8); EAs self-developed only"),
        "Blueberry 1-Step Classic 100K official lev8": (dict(size=K, fee=605.0, evals=[{**ev(.10, .04, .06, min_days=3), "min_pd": 3, "pd_pct": .005}],
                                         funded=fu(.04, .06, ("every", 14), min_days=3)), 8, .01,
                                         "official; sizing 0.8 x 1:10; EAs self-built + approval"),
        # + FXIFY Pass Now Pay Later 1-Step 100K (batch 16 rules), added below
    },
    "22": {
        # CFDRESCUE2 addendum 3: official FXIFY FAQs (render rsc3) and Blueberry funded profitable days.
        **{f"FXIFY PNPL 1-Step 100K official lev{lv} buf{int(b * 100)}": (dict(size=K, fee=5.0, activation=569.0,
                evals=[ev(.05, .04, .08, trail=True, lock=0.0, basis="balance")],
                funded=fu(.04, .08, ("ondemand", 7, .005, b + .005), split=.9, trail=True, lock=0.0, basis="balance",
                          buffer=b, lock_on_pay=True)), lv, .01,
                "official FAQs: 8% trailing on closed balance, locks at start at +8% or at first payout; on-demand after 7 days "
                ">= 0.5%; 90%; indices 10:1 (assessment FAQ); 1% per symbol per day funded (grid cap)")
           for lv in (4, 8) for b in (.02, .04, .06)},
        "Blueberry 1-Step Classic 100K official lev8 pd": (dict(size=K, fee=605.0, evals=[{**ev(.10, .04, .06, min_days=3), "min_pd": 3, "pd_pct": .005}],
                                         funded=fu(.04, .06, ("every", 14), min_days=3, min_pd=3, pd_pct=.005)), 8, .01,
                                         "official; 3 active days >= 0.5% per funded cycle; sizing 0.8 x 1:10"),
    },
}
BATCH["21"]["FXIFY Pass Now Pay Later 1-Step 100K"] = BATCH["16"]["FXIFY Pass Now Pay Later 1-Step 100K"]
# CFDRESCUE2 sensitivity (context, not a verdict): Audacity 2-Step if its index leverage is 1:10 (sizing 4).
_a = BATCH["21"]["Audacity Ability Challenge 2-Step 100K official"]
_ntcap = [3125.0] + [6250.0] * 300     # post-split caps 2.5% then 5% of 100K, at 80% (first payout's 50% folded into the cap)
BATCH["24"] = {
    # CFDFIRMS6 Addendum C (official pages, render r5rules). Index leverage unread everywhere: sizing 4 (1:10) primary, 12 context.
    **{f"Now Trade Progressive 1-Step 100K lev{lv} [needs LaserTrader port]": (dict(size=K, fee=40.0, refund_after=1,
            evals=[ev(.10, 1.0, .06, trail=True, lock=1e9, min_days=1)],
            funded=fu(1.0, .06, ("every", 14), first=30, split=.8, trail=True, lock=1e9, caps=_ntcap, min_days=10, after="reset")), lv, .01,
            "SOA: $40, 10%, 6% trailing on highest equity (no lock), no daily; funded 1st payout after 30 days then 14, "
            "10 min days, 50% then 80%, caps 2.5% then 5% post-split; HWM after a payout not stated (reset assumed)") for lv in (4, 12)},
    **{f"Now Trade Standard 2-Step 100K lev{lv} [needs LaserTrader port]": (dict(size=K, fee=450.0, refund_after=1,
            evals=[ev(.10, .05, .10, min_days=1), ev(.07, .05, .10, min_days=1)],
            funded=fu(.05, .10, ("every", 14), first=30, split=.8, caps=_ntcap, min_days=10)), lv, .01,
            "SOA: $450 refunded at 1st withdrawal; 10%/7%, 5% daily, 10% static; funded as Progressive payouts") for lv in (4, 12)},
    **{f"TenTrade TenEdge 1-Step 100K lev{lv} [EA policy unread]": (dict(size=K, fee=585.0,
            evals=[ev(.10, .03, .07, min_days=10)],
            funded=fu(.03, .07, ("every", 15), split=.7, caps=[10000.0] * 300, min_days=5)), lv, .01,
            "official: $585, 10%, 3% daily, 7% overall (static per propradar), 10 min days, 5 open positions, no consistency, "
            "70%, every 15 days with 5 active days, 10% cap per payout (instant table; assumed)") for lv in (4, 12)},
    **{f"Shark Funded Lite 2-Step 100K lev{lv} [EA policy unread]": (dict(size=K, fee=356.0,
            evals=[ev(.06, .03, .06), ev(.06, .03, .06)],
            funded=fu(.03, .06, ("every", 7), split=.8)), lv, .01,
            "official homepage: $356 list ($214 promo), 6%/6%, 3% daily, 6% max, weekly, no consistency, 1% max floating (grid cap 0.75%)") for lv in (4, 12)},
}
BATCH["25"] = {
    # CFDFIRMS6 Addendum D: TenTrade bans EAs on evaluations ("EAs are allowed on Instant/Live accounts but not on evaluation
    # accounts", Funded-Trader PDF 2026), so only TenEdge Instant can run the bot.
    **{f"TenTrade TenEdge Instant {n}K lev{lv}": (dict(size=n * 1000.0, fee=fee, evals=[],
            funded=fu(.03, .07, ("every", 15), split=.7, caps=[n * 100.0] * 300, min_days=md, after="reset")), lv, .01,
            "TenEdge PDF: no target, 3% daily, 7% overall, 70%, every 15 days, payout capped at 10% of size, profit above "
            "forfeited and account reset after payout, 5 open positions") for n, fee, md in ((100, 3200.0, 10), (50, 1900.0, 5))
       for lv in (4, 12)},
}
BATCH["26"] = {
    # CFDFIRMS6 Addendum E: The Prop Trade PayFlex Edge 100K (knowledge base, render r5tpt). Indices 1:10 official -> sizing 4.
    **{f"The Prop Trade PayFlex Edge 100K TPT{int(c * 100)}": (dict(size=K, fee=9.99, activation=419.0,
            evals=[ev(.06, .03, .06, trail=True, lock=0.0, basis="balance", min_days=3)],
            funded=fu(.03, .06, ("ondemand", 1, 0.0, .001), split=.8, trail=True, lock=0.0, basis="balance", cons=c,
                      lock_on_pay=True)), 4, .01,
            "KB: $9.99 + $419 at pass; 6% target (builder; one FAQ says 3%), 3% daily of prior EOD balance (builder 4%), 6% "
            "trailing on closing balance locking at start at +6% or at the 1st payout, 3 min days; funded on demand, TPT "
            "Score <= 30% (modelled as best day <= c of profit; c=.15 approximates 'one or two days'), $100 min, 80%; 50% "
            "of eval profit at the 3rd payout ignored") for c in (.30, .15)},
}
BATCH["23"] = {"Audacity Ability Challenge 2-Step 100K official lev4": (_a[0], 4, _a[2], _a[3] + "; sensitivity sizing 4")}

BATCH["28"] = {
    # CFDRESCUE3 Part B (render r3port / r3price, official pages + propfirmmap price tables).
    **{f"Paid To Trade 2-Step 80K lev{lv} [EA needs written OK]": (dict(size=80000.0, fee=659.0,
            evals=[ev(.10, .04, .08, min_days=4), ev(.05, .04, .08, min_days=4)],
            funded=fu(.04, .08, ("ondemand", 7, 0.0, .01), split=.8)), lv, .01,
            "paidtotrade.net/funded: $659, 10%/5%, 4% daily / 8% max static, 4 min days, 80%, payout every 7 days from +1%, "
            "no consistency; index leverage unread (lower-of 4/12); news trades' profit removed (not modelled)") for lv in (4, 12)},
    "Gemscend 2-Step 100K [needs port]": (dict(size=K, fee=660.0, evals=[ev(.08, .05, .08), ev(.05, .05, .08)],
            funded=fu(.05, .08, ("every", 30), split=.8)), 4, .01,
            "Prop Account white-label: $660, 8%/5%, 5% daily, 8% max, 80%, indices 1:10; payout cycle 30 days assumed (Investiqa wording)"),
    "Axiqon 2-Step 100K [needs port]": (dict(size=K, fee=585.0, evals=[ev(.08, .05, .07), ev(.05, .05, .07)],
            funded=fu(.05, .07, ("every", 30), split=.8)), 4, .01,
            "Prop Account white-label: $585, 8%/5%, 5% daily, 7% max (configurator says 4%/8%), 80%, indices 1:10; 30-day cycle assumed"),
    "ATS 1-Step 100K [needs port]": (dict(size=K, fee=1000.0, evals=[ev(.10, .05, .06)],
            funded=fu(.05, .06, ("every", 30), split=.75)), 4, .01,
            "Prop Account white-label: $1,000, 10%, 5% daily, 6% max, 75%, indices 1:10; 30-day cycle assumed"),
}

def _guard(F):
    """CFDRESCUE3 Part A: day cap = c x target in every phase with a consistency share c (funded: last eval target)."""
    import copy
    F = copy.deepcopy(F)
    tlast = F["evals"][-1]["target"] if F["evals"] else .10
    for e in F["evals"]:
        if e.get("cons"):
            e["day_cap"] = e["cons"] * e["target"]
    if F["funded"].get("cons"):
        F["funded"]["day_cap"] = F["funded"]["cons"] * tlast
    return F


_src = {**BATCH["19"], "Audacity Ability One 100K official": BATCH["20"]["Audacity Ability One 100K official"],
        **{k: v for k, v in BATCH["26"].items()}}
BATCH["27"] = {k + " guard": (_guard(v[0]), v[1], v[2], v[3] + "; consistency guard day cap = c x target") for k, v in _src.items()}
_a1 = BATCH["27"]["Audacity Ability One 100K official guard"]
BATCH["27"]["Audacity Ability One 100K official lev4 guard"] = (_a1[0], 4, _a1[2], _a1[3] + "; sizing 4 (leverage unread, lower-of)")

BATCH["29"] = {
    # CFDRESCUE3 Addendum L (Jx, 22 Dec: Audacity Knowledge Center lists indices 1:100 on Ability One and Ability Challenge,
    # challenge and funded): sizing 0.4 x 100 = 40 (T&C bans lot-size abuse).
    "Audacity Ability One 100K official lev40 guard": (BATCH["27"]["Audacity Ability One 100K official guard"][0], 40, .01,
        "Ability One + consistency guard; indices 1:100 (Jx, Knowledge Center)"),
    "Audacity Ability Challenge 2-Step 100K official lev40": (BATCH["21"]["Audacity Ability Challenge 2-Step 100K official"][0], 40, .01,
        "Ability Challenge 2-Step; indices 1:100 (Jx, Knowledge Center)"),
}

CONTEXT_LEV = {"AIFO 2-Step 100K": 4}   # if 2-Step funded counts as an "other account type" (1:10 x 0.4)

def _pap(size, act, lv, g):
    return (dict(size=size, fee=9.99, activation=act, evals=[ev(.04, .08, .15)],
                 funded=fu(.03, .06, ("every", 14), first=30, split=.9, cons=.25, min_days=5, **({"day_cap": .01} if g else {}))), lv, .01,
            "forrealfunding.com: $9.99 + fee at pass; 4%/8%/15% static; funded 3%/6% static, 5 days, best day 25%, 30 then 14 days, 90%")


def _rock(lv, g):
    return (dict(size=2 * K, fee=5.0, activation=999.0, evals=[ev(.03, 1.0, .08, trail=True)],
                 funded=fu(.04, .08, ("ondemand", 1, 0.0, .0005), split=.8, trail=True, cons=.15, lock_on_pay=True, **({"day_cap": .0045} if g else {}))), lv, .01,
            "$5 + $999 at pass; 3%, no daily, 8% trailing lock; funded 4% daily, best day 15%, on demand, 80%; cTrader/TradeLocker")


BATCH["30"] = {     # CFDPAP (docs/PREREG_CFDPAP_20261223.md)
    **{f"ForReal PAP 1-Step {z}K lev{lv}{' guard' if g else ''}": _pap(z * 1000.0, a, lv, g) for z, a in ((100, 692.0), (200, 1290.0)) for lv in (4, 12) for g in (0, 1)},
    **{f"FundingRock PAYP 200K lev{lv}{' guard' if g else ''} [needs port]": _rock(lv, g) for lv in (4, 12) for g in (0, 1)},
}

_UC = [1500.0, 2200.0, 3000.0] + [4000.0] * 600


def _uzo(fee, tg, d, m, tr, flex, lv, g=0):
    f = (fu(d, m, ("every", 14), split=.8, trail=tr, caps=_UC, min_pay=.03, min_pd=4, pd_pct=.005) if flex else
         fu(d, m, ("ondemand", 1, 0.0, .01), split=.9, trail=tr, caps=_UC, cons=.20, **({"day_cap": .012} if g else {})))
    return (dict(size=K, fee=fee, evals=[ev(t, d, m, trail=tr, min_days=5) for t in tg], funded=f), lv, .01, "help.uzo.com CFD compare table; caps and price from review sites")


def _carrot(fee, tg):
    return (dict(size=K, fee=fee, evals=[ev(t, .04, .08) for t in tg], funded=fu(.04, .08, ("ondemand", 1, 0.0, .001), split=.8, trail=True, lock_on_pay=True)), 5, .01,
            "carrotfunding.io rulebook; own terminal, 5x")


BATCH["31"] = {     # CFDSCAN (docs/PREREG_CFDSCAN_20261223.md)
    **{f"UZO One Step 100K lev{lv}{' guard' if g else ''}": _uzo(200.0, (.06,), .03, .06, True, 0, lv, g) for lv in (4, 24) for g in (0, 1)},
    **{f"UZO Two Step 100K lev{lv}{' guard' if g else ''}": _uzo(199.0, (.06, .04), .04, .08, False, 0, lv, g) for lv in (4, 24) for g in (0, 1)},
    **{f"UZO One Step Flex 100K lev{lv}": _uzo(384.0, (.09,), .03, .06, True, 1, lv) for lv in (4, 24)},
    **{f"UZO Two Step Flex 100K lev{lv}": _uzo(356.0, (.06, .04), .03, .06, True, 1, lv) for lv in (4, 24)},
    "Carrot 1-Phase 100K [by hand]": _carrot(799.0, (.10,)), "Carrot 2-Phase 100K [by hand]": _carrot(699.0, (.05, .10)),
}

def _new4(size, fee, tg, d, m, split=.8, every=14, refund=0, pd1=0, pdf=0, lv=4, first=None):
    e = [{**ev(t, d, m, min_days=3), **({"min_pd": n, "pd_pct": .005} if n else {})} for t, n in zip(tg, (pd1, 0))]
    f = fu(d, m, ("every", every), split=split, **({"min_pd": pdf, "pd_pct": .005} if pdf else {}), **({"first": first} if first is not None else {}))
    return dict(size=size, fee=fee, evals=e, funded=f, **({"refund_after": refund} if refund else {})), lv, .01, "rules from web search (site blocked here)"


BATCH["32"] = {     # CFDSCAN Addendum B (docs/PREREG_CFDSCAN_20261223.md)
    **{f"Eleonex Static Flex 2-Step 100K lev{lv}": _new4(K, 429.0, (.10, .05), .05, .10, refund=1, pd1=5, pdf=3, lv=lv) for lv in (4, 12)},
    **{f"Eleonex Static Prime 2-Step 75K lev{lv}": _new4(75000.0, 380.0, (.08, .05), .06, .12, refund=1, pd1=5, pdf=3, lv=lv) for lv in (4, 12)},
    **{f"Hex 2-Step Classic 200K lev{lv}{t}": _new4(200000.0, 368.0, tg, .04, .08, split=.9, lv=lv) for lv in (4, 12) for t, tg in (("", (.06, .04)), (" 8+4", (.08, .04)))},
    "Hex 2-Step Classic 200K lev12 list price": _new4(200000.0, 921.0, (.06, .04), .04, .08, split=.9, lv=12),
    **{f"InstFunding 2-Step 100K lev{lv}": _new4(K, 420.0, (.10, .08), .05, .10, lv=lv) for lv in (4, 12)},
    **{f"InstFunding 1-Step 100K lev{lv}": _new4(K, 620.0, (.10,), .04, .06, lv=lv) for lv in (4, 12)},
    **{f"FirstFundClub Two Step 100K lev{lv}": _new4(K, 500.0, (.10, .05), .04, .08, split=.75, every=30, lv=lv) for lv in (4, 12)},
}

def _inst(fee, tg, d, lv):
    return (dict(size=K, fee=fee, evals=[ev(t, d, .10, min_days=7) for t in tg], funded=fu(d, .10, ("every", 14), split=.7, min_days=5)), lv, .01,
            "propfirmway.com listing; bot policy and leverage unread")


BATCH["33"] = {     # CFDSCAN Addendum D
    **{f"InstFunding Institutional 2-Step 100K lev{lv}": _inst(420.0, (.10, .08), .04, lv) for lv in (4, 12)},
    **{f"InstFunding Standard 2-Step 100K lev{lv}": _inst(550.0, (.10, .06), .05, lv) for lv in (4, 12)},
}

def _atlas(size, fee, tg, d, m, lv, **k):
    e = [{**ev(t, d, m, min_days=3), "min_pd": 3, "pd_pct": .005} for t in tg]
    return (dict(size=size, fee=fee, evals=e, refund_after=3, funded=fu(d, m, ("every", 14), split=.9, first=14, min_pd=5, pd_pct=.005)), lv, .01,
            "atlasfunded.com pages (Dec); funded Protector 2% open loss; index 1:20 / 1:10")


def _atlas_access(size, act, lv, cons):
    return (dict(size=size, fee=5.0, activation=act, evals=[ev(.03, .05, .10, trail=True)],
                 funded=fu(.03, .06, ("every", 14), first=28, split=.9, trail=True, cons=cons, min_pd=3, pd_pct=.005)), lv, .01, "help.atlasfunded.com Access")


BATCH["34"] = {     # CFDSCAN Addendum E
    **{f"Atlas 2-Step {z}K {t} lev{lv}": _atlas(z * 1000.0, f, (.08, .05), .05, .10, lv)
       for z, t, f in ((100, "list", 443.0), (100, "promo", 244.0), (200, "list", 816.0), (200, "promo", 449.0)) for lv in (4, 8)},
    **{f"Atlas 1-Step 100K lev{lv}": _atlas(K, 443.0, (.10,), .04, .07, lv) for lv in (4, 8)},
    **{f"Atlas Access 200K lev{lv}": _atlas_access(200000.0, 945.0, lv, .20) for lv in (4, 8)},
}

BATCH["35"] = {     # CFDSCAN Addendum F
    **{f"FundedChartstead Elite One-Step 100K lev{lv}": _new4(K, 600.0, (.08,), 1.0, .10, lv=lv) for lv in (4, 8)},
    **{f"Dolvero 2-Step 100K lev{lv}": (lambda x: ({**x[0], "evals": [ev(t, .05, .10, min_days=5) for t in (.10, .05)]}, *x[1:]))(
        _new4(K, 549.0, (.10, .05), .05, .10, refund=2, lv=lv)) for lv in (4, 8)},
    **{f"ForexFundsFlow 2-Step 100K lev{lv}": _new4(K, 550.0, (.10, .05), .04, .12, split=.65, lv=lv) for lv in (4, 8)},
}

b = os.environ.get("CFDF4_BATCH", "1")
F3.P.clear()
F3.P.update(BATCH[b])


F3.RULES_READ = F3.RULES_READ + ("FundedChartstead", "Dolvero", "ForexFundsFlow", "AIFO", "FTM 1-Step", "FTM 2-Step", "Investabl Ultra", "FundedVerse", "Investabl Pro 50K bd40", "Venus", "EverFunded", "Funded Right", "Wilson Blanc", "CMC Funded", "PropHelix", "Lark Beta", "FXIFY Pass Now", "FXC Funded", "Blueberry 1-Step Classic 100K official", "Audacity Ability One 100K official", "Audacity Ability Challenge", "Blueberry 1-Step Classic 100K official lev8", "FXIFY PNPL", "Now Trade", "TenTrade", "Shark Funded", "The Prop Trade", "Paid To Trade", "Gemscend", "Axiqon", "ATS 1-Step", "ForReal PAP", "FundingRock PAYP", "UZO ", "Carrot ", "Atlas 2-Step", "Atlas 1-Step", "Atlas Access")
F3.CURRENT = {}
F3.OUT = {}
F3.CHOICE_FILE = f"docs/jx_runs/cfdfirms4_b{b}_choice.txt"


def levctx():
    F3.setup()
    choice = {}
    for line in open(F3.CHOICE_FILE):
        n, fam, T, f, k = line.strip().split("|")
        choice[n] = ((fam, int(T)), float(f), int(k))
    keep = {n: choice[n] for n in CONTEXT_LEV if n in choice}
    if not keep:
        return
    c = F3.B.mcache(F3.B.bars("NQ", "2015-01-01", "2026-10-29"))
    c13 = F3.B.mcache(F3.B.bars("NQ", "2012-11-01", "2016-01-01"))
    for n, lv in CONTEXT_LEV.items():
        r, _, risk, note = F3.P[n]
        F3.P[n] = (r, lv, risk, note)
    print("\nContext (not gating): leverage " + ", ".join(f"{n} 1:{v}" for n, v in CONTEXT_LEV.items()))
    rows, _ = F3.judge(keep, c, c13)
    F3.summary(rows)


if __name__ == "__main__":
    mode = os.environ.get("VMODE", "run")
    if mode == "run":
        F3.run()
        levctx()
    else:
        F3.rerun()
