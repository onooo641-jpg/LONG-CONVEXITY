"""CFDAGREE (docs/PREREG_CFDAGREE_20261225.md): take the opening trade only when something else confirms it.
uv run python -u -m scripts.cfdagree_20261225 stage1 | p | w | stage2 [quick] | raw | placebo"""
import os
import glob
import multiprocessing as mp
import sys
from dataclasses import replace

import numpy as np
import pandas as pd

import scripts.fp10k_20261225 as N
from scripts.cfdlock_20261225 import BASE
from scripts.fp10k_speed_20261225 import checks

M = {}                                                                      # rule -> rows of the trade table that are taken


def opening(files, nq=None):
    """per New York day: price at 08:30, 09:30, first six minutes, last minute, previous 15:55 close, median range"""
    b = nq if nq is not None else pd.concat([pd.read_parquet(f) for f in files]).drop_duplicates("ts").sort_values("ts")
    b = b[b.ts >= "2014-06-01"]
    t = b.ts.dt.tz_convert("America/New_York")
    b = b.assign(day=t.dt.date.to_numpy(), m=(t.dt.hour * 60 + t.dt.minute).to_numpy())
    r = b[(b.m >= 570) & (b.m < 956)].groupby("day").agg(h=("high", "max"), l=("low", "min"), c=("close", "last"), n=("close", "size"))
    r = r[r.n >= 200]
    f = b[(b.m >= 570) & (b.m <= 575)].groupby("day").agg(o=("open", "first"), c=("close", "last"), h=("high", "max"), l=("low", "min"), v=("volume", "sum"))
    f["last"] = b[b.m == 575].groupby("day").apply(lambda x: x.close.iloc[-1] - x.open.iloc[0], include_groups=False)
    f["pre"] = f.o - b[(b.m >= 510) & (b.m < 570)].groupby("day").open.first()
    f["med"] = (r.h - r.l).rolling(20).median().shift(1).reindex(f.index)
    f["night"] = f.o - r.c.shift(1).reindex(f.index)
    f["vmed"] = f.v.rolling(20).median().shift(1)
    f["mv"] = f.c - f.o
    return f


def rules():
    from ict import data as D
    p = N.load()
    q = opening(None, D.load("1m", False)).reindex(p["real"].day)
    o = {k: opening(sorted(glob.glob(f"data/raw/{k}_v_0_1m_*.parquet"))).reindex(p["real"].day) for k in ("ES", "YM", "RTY")}
    d = np.sign(q.mv.to_numpy())
    same = lambda x: np.where(np.isfinite(x), np.sign(x) == d, True)
    a, b, c = (same(o[k].mv.to_numpy()) for k in ("ES", "YM", "RTY"))
    eff = (q.mv.abs() / (q.h - q.l)).to_numpy()
    p["eff"] = np.where(np.isfinite(eff), eff, 1.).tolist()
    rel = (q.mv.abs() / q.med).to_numpy(), (o["ES"].mv.to_numpy() * d / o["ES"].med.to_numpy())
    M.update({"a ES agrees": a, "b YM agrees": b, "c RTY agrees": c, "d two of three": a.astype(int) + b + c >= 2, "e all three": a & b & c,
              "f 08:30-09:30 same": same(q.pre.to_numpy()), "g 08:30-09:30 opposite": ~same(q.pre.to_numpy()), "h overnight same": same(q.night.to_numpy()),
              "i overnight opposite": ~same(q.night.to_numpy()), "j clean 0.5": ~(eff < .5), "k clean 0.7": ~(eff < .7), "l last minute": same(q["last"].to_numpy()),
              "m stronger than ES": ~(rel[0] < rel[1]), "n volume": ~(q.v < q.vmed).to_numpy()})
    return p, d


def job(j):
    n, a, e, q, s = j
    t = M[n].tolist() if n else None
    return j, np.array([N.stats(N.run(p if t is None else [x for x in p if t[x[0]]], a, e)) for p in N.paths(q, s)])


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, sorted(set(jobs), key=str), chunksize=1))


