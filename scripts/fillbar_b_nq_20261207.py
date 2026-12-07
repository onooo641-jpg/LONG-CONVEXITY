"""FILLBAR-B addendum B: re-score W and his original from Databento NQ-trade verdicts (data/public/fillbar_b_verdicts_nq.csv).

    uv run python -m scripts.fillbar_b_nq_20261207 | tee docs/jx_runs/fillbar_b_nq_20261207.txt
"""
import pandas as pd

import scripts.audit_w_20261207 as A
from scripts.fillbar_b_20261207 import CACHE, HAIRCUT, PUB


def main():
    v = pd.read_csv(PUB / "fillbar_b_verdicts_nq.csv")
    print("FILLBAR-B (addendum B): ambiguous fill-bar trades settled with Databento NQ futures trades\n")
    res = {}
    for k, name in (("W", "W"), ("orig", "His original at $1,300")):
        vk = v[v.model == k]
        n, rs = len(vk), vk[vk.verdict != "UNRESOLVED"]
        taf = rs.verdict == "TAF"
        print(f"{name}: ambiguous {n}; resolved {len(rs)} ({len(rs) / n:.0%}); target AFTER fill {int(taf.sum())} "
              f"({taf.mean():.0%} of resolved); unresolved by reason {vk[vk.verdict == 'UNRESOLVED'].why.value_counts().to_dict()}")
        a = pd.read_parquet(CACHE / f"{k}_allow.parquet")
        c = pd.read_parquet(CACHE / f"{k}_certain.parquet")
        keep = set(rs.loc[taf, "i"].astype(int))
        t = pd.concat([a.loc[[i for i in a.index if i in keep]],
                       c.loc[[i for i in c.index if i not in keep]]]).sort_values("exit_ts").reset_index(drop=True)
        ev = A.evaluate(t, A.FIRMS_COST, True)
        res[k] = (ev, len(rs) / n)
        print(f"  re-scored raw net ${t.net_pnl.sum():,.0f}; $/yr 2016-26 / HOLDOUT: " + " || ".join(
            f"{f} {ev[f]['2016-26']:,.0f} / {ev[f]['HOLDOUT']:,.0f}" for f in A.FIRMS_COST))
        print("  HOLDOUT after the SELBIAS haircut: " + " || ".join(
            f"{f} {ev[f]['HOLDOUT'] * (1 - HAIRCUT[f]):,.0f}" for f in A.FIRMS_COST) + "\n")
    (w, wres), (o, _) = res["W"], res["orig"]
    if wres < 0.8:
        print("Decision: INCONCLUSIVE (fewer than 80% of W's ambiguous trades resolved)")
        return
    cells = [(f, p) for f in A.FIRMS_COST for p in ("2016-26", "HOLDOUT")]
    ok = all(w[f][p] >= 3000 and w[f][p] >= 1.2 * o[f][p] for f, p in cells)
    print(f"Decision: {'W REINSTATED' if ok else 'W STAYS WITHDRAWN'}")


if __name__ == "__main__":
    main()
