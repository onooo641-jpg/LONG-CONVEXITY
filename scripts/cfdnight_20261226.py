"""CFDNIGHT (docs/PREREG_CFDNIGHT_20261226.md): any second, independent US100 trade at any hour of the day?"""
import sys

import numpy as np
import pandas as pd

from ict import data as D

COST = 1.5e-4
END = 1380  # 17:00 New York, minutes after 18:00
RTH0, RTH1 = 930, 1320  # 09:30 and 16:00
FLAT = 1315  # 15:55
STOPS = (0.125, 0.25, 0.5)
EXITS = (60, 120, 240, "0925", "1555")
ENTRIES = [m for m in range(6, 1270, 30)]
SIGS = ("long", "prev", "prevlast", "night", "day", "last30", "last120", "afterdown", "afterup")


def load():
    d = pd.read_parquet(D.PROCESSED_DIR / "nq_1m.parquet")
    t = pd.to_datetime(d.ts, utc=True).dt.tz_convert("America/New_York")
    s = t + pd.Timedelta(hours=6)
    m = (s.dt.hour * 60 + s.dt.minute).to_numpy()
    day = s.dt.tz_localize(None).dt.normalize()
    keep = m < END
    days, idx = np.unique(day[keep].to_numpy(), return_inverse=True)
    a = np.full((4, len(days), END), np.nan)
    for i, c in enumerate(("open", "high", "low", "close")):
        a[i, idx, m[keep]] = d[c].to_numpy()[keep]
    ok = np.isfinite(a[3][:, RTH0:RTH1]).sum(1) > 300
    return pd.DatetimeIndex(days[ok]), a[:, ok]