def stage1():
    p, d = rules()
    r, y = p["real"], np.array([str(x)[:4] for x in p["real"].day])
    R = (r.pts / r.S).to_numpy()
    m = (y >= "2016") & (y < "2024")
    m3 = lambda k: (R[k].mean(), R[k].std() / np.sqrt(k.sum()))
    side = np.array([1 if x > 0 else -1 for x in d])
    print(f"trades 2016-23 {m.sum()}, average {R[m].mean():+.3f} stops; opening move known on {np.mean(d[m] != 0):.1%}; up signals {np.mean(side[m] > 0):.0%}")
    SS = (701, 702, 703)
    o = many([(n, BASE, "66", "16-23", s) for n in (None, *M) for s in SS])
    al = lambda n: np.concatenate([o[(n, BASE, "66", "16-23", s)] for s in SS])
    b = al(None)
    print("today", N.line(b))
    for n, k in M.items():
        (x, sx), (z, sz) = m3(m & k), m3(m & ~k)
        t = (x - z) / np.hypot(sx, sz)
        h = [R[g & k].mean() - R[g & ~k].mean() for g in (m & (y < "2020"), m & (y >= "2020"))]
        w = al(n)
        g = w[:, 0].mean() / b[:, 0].mean() - 1
        bad = checks(w, b, None, None) + (["days"] if N.med(w[:, 2]) > N.med(b[:, 2]) else []) + (["+5%"] if g < .05 else []) + (["t"] if t < 2 or min(h) <= 0 else [])
        print(f"{n:24s} taken {k[m].mean():4.0%} | taken {x:+.3f}, skipped {z:+.3f}, t {t:+.1f}, halves {h[0]:+.2f} {h[1]:+.2f} | {g:+6.1%} | {N.line(w)} | {bad or 'ok'}")


def part_p():
    rules()
    from itertools import product
    SS, G = (701, 702), []
    for cc, cf in product((0., .3, .4, .5), repeat=2):
        for r00, r0, r1 in (product(((.009, 5.), (.014, 15.84)), (.008, .011), (.014, .017)) if cf else [((.009, 5.), .008, .014)]):
            G.append(replace(BASE, cc=cc, cf=cf, rf00=r00[0], lv00=r00[1], rf0=r0, rf1=r1))
    o = many([(None, a, "66", "16-23", s) for a in [BASE, *G] for s in SS])
    al = lambda a: np.concatenate([o[(None, a, "66", "16-23", s)] for s in SS])
    b = al(BASE)
    print("today", N.line(b))
    rows = []
    for a in G:
        w = al(a)
        g = w[:, 0].mean() / b[:, 0].mean() - 1
        bad = checks(w, b, None, None) + (["days"] if N.med(w[:, 2]) > N.med(b[:, 2]) else []) + (["+5%"] if g < .05 else [])
        rows.append((len(bad), -g, f"{g:+6.1%} | clean challenge {a.cc}, funded {a.cf} | {a.rf00:.1%} {a.rf0:.1%} {a.rf1:.1%} | {N.line(w)} | {bad or 'ok'}"))
    print("passing", sum(x[0] == 0 for x in rows), "of", len(rows))
    print("\n".join(x[2] for x in sorted(rows)[:14]))
    print("fastest\n" + "\n".join(x[2] for x in sorted(rows, key=lambda x: float(x[2].split("first money day")[1].split("(")[0]))[:4]))


def later(th, times=(577, 590, 605, 615, 630)):
    """messy mornings: the first later look (minute of the last closed bar) where the move since 09:30 is clean -> trade rows from NQ bars"""
    from ict import data as D
    p = N.load()
    r = p["real"]
    b = D.load("1m", False)
    b = b[b.ts >= "2015-01-01"]
    t = b.ts.dt.tz_convert("America/New_York")
    mn = (t.dt.hour * 60 + t.dt.minute).to_numpy()
    k = (mn >= 570) & (mn < 955)
    day, mn = t.dt.date.to_numpy()[k], mn[k]
    O, H, L, C = (b[c].to_numpy(float)[k] for c in ("open", "high", "low", "close"))
    at = {x: i for i, x in reversed(list(enumerate(day)))}
    end = {x: i for i, x in enumerate(day)}
    out = {}
    for i, x in enumerate(r.day):
        if x not in at:
            continue
        s, z = at[x], end[x] + 1
        m = mn[s:z]
        for c in (575, *times):
            j = np.searchsorted(m, c + 1)
            if j >= len(m) or m[0] != 570:
                break
            o, hi, lo, cl = O[s], H[s:s + j].max(), L[s:s + j].min(), C[s + j - 1]
            if cl == o or abs(cl - o) / max(hi - lo, 1e-9) < th:
                continue
            d, e, S = np.sign(cl - o), O[s + j], r.S.iloc[i]
            up, dn = ((H[s + j:z] - e), (e - L[s + j:z])) if d > 0 else ((e - L[s + j:z]), (H[s + j:z] - e))
            a, g = np.argmax(dn >= S) if (dn >= S).any() else 10**6, np.argmax(up >= 8 * S) if (up >= 8 * S).any() else 10**6
            q = min(a, g, z - s - j - 1)
            pts = -S if a <= g and a < 10**6 else 8 * S if g < 10**6 else d * (C[z - 1] - e)
            out[i] = (c, int(m[j]), int(m[j + q]), S, e, pts, min(dn[:q + 1].max(), S), max(0., up[:q + 1].max()))
            break
    return out


