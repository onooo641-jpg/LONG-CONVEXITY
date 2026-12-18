"""CFDFILLS Addendum B: FundingPips 1-Step Flex with the official leverage (challenge 1:20, funded 1:5).

    uv run python -u -m scripts.cfdfplev_20261218 | tee docs/jx_runs/cfdfplev_20261218.txt
"""
from __future__ import annotations

import scripts.cfdbest_20261217 as B
import scripts.cfdfirms3_20261217 as F3
import scripts.cfdimprove_20261217 as CI

N = "FundingPips 1-Step Flex 100K"


def main():
    F3.setup()
    CI.EMERG = float("inf")
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    c13 = B.mcache(B.bars("NQ", "2012-11-01", "2016-01-01"))
    choice = CI.choices()[N]
    rules = F3.P[N][0]
    print(f"{N}: {choice}, challenge risk 1.5%; $/yr 16-20 / 21-23 / 24-26, 2013-15, cash 24-26\n")
    for lev_e, lev_f in ((5, 5), (20, 5), (20, 10)):
        r = {}
        for tag, cc in (("main", c), ("13", c13)):
            recs = CI.days(cc, choice, False, False)
            r[tag] = (CI.frame(recs, rules, lev_f, .01), CI.frame(recs, rules, lev_e, .015))
        res = {w: CI.firm_sim2(r["main"][0], rules, lo, hi, te=r["main"][1]) for w, (lo, hi) in CI.WINS.items()}
        r13 = CI.firm_sim2(r["13"][0], rules, "2013-01-01", "2016-01-01", te=r["13"][1])
        lab = f"challenge 1:{lev_e}, funded 1:{lev_f}" + ("  (model so far)" if lev_e == 5 else
                                                            "  (official)" if lev_f == 5 else "  (context: funded tier 1:10)")
        print(f"  {lab:44s} " + " / ".join(f"{res[w][0]:>8,.0f}" for w in CI.WINS)
              + f"   13-15 {r13[0]:>8,.0f}   cash {res['24-26'][1]:>6,.0f}")


if __name__ == "__main__":
    main()
