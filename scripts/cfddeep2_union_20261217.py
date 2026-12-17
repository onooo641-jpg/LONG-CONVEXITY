"""CFDDEEP2 union: the pre-registered combination step (every subset of up to 6 PASS programs, chosen on 2016-23 per
cash budget, read on 2024-26) applied to all 20 PASS programs of run 2 and Addendum B together. Configs are the ones
each run chose (docs/jx_runs/cfddeep2_20261217.txt, docs/jx_runs/cfddeep3_20261217.txt).

    uv run python -m scripts.cfddeep2_union_20261217 | tee docs/jx_runs/cfddeep2_union_20261217.txt
"""
from __future__ import annotations

import itertools as it
import sys

import scripts.cfddeep2_20261217 as D2
import scripts.cfddeep3_20261217 as N
import scripts.cfddeep_firms_20261217 as FF

WIN = D2.WIN
P = {  # program -> (rule, S, k, flat), risk
    "FTMO 1-Step 100K": (("OD0945", 30, 6, 955), .01),
    "FundingPips 2-Step Std 100K": (("OD0950", 20, 6, 955), .01),
    "FunderPro Classic 100K": (("OD0950", 20, 6, 955), .01),
    "Ment 1-Step Static 100K": (("OD0935", 30, 6, 955), .01),
    "WSFunded Rapid 100K": (("OD0945", 30, 6, 955), .01),
    "Funded Squad 1-Step Lite 100K": (("OD0950", 20, 6, 955), .01),
    "CTI 1-Step 100K": (("OD1030", 60, 4, 955), .0075),
    "CTI 2-Step 100K": (("OD0950", 20, 6, 955), .01),
    "FXIFY 2-Phase Classic 100K": (("OD0950", 20, 6, 955), .01),
    "Goat 1-Step 100K": (("OD0950", 20, 6, 955), .01),
    "Goat 2-Step GOAT 100K": (("OD0950", 20, 6, 955), .01),
    "Monevis 1-Step 100K": (("OD0950", 20, 6, 955), .01),
    "TFW Rapid PRO 100K": (("OD0935", 20, 4, 955), .0075),
    "Tradeify FX Classic 100K": (("OD0950", 20, 6, 955), .01),
    "Atmos Standard 2-Step 100K": (("OD0950", 20, 6, 955), .01),
    "Atmos Instant 100K": (("OD0935", 30, 4, 810), .01),
    "Atmos Nova 1-Step 100K (fee assumed $549)": (("OD0950", 20, 6, 720), .0075),
    "Hola Prime 1-Step Prime 100K (+EA add-on assumed 20%)": (("OD0950", 20, 6, 955), .01),
    "Hola Prime 2-Step Prime 100K (+EA add-on assumed 20%)": (("OD0950", 20, 6, 955), .01),
    "Hola Prime 2-Step Lite 100K (+EA add-on assumed 20%)": (("OD0950", 20, 6, 955), .01),
}


def main() -> int:
    FF.FIRMS.update(N.NEW)
    D2.C.init()
    book = {n: D2.detail(n, c, rk, events=True) for n, (c, rk) in P.items()}
    print("CFDDEEP2 union: 20 PASS programs, per account $/yr 2016-20 / 2021-23 / 2024-26, cash (2024-26 worst dip)")
    for n in sorted(book, key=lambda n: -book[n]["24-26"][0]):
        d = book[n]
        print(f"  {n:<55} {D2.lab(*P[n])}: " + " / ".join(f"{d[w][0]:,.0f}" for w in WIN) + f", cash {d['24-26'][1]:,.0f}")
    names = list(book)
    lines = {}
    for r in range(1, 7):
        for sub in it.combinations(names, r):
            lines[sub] = {w: D2.combo_line([book[n][w][4] for n in sub], *WIN[w]) for w in WIN}
    print("\n== Combinations: one account at each firm, summed cash line; subset chosen on 2016-23 per budget")
    for bud in (5000, 10000, 15000, 20000, 30000):
        el = [s for s, st in lines.items() if max(st["16-20"][1], st["21-23"][1]) <= bud
              and st["16-20"][0] >= 0 and st["21-23"][0] >= 0]
        s = max(el, key=lambda s: lines[s]["16-20"][0] + lines[s]["21-23"][0])
        st = lines[s]
        print(f"  budget ${bud:,}: {', '.join(s)} -> " + " / ".join(f"{st[w][0]:,.0f}" for w in WIN)
              + f" $/yr; 2024-26 cash {st['24-26'][1]:,.0f}, ROI {st['24-26'][0] / st['24-26'][1] if st['24-26'][1] else 0:.0%}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