def part_w():
    p, _ = rules()
    r, y = p["real"], np.array([str(x)[:4] for x in p["real"].day])
    R = (r.pts / r.S).to_numpy()
    chk = later(-1.)
    k = [i for i in chk if "2016" <= y[i] < "2024"]
    print(f"calibration: normal entry from bars {np.mean([chk[i][5] / chk[i][3] for i in k]):+.3f} stops against {R[k].mean():+.3f} in the table, same sign {np.mean([(chk[i][5] > 0) == (R[i] > 0) for i in k]):.1%}")
    for th in (.4, .5, .6):
        o = later(th)
        w = {i: v for i, v in o.items() if v[0] > 575 and "2016" <= y[i] < "2024"}
        x = np.array([v[5] / v[3] for v in w.values()]) - np.array([1 / 44.] * len(w))
        h = np.array([y[i] < "2020" for i in w])
        print(f"clean {th}: later trades {len(w)}, average {x.mean():+.3f} (1 point worse at today's stop), t {x.mean() / x.std() * len(x) ** .5:+.1f}, halves {x[h].mean():+.2f} {x[~h].mean():+.2f} | by look " +
              ", ".join(f"{(c + 1) // 60:02d}:{(c + 1) % 60:02d} {np.mean([v[0] == c for v in w.values()]):.0%} {np.mean([v[5] / v[3] for v in w.values() if v[0] == c]):+.2f}" for c in (577, 590, 605, 615, 630)))


# AFTERPAY (1 Jan 2027): FundingPips $10K trades 1.55% once $308 ahead, was 1.4%. Figures of that plan made before 2 Jan 2027: put FILE4=.014 in front of their commands
VER = {"A": dict(cf=.5, rf00=.014, lv00=15.84, rf0=.011, rf1=float(os.environ.get("FILE4", ".0155"))), "B": dict(cf=.5)}


def stage2(quick, SS=range(711, 723)):
    rules()
    t = "quick" if quick else "slow"
    B = replace(BASE, **(N.QUICK if quick else {}))
    X = [("66", 0.), ("full", 0.), ("bad", 0.)] + ([] if quick else [("66", .05)])
    r = many([(None, replace(a, slip=z), e, q, s) for a in (B, *(replace(B, **v) for v in VER.values())) for e, z in X for q in N.POOLS for s in SS])
    for n, v in VER.items():
        fail = []
        for e, z in X:
            for q in N.POOLS:
                b, w = (np.concatenate([r[(None, replace(a, slip=z), e, q, s)] for s in SS]) for a in (B, replace(B, **v)))
                g = w[:, 0].mean() / b[:, 0].mean() - 1
                bad = checks(w, b, None, None) + (["days"] if N.med(w[:, 2]) > N.med(b[:, 2]) else [])
                bad = bad + (["+5%"] if g < (.0 if quick else .05) else []) if e == "66" and not z else ["profit"] if g < -.01 else []
                fail += [f"{e}{' slip' if z else ''} {q} {x}" for x in bad]
                print(f"{t} {n} | {e:4s}{' slip' if z else ''} | {q} | today {N.line(b)}\n{'new':>28s} {N.line(w)} | profit {g:+.1%}")
        print(f"RESULT {t} {n}:", "PASS" if not fail else "FAIL: " + "; ".join(fail))


def placebo():
    """the clean label shuffled over the days"""
    p, _ = rules()
    SS, real = (741, 742, 743), list(p["eff"])
    A = replace(BASE, **VER["A"])
    out = {}
    for k in range(21):
        if k:
            g = np.random.default_rng(1000 + k)
            y = np.array([str(x) >= "2024" for x in p["real"].day])
            e = np.array(real)
            for m in (y, ~y):
                e[m] = g.permutation(e[m])
            p["eff"] = e.tolist()
        r = many([(None, A, "66", q, s) for q in N.POOLS for s in SS])
        for q in N.POOLS:
            out[k, q] = np.concatenate([r[(None, A, "66", q, s)] for s in SS])[:, 0].mean()
    for q in N.POOLS:
        v = sorted(out[k, q] for k in range(1, 21))
        print(f"{q}: real label {out[0, q]:,.0f}/yr; shuffled labels average {np.mean(v):,.0f}, best {v[-1]:,.0f}, worst {v[0]:,.0f}; beaten {sum(x < out[0, q] for x in v)} of 20")


