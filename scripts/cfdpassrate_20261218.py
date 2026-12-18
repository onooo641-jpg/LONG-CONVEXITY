"""CFD challenge pass rate and fees to get funded (context for Jx, 2026-12-18; quoted fills, CFDIMPROVE settings).

Start on every trading day of the window; buy a challenge, trade the frozen rule with the challenge risk, re-buy on a
breach, stop at the first funded account. Same breach/target logic as firm_sim (static floor, daily loss on the trade's
worst open loss). Reports pass rate per attempt and fees to get funded at the 50th and 90th percentile of start days.

    uv run python -u -m scripts.cfdpassrate_20261218 | tee docs/jx_runs/cfdpassrate_20261218.txt
"""
import numpy as np
import pandas as pd

import scripts.cfdaudit_20261218 as A
import scripts.cfdbest_20261217 as B
import scripts.cfdfirms3_20261217 as F3
import scripts.cfdimprove_20261217 as CI

WINS = {"2016-26": ("2016-01-01", "2026-07-01"), "2024-26": ("2024-01-01", "2026-07-01")}


def to_funded(net, mae, rules, i0):
    """-> (attempts, trading days, passed?) starting at trade i0."""
    size, evals = rules["size"], rules["evals"]
    att, ph, bal, i = 1, 0, 0.0, i0
    while i < len(net):
        P = evals[ph]
        if bal - mae[i] <= -P["dd"] * size or mae[i] >= P["daily"] * size:
            att, ph, bal = att + 1, 0, 0.0
        else:
            bal += net[i]
            if bal >= P["target"] * size:
                ph, bal = ph + 1, 0.0
                if ph == len(evals):
                    return att, i - i0 + 1, True
        i += 1
    return att, i - i0, False


def main():
    F3.setup()
    CI.EMERG = float("inf")
    CI.leg = A.leg_audit
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    A.OPEN[id(c["arrs"][0])] = c["b"]["open"].to_numpy(float)
    A.AUD.update(gap=False, ss=0.0, th=0.0, es=0.0, spike=False)
    print("Challenge pass rate per attempt, and fees paid until funded, over every start day (quoted fills).\n")
    print(f"{'program':30s} {'window':8s} {'fee':>5s} {'pass/attempt':>12s} {'50%: fees':>10s} {'90%: fees':>10s}"
          f" {'median days':>11s}")
    for n, (h2, er, _) in A.SET.items():
        ch, rules, lev = CI.choices()[n], F3.P[n][0], CI.LEV[n]
        te = CI.frame(CI.days(c, ch, h2, False), rules, lev, er)
        ent = te.entry_ts.dt.tz_convert(None).to_numpy()
        net, mae = te.net_pnl.to_numpy(), te.mae_usd.to_numpy()
        fee = rules["fee"] + (rules.get("activation") or 0.0)
        for w, (lo, hi) in WINS.items():
            idx = np.flatnonzero((ent >= np.datetime64(lo)) & (ent < np.datetime64(hi)))
            res = [to_funded(net, mae, rules, i) for i in idx]
            res = [r for r in res if r[2]]
            att = np.array([r[0] for r in res])
            days = np.array([r[1] for r in res])
            rate = len(att) / att.sum()
            print(f"{n[:30]:30s} {w:8s} {fee:>5,.0f} {rate:>11.0%} {np.percentile(att, 50) * fee:>10,.0f}"
                  f" {np.percentile(att, 90) * fee:>10,.0f} {np.median(days):>11.0f}")


if __name__ == "__main__":
    main()
