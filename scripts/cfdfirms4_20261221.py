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
}
CONTEXT_LEV = {"AIFO 2-Step 100K": 4}   # if 2-Step funded counts as an "other account type" (1:10 x 0.4)

b = os.environ.get("CFDF4_BATCH", "1")
F3.P.clear()
F3.P.update(BATCH[b])
F3.RULES_READ = F3.RULES_READ + ("AIFO",)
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
