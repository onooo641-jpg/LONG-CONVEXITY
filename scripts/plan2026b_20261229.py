"""Description only: the plan's 2026 with the days after 28 October added: results from FundingPips' own past prices (PAST_PRICES.txt, never committed) and the trial,
clean mornings from docs/jx_runs/newdays_clean_20261229.csv. Winners get the same haircut as the rest of 2024-26.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.plan2026b_20261229 <PAST_PRICES.txt>"""
import datetime as dt
import multiprocessing as mp
import sys

FILE = sys.argv[1]
import numpy as np
import pandas as pd

import scripts.planyears_20261229 as Y

N, T = Y.N, Y.T
LAST = dt.date(2026, 12, 28)


def new_days(p):
    n = len(p["t"]["full"]["S"])
    old = [str(x)[:10] for x in p["real"].day][:n]
    f = pd.read_csv(FILE, skiprows=1)
    f = f[pd.to_numeric(f.R, errors="coerce").notna()]
    f["day"] = f.day.str.replace(".", "-")
    f = f[["day", "stop_pts", "entry", "exit", "exit_ny", "R"]].astype({"R": float, "stop_pts": float, "entry": float})
    f = pd.concat([f, pd.DataFrame([dict(day="2026-12-28", stop_pts=59.74, entry=27745.32, exit="stop", exit_ny="10:10:00", R=-1.)])])
    f = f[f.day > max(old)].merge(pd.read_csv("docs/jx_runs/newdays_clean_20261229.csv"), on="day").sort_values("day")
    a, b = (np.array(p["t"][e]["pts"], float) for e in ("66", "full"))
    k = (np.array(old) >= "2024") & (b > 0)
    cut = float(np.median(a[k] / b[k]))
    m = []
    for r in f.itertuples():
        o = pd.Timestamp(r.day + " 09:35", tz="America/New_York")
        x = pd.Timestamp(f"{r.day} {r.exit_ny if isinstance(r.exit_ny, str) else '12:55' if r.day in ('2026-11-27', '2026-12-24') else '15:55'}", tz="America/New_York")
        mins = [int(z.tz_convert("UTC").tz_localize(None).to_datetime64().astype("datetime64[m]").astype("int64")) for z in (o, x)]
        m.append((r, *mins, x.hour * 60 + x.minute))
    return n, f, cut, m


def extend(p):
    n, f, cut, m = new_days(p)
    size = {k: len(v) for k, v in p.items() if hasattr(v, "__len__") and not isinstance(v, (dict, str))}
    tail = {"ent": [x[1] for x in m], "ex": [x[2] for x in m], "eff": f.eff.tolist(), "slip": [1.] * len(m)}
    for k, s in size.items():
        if s != n or k in ("real",):
            continue
        v = p[k]
        t = tail.get(k, [v[-1] if k in ("pth", "wk") else type(v[0])(0)] * len(m))
        p[k] = v + list(t) if isinstance(v, list) else np.concatenate([v, np.array(t, dtype=v.dtype)])
    for e in ("full", "66"):
        c = cut if e == "66" else 1.
        t = p["t"][e]
        for r, *_ in m:
            z = r.R * r.stop_pts
            pts = z * c if z > 0 else z
            for q, v in (("S", r.stop_pts), ("px", r.entry), ("pts", pts), ("mae", max(-z, 0.) if r.R <= -.98 else min(r.mae, .97) * r.stop_pts), ("mfe", max(pts, min(r.mfe, 8.) * r.stop_pts * c))):
                t[q].append(v)
    for g in (getattr(p["cut"], "values", lambda: [])()):
        if len(g) == n:
            g.extend([1.] * len(m))
    if isinstance(p.get("NEW"), dict):
        for k, v in p["NEW"].items():
            p["NEW"][k] = np.concatenate([v, np.zeros(len(m), bool)])
    for i, (r, _, _, mn) in enumerate(m):
        w = dt.date.fromisoformat(r.day)
        w -= dt.timedelta(w.weekday())
        p["ix"][w] = list(p["ix"].get(w, [])) + [n + i]
        if r.R > 0 and (580 <= mn <= 590 or 595 <= mn <= 605):
            p["nw"][n + i] = 0.                                             # waits for the end of the news window: counted as the same price
    return f, cut


def job(j):
    y, m1, m2 = j
    out = []
    for w, q in Y.real_paths(y):
        if m1 <= w.month <= m2:
            left = (dt.date(y, 12, 28) - w).days
            v, d, k = T.money(T.one(T.C.FP, None, None, 0, q), 154.5)
            got = len(k) > 0 and d[k[0]] <= left
            out.append((got, v[d <= left].sum(), d[k[0]] if got else np.nan, v[k[0]] if got else np.nan))
    return j, np.array(out, float)


if __name__ == "__main__":
    Y.K10.V = Y.K10.setup()
    p = N.load()
    n0 = len(p["t"]["full"]["S"])
    f, cut = extend(p)
    print(f"added {len(f)} days, {f.day.min()} to {f.day.max()}, winners' haircut {cut:.3f}")
    c = f[f.eff >= .5]
    print("clean mornings added:", f"{(c.R > 0).sum()} of {len(c)} won, {c.R.sum():+.1f} stops;", ", ".join(f"{q}: {(g.R > 0).sum()} of {len(g)}, {g.R.sum():+.1f}" for q, g in c.groupby(c.day.str[:7])))
    c = f[f.eff < .5]
    print("messy mornings added:", f"{(c.R > 0).sum()} of {len(c)} won, {c.R.sum():+.1f} stops")
    J = [(y, a, b) for y in range(2016, 2027) for a, b in ((1, 6),)] + [(2026, a, a) for a in range(1, 11)] + [(2026, 1, 9)]
    r = dict(mp.get_context("fork").Pool(4).imap_unordered(job, J, chunksize=1))
    print("money and payouts counted until 28 December of the same year")
    for j in J:
        x = r[j]
        print(f"{j[0]} started in month {j[1]}-{j[2]}: {len(x)} starts | payout {x[:, 0].mean():4.0%} | average {x[:, 1].mean():+6,.0f} | typical day {np.nanmedian(x[:, 2]) if x[:, 0].any() else np.nan:.0f} | first payout {np.nanmedian(x[:, 3]) if x[:, 0].any() else np.nan:.0f}")
