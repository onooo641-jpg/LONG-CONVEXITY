"""FILLBAR-B step 3 (docs/PREREG_FILLBAR_B_20261207.md): settle each ambiguous fill-bar trade with Nasdaq-100 CFD ticks,
re-score W and his original, evaluate as AUDITW.

    uv run python -m scripts.fillbar_b_20261207 | tee docs/jx_runs/fillbar_b_20261207.txt
"""
from pathlib import Path

import numpy as np
import pandas as pd

import scripts.audit_w_20261207 as A

PUB = Path("data/public")
CACHE = Path("data/cache/fillbar_b")
TICK = 0.25
HAIRCUT = {"Lucid": 0.22, "Topstep": 0.25}     # SELBIAS


def verdicts(m, ticks, nq):
    """One row per ambiguous trade: TAF (target after fill), FAT (fill after target) or UNRESOLVED (+ why)."""
    lvl = float(nq["close"].median())
    raw = float(((ticks.ask_raw + ticks.bid_raw) / 2).median())
    scale = min((1, 10, 100, 1000, 10000), key=lambda s: abs(np.log(raw / s / lvl)))
    ticks = ticks.assign(mid=(ticks.ask_raw + ticks.bid_raw) / 2 / scale).sort_values(["minute", "ms"])
    by_min = {k: g for k, g in ticks.groupby("minute")}
    closes = nq.set_index("ts")["close"]
    out = []
    for _, r in m.iterrows():
        mn, d = r.minute, int(r.direction)
        g = by_min.get(mn)
        prev = [(closes.get(mn - pd.Timedelta(minutes=k)), by_min.get(mn - pd.Timedelta(minutes=k))) for k in range(1, 6)]
        bas = [c - float(p.mid.iloc[-1]) for c, p in prev if c is not None and p is not None and len(p)]
        if g is None or len(g) < 3 or len(bas) < 2:
            out.append((r.model, r.i, "UNRESOLVED", "no ticks", np.nan))
            continue
        basis = float(np.median(bas))
        mid = g.mid.to_numpy()
        rng_c, rng_n = mid.max() - mid.min(), r.high - r.low
        co_c, co_n = mid[-1] - mid[0], r.close - r.open
        if not (0.5 * rng_n <= rng_c <= 2.0 * rng_n) or not (np.sign(co_c) == np.sign(co_n) or (abs(co_c) < 1 and abs(co_n) < 1)):
            out.append((r.model, r.i, "UNRESOLVED", "mapping", basis))
            continue
        e_c, t_c = r.entry - basis, r.target - basis
        if d > 0:
            fill = np.flatnonzero(mid <= e_c - TICK)
            tgt = np.flatnonzero(mid >= t_c + TICK)
            sec = int(np.argmin(mid)) < int(np.argmax(mid))
        else:
            fill = np.flatnonzero(mid >= e_c + TICK)
            tgt = np.flatnonzero(mid <= t_c - TICK)
            sec = int(np.argmax(mid)) < int(np.argmin(mid))
        if not len(fill) or not len(tgt):
            out.append((r.model, r.i, "UNRESOLVED", "level not reached", basis))
            continue
        v = "TAF" if (tgt > fill[0]).any() else "FAT"
        out.append((r.model, r.i, v, "TAF" if sec else "FAT", basis))
    return pd.DataFrame(out, columns=["model", "i", "verdict", "secondary", "basis"])


def main():
    from ict import data as D
    m = pd.read_csv(PUB / "fillbar_b_minutes.csv", parse_dates=["minute"])
    ticks = pd.read_parquet(PUB / "fillbar_b_ticks.parquet")
    nq = D.load("1m")
    v = verdicts(m, ticks, nq)
    v.to_csv(PUB / "fillbar_b_verdicts.csv", index=False)
    print("FILLBAR-B: ambiguous fill-bar trades settled with Dukascopy Nasdaq-100 CFD ticks\n")
    res = {}
    for k, name in (("W", "W"), ("orig", "His original at $1,300")):
        vk = v[v.model == k]
        n, rs = len(vk), vk[vk.verdict != "UNRESOLVED"]
        agree = (rs.verdict == rs.secondary).mean() if len(rs) else float("nan")
        print(f"{name}: ambiguous {n}; resolved {len(rs)} ({len(rs) / n:.0%}); target AFTER fill {int((rs.verdict == 'TAF').sum())} "
              f"({(rs.verdict == 'TAF').mean():.0%} of resolved); secondary check agrees {agree:.0%}; unresolved by reason "
              f"{vk[vk.verdict == 'UNRESOLVED'].secondary.value_counts().to_dict()}")
        a = pd.read_parquet(CACHE / f"{k}_allow.parquet")
        c = pd.read_parquet(CACHE / f"{k}_certain.parquet")
        keep_allow = set(vk.loc[vk.verdict == "TAF", "i"].astype(int))
        t = pd.concat([a.loc[[i for i in a.index if i in keep_allow]],
                       c.loc[[i for i in c.index if i not in keep_allow]]]).sort_values("exit_ts").reset_index(drop=True)
        ev = A.evaluate(t, A.FIRMS_COST, True)
        res[k] = (ev, len(rs) / n, agree)
        print(f"  re-scored raw net ${t.net_pnl.sum():,.0f}; $/yr 2016-26 / HOLDOUT: " + " || ".join(
            f"{f} {ev[f]['2016-26']:,.0f} / {ev[f]['HOLDOUT']:,.0f}" for f in A.FIRMS_COST))
        print("  after the SELBIAS haircut (W only meaningful): " + " || ".join(
            f"{f} {ev[f]['HOLDOUT'] * (1 - HAIRCUT[f]):,.0f}" for f in A.FIRMS_COST) + " (HOLDOUT)\n")
    (w, wres, wag), (o, _, _) = res["W"], res["orig"]
    if wres < 0.8 or not (wag >= 0.8):
        print("Decision: INCONCLUSIVE (validity gate failed)")
        return
    cells = [(f, p) for f in A.FIRMS_COST for p in ("2016-26", "HOLDOUT")]
    ok = all(w[f][p] >= 3000 and w[f][p] >= 1.2 * o[f][p] for f, p in cells)
    print(f"Decision: {'W REINSTATED' if ok else 'W STAYS WITHDRAWN'}")


if __name__ == "__main__":
    main()
