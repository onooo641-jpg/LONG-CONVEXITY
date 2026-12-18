"""CFD time and fees to the first payout (context for Jx, 2026-12-18; quoted fills, CFDIMPROVE settings, firm_sim2).

Start the full account cycle (challenge, re-buys, funded, payout rules) on every 2nd trading day of 2024-01..2026-04
and record calendar days and fees paid until the first payout. Unpaid by 2026-10-29 counts as not paid.

    uv run python -u -m scripts.cfdfirstpay_20261218 | tee docs/jx_runs/cfdfirstpay_20261218.txt
"""
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.cfdaudit_20261218 as A
import scripts.cfdbest_20261217 as B
import scripts.cfdfirms3_20261217 as F3
import scripts.cfdimprove_20261217 as CI

HI = "2026-10-29"
_G = {}


def one(n):
    c = _G["c"]
    h2, er, _ = A.SET[n]
    ch, rules, lev = CI.choices()[n], F3.P[n][0], CI.LEV[n]
    recs = CI.days(c, ch, h2, False)
    tf, te = CI.frame(recs, rules, lev, .01), (CI.frame(recs, rules, lev, er) if er != .01 else None)
    ent = tf.entry_ts.dt.tz_convert(None).to_numpy()
    starts = ent[(ent >= np.datetime64("2024-01-01")) & (ent < np.datetime64("2026-05-01"))][::2]
    days, fees, unpaid, first = [], [], 0, []
    for s in starts:
        ev = CI.firm_sim2(tf, rules, pd.Timestamp(s).strftime("%Y-%m-%d %H:%M"), HI, te=te, events=True)[4]
        ev = sorted(ev, key=lambda x: x[0])
        paid = [(t, a) for t, a in ev if a > 0 and abs(a - rules["fee"]) > 1e-6]
        if not paid:
            unpaid += 1
            continue
        t1, a1 = paid[0]
        days.append((t1 - ev[0][0]) / np.timedelta64(1, "D"))
        fees.append(-sum(a for t, a in ev if a < 0 and t <= t1))
        first.append(a1)
    days, fees = np.array(days), np.array(fees)
    mode = rules["funded"]["mode"]
    return (f"{n[:30]:30s} {str(mode):28s} {np.median(days):>6.0f} {np.percentile(days, 90):>6.0f}"
            f" {np.median(fees):>8,.0f} {np.percentile(fees, 90):>8,.0f} {np.median(first):>8,.0f}"
            f" {unpaid / len(starts):>7.0%}")


def main():
    F3.setup()
    CI.EMERG = float("inf")
    CI.leg = A.leg_audit
    c = B.mcache(B.bars("NQ", "2015-01-01", HI))
    A.OPEN[id(c["arrs"][0])] = c["b"]["open"].to_numpy(float)
    A.AUD.update(gap=False, ss=0.0, th=0.0, es=0.0, spike=False)
    _G["c"] = c
    print("First payout from the first challenge purchase, starts 2024-01..2026-04 (every 2nd trading day), quoted fills.\n")
    print(f"{'program':30s} {'payout rule':28s} {'days50':>6s} {'days90':>6s} {'fees50':>8s} {'fees90':>8s}"
          f" {'1st pay':>8s} {'unpaid':>7s}")
    with mp.get_context("fork").Pool(7) as p:
        for out in p.map(one, list(A.SET)):
            print(out)


if __name__ == "__main__":
    main()