def stress():
    """information only: other thresholds, and how much of the clean-messy gap may be luck (a share of the days gets a random label)"""
    p, _ = rules()
    SS, real = (751, 752, 753), np.array(p["eff"])
    A = replace(BASE, **VER["A"])
    y = np.array([str(x) >= "2024" for x in p["real"].day])
    arms = [("today", BASE)] + [(f"clean {c}", replace(A, cf=c)) for c in (.3, .4, .45, .5, .55, .6, .7)]
    r = many([(None, a, "66", q, s) for _, a in arms for q in N.POOLS for s in SS])
    al = lambda r, a, q: np.concatenate([r[(None, a, "66", q, s)] for s in SS])
    for n, a in arms:
        print(f"{n:12s} " + " / ".join(f"{al(r, a, q)[:, 0].mean():6,.0f} a year, day {N.med(al(r, a, q)[:, 2]):.0f}" for q in N.POOLS))
    for share in (.25, .5, .75):
        out = {q: [] for q in N.POOLS}
        for k in range(8):
            g, e = np.random.default_rng(50 + k), real.copy()
            for m in (y, ~y):
                j = np.flatnonzero(m)
                j = j[g.random(len(j)) < share]
                e[j] = g.permutation(e[j])
            p["eff"] = e.tolist()
            r = many([(None, A, "66", q, s) for q in N.POOLS for s in SS])
            [out[q].append(al(r, A, q)[:, 0].mean()) for q in N.POOLS]
        print(f"{share:.0%} of the labels random: " + " / ".join(f"{np.mean(v):6,.0f} a year" for v in out.values()))


def label():
    """the futures label per day (a derived number), for the comparison with US100 bars on GitHub"""
    p, _ = rules()
    pd.DataFrame(dict(day=[str(x) for x in p["real"].day], clean=np.round(p["eff"], 4))).query("day >= '2023-10-01'").to_csv("data/public/cfdagree_clean.csv", index=False)


def split(name, R, clean):
    a, b = R[clean], R[~clean]
    print(f"{name:14s} trades {len(R):5d} | clean {len(a) / len(R):.0%} {a.mean():+.3f} | messy {b.mean():+.3f} | t of the difference {(a.mean() - b.mean()) / np.hypot(a.std() / len(a) ** .5, b.std() / len(b) ** .5):+.1f}")


def raw():
    """clean against messy, stops; the trade table by period, then futures where the threshold was not found"""
    from ict import data as D
    p, _ = rules()
    r, y = p["real"], np.array([str(x)[:4] for x in p["real"].day])
    R, c = (r.pts / r.S).to_numpy(), np.array(p["eff"]) >= .5
    for n, m in (("2016-23", (y >= "2016") & (y < "2024")), ("2024-26", y >= "2024"), *((k, y == k) for k in sorted(set(y)))):
        split(n, R[m], c[m])
    for mk in ("NQ", "ES", "YM", "RTY"):
        b = D.load("1m", False) if mk == "NQ" else pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(f"data/raw/{mk}_v_0_1m_*.parquet"))]).drop_duplicates("ts").sort_values("ts")
        t = b.ts.dt.tz_convert("America/New_York")
        mn = (t.dt.hour * 60 + t.dt.minute).to_numpy()
        k = (mn >= 570) & (mn < 955)
        x = pd.DataFrame({c: b[c].to_numpy(float)[k] for c in ("open", "high", "low", "close")})
        x["m"], x["day"] = mn[k], t.dt.date.to_numpy()[k]
        g = x.groupby("day").agg(h=("high", "max"), l=("low", "min"), n=("m", "size"))
        g = g[g.n >= 200]
        med = (g.h - g.l).rolling(20).median().shift(1)
        out = []
        for day, z in x.groupby("day"):
            M_ = med.get(day, np.nan)
            m = z.m.to_numpy()
            j = np.searchsorted(m, 576)
            if not np.isfinite(M_) or m[0] != 570 or j >= len(m):
                continue
            O, H, L, C = (z[c].to_numpy() for c in ("open", "high", "low", "close"))
            mv, S = C[j - 1] - O[0], .125 * M_
            if not mv:
                continue
            d, e = np.sign(mv), O[j]
            up, dn = (H[j:] - e, e - L[j:]) if d > 0 else (e - L[j:], H[j:] - e)
            a, q = (np.argmax(v) if v.any() else 10**6 for v in (dn >= S, up >= 8 * S))
            out.append((day.year, abs(mv) / (H[:j].max() - L[:j].min()), -1. if a <= q and a < 10**6 else 8. if q < 10**6 else d * (C[-1] - e) / S))
        o = np.array(out)
        for lo, hi in (((2010, 2015),) if mk == "NQ" else ((2010, 2015), (2016, 2023), (2024, 2026))):
            m = (o[:, 0] >= lo) & (o[:, 0] <= hi)
            if m.sum() > 100:
                split(f"{mk} {lo}-{hi}", o[m, 2], o[m, 1] >= .5)


if __name__ == "__main__":
    A = sys.argv[1:]
    {"stage1": stage1, "p": part_p, "w": part_w, "raw": raw, "placebo": placebo, "label": label, "stress": stress}[A[0]]() if A[0] != "stage2" else stage2("quick" in A)