def main():
    days, (O, H, L, C) = load()
    yr = days.year.to_numpy()
    F = pd.DataFrame(C).ffill(axis=1).to_numpy()
    rng = np.nanmax(H, 1) - np.nanmin(L, 1)
    med = pd.Series(rng).rolling(20).median().shift(1).to_numpy()
    first = np.array([r[np.isfinite(r)][0] for r in O])
    prev = np.r_[np.nan, (F[:, RTH1 - 1] - O[:, RTH0])[:-1]]
    prevl = np.r_[np.nan, (F[:, RTH1 - 1] - F[:, RTH1 - 61])[:-1]]
    masks = {"A": yr <= 2019, "B": (yr >= 2020) & (yr <= 2023), "C": yr >= 2024}
    rows, series = [], {}
    HI, LO = np.where(np.isfinite(H), H, -np.inf), np.where(np.isfinite(L), L, np.inf)
    for e in ENTRIES:
        ent = O[:, e]
        last = F[:, e - 1]
        sg = {"long": np.ones(len(ent)), "prev": np.sign(prev), "prevlast": np.sign(prevl), "night": np.sign(last - first),
              "last30": np.sign(last - F[:, e - 31]) if e > 31 else None, "last120": np.sign(last - F[:, e - 121]) if e > 121 else None,
              "day": np.sign(last - O[:, RTH0]) if e >= 936 else None,
              "afterdown": np.where(prev < 0, 1.0, 0.0), "afterup": np.where(prev > 0, 1.0, 0.0)}
        for s in STOPS:
            st = s * med
            hit = {}
            for w in (1, -1):
                lev = ent - w * st
                bad = (LO[:, e:FLAT] <= lev[:, None]) if w == 1 else (HI[:, e:FLAT] >= lev[:, None])
                hit[w] = np.where(bad.any(1), bad.argmax(1), 10**6)
            for x in EXITS:
                xe = {"0925": 925, "1555": FLAT}.get(x) or min(e + x, FLAT)
                if x == "0925" and e >= 870:
                    continue
                if x in (60, 120, 240) and e + x > FLAT:
                    continue
                out = np.where(np.isfinite(O[:, xe]), O[:, xe], F[:, xe - 1])
                res = {}
                for w in (1, -1):
                    lev = ent - w * st
                    h = hit[w]
                    j = np.minimum(e + h, FLAT - 1)
                    op = O[np.arange(len(ent)), j]
                    fill = np.where(w * (op - lev) < 0, op, lev)
                    p = np.where(e + h < xe, fill, out)
                    res[w] = (w * (p - ent) - COST * ent) / st
                for k, g in sg.items():
                    if g is None:
                        continue
                    for q in (1, -1):
                        z = q * g
                        r = np.where(z > 0, res[1], np.where(z < 0, res[-1], np.nan))
                        key = (k, q, e, x, s)
                        series[key] = r.astype(np.float32)
                        row = list(key)
                        for n in "ABC":
                            v = r[masks[n]]
                            v = v[np.isfinite(v)]
                            row += [len(v), v.mean(), v.mean() / v.std() * len(v) ** 0.5]
                        rows.append(row)
    t = pd.DataFrame(rows, columns=["sig", "q", "e", "x", "s", "nA", "mA", "tA", "nB", "mB", "tB", "nC", "mC", "tC"])
    t["x"] = t.x.astype(str)
    clock = lambda e: f"{(18 + e // 60) % 24:02d}:{e % 60:02d}"
    print(f"{len(t):,} settings; sessions A {masks['A'].sum()}, B {masks['B'].sum()}, C {masks['C'].sum()}")
    # chance level: how many of the settings reach t 3 in 2010-19
    c = t[(t.sig == "day") & (t.e == 936)]
    print("\ncontrol (sign since 09:30, 09:36 to 15:55, the bot's own idea without target):")
    print(c[(c.x == "1555") & (c.q == 1)].drop(columns=["sig"]).round(3).to_string(index=False))
    u = t[~((t.sig == "day") & (t.e == 936))].copy()
    print("\nt >= 3.0 on 2010-19:", (u.tA >= 3).sum(), "| t <= -3.0 before..", (u.tA <= -3).sum())
    nb = []
    ix = u.set_index(["sig", "q"]).sort_index()
    top = u[u.tA >= 3.0].copy()
    for r in top.itertuples():
        g = ix.loc[(r.sig, r.q)]
        near = g[((g.e - r.e).abs() <= 30) & ~((g.e == r.e) & (g.x == r.x) & (g.s == r.s))]
        nb.append(near.tA.median())
    top["near"] = nb
    print("with neighbours >= 1.5:", (top.near >= 1.5).sum())
    top["block"] = top.e // 180
    top = top[top.near >= 1.5].sort_values("tA", ascending=False).drop_duplicates(["sig", "q", "block"]).head(10)
    top["entry"] = [clock(e) for e in top.e]
    print("\ncandidates chosen on 2010-19, then 2020-23 and 2024-26")
    print(top[["sig", "q", "entry", "x", "s", "nA", "mA", "tA", "near", "mB", "tB", "mC", "tC"]].round(3).to_string(index=False))
    ctl = series[("day", 1, 936, "1555", 0.125)]
    print()
    late = yr >= 2020
    for r in top.itertuples():
        x = r.x if r.x in ("0925", "1555") else int(r.x)
        v = series[(r.sig, r.q, r.e, x, r.s)]
        p = v[late & np.isfinite(v)]
        tp = p.mean() / p.std() * len(p) ** 0.5
        both = late & np.isfinite(v) & np.isfinite(ctl)
        rho = np.corrcoef(v[both], ctl[both])[0, 1]
        good = r.mB > 0 and r.tB >= 1.65 and r.mC > 0 and tp >= 2.5 and rho < 0.3
        print(f"{r.sig} {r.q:+d} {r.entry} exit {r.x} stop {r.s}: pooled 2020-26 {p.mean():+.3f} R, t {tp:.2f}, corr {rho:+.2f} -> {'SURVIVES' if good else 'out'}")
    # information: how well does the 2010-19 ranking carry over at all
    print("\nrank correlation of t (2010-19 vs 2020-23, 2020-23 vs 2024-26):", round(u.tA.corr(u.tB, method="pearson"), 3), round(u.tB.corr(u.tC), 3))


if __name__ == "__main__":
    main()
