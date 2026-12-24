"""CFDTINY (docs/PREREG_CFDTINY_20261224.md): starts of $100 to $1,000: first account, stepping up after the first payout, when to add Lucid.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv LEAN_SEED=1 uv run python -u -m scripts.cfdtiny_20261224   (seed 2 too; then TINY=report)
"""
import datetime as dt
import itertools
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdsecond_20261224 as S

K, PR, E, W, C, G, A = S.K, S.PR, S.E, S.W, S.C, S.G, S.A
STARTS = (100., 200., 350., 500., 750., 1000.)
PL = list(itertools.product(("FP", "FPmax", "X", "XF", "W", "P"), ("T0", "T1"), (None, 0., 1000., 2000.)))
STEP = {"T1": 2, "T3": 3, "T4": 4}
if os.environ.get("TINY_G"):                                              # addendum G
    STARTS, PL = (350., 500., 750.), [("FP", "T0", None)] + list(itertools.product(("FP",), STEP, (None, 2000.)))
TAG = "G" if os.environ.get("TINY_G") else ""
if os.environ.get("TINY_G") == "H":                                       # repeat of the pass, plus $250 and $1,000 as information
    TAG, STARTS, PL = "H", (250., 350., 500., 750., 1000.), [("FP", "T0", None), ("FP", "T0", 0.), ("FP", "T3", None), ("FP", "T3", 0.), ("FP", "T3", 2000.)]
ACT = {z: E.FX[z] for z in (10, 25, 50)}


def size(k, room, top=50):
    z = [z for z, c in W.F[k][1].items() if sum(c) <= room and z <= top]
    return max(z) if z else None


def grow(lv, lu, cash0, plan, old=False):
    s1, s2, gate = plan
    z0, t0 = E.first_size(cash0), dt.date.fromisoformat(C.LO)
    cash, op, due, npay, y1, slots, bill, first = cash0, [], [], 0, None, [], None, None

    def buy(k, z, d):
        nonlocal cash
        fee, act = W.F[k][1][z]
        ev, lost = lv.get(k, z, d)
        cash -= fee
        paid = dt.date(2000, 1, 1)
        if act:                                                           # pay-after-pass: money needed on the day of passing, otherwise the pass is lost
            paid = ev[0][0] if ev and ev[0][1] < 0 else None
            ev = ev[1:] if paid else []
        op.append([k, z, lost, paid, fee, act, ev])
        if not act:
            due.extend((t + dt.timedelta(5), a * z / W.FULL[k] * (1 - E.FM.FX)) for t, a in ev)

    for d in lv.days:
        if (d - t0).days >= 730:
            break
        for e in [e for e in due if e[0] <= d]:
            due.remove(e)
            cash += e[1]
            npay += e[1] > 0
        for g in slots[:]:
            while g and g[0][0] <= d:
                t, a = g.pop(0)
                if a > 0:
                    due.append((t + dt.timedelta(5), a * (1 - E.FM.FX)))
                elif cash + a < 0:
                    slots.remove(g)
                    break
                else:
                    cash += a
        if slots and d >= bill:
            bill += dt.timedelta(30)
            if cash >= PR.CROSS:
                cash -= PR.CROSS
            else:
                slots = []
        op = [a for a in op if a[2] is None or a[2] >= d]
        for a in op[:]:
            if a[5] and a[3] is not None and a[3] <= d:
                if cash >= a[5]:
                    cash -= a[5]
                    due += [(t + dt.timedelta(5), v * a[1] / W.FULL[a[0]] * (1 - E.FM.FX)) for t, v in a[6]]
                    a[3], a[5] = dt.date(2000, 1, 1), 0
                else:
                    op.remove(a)
        has = lambda k: any(a[0] == k for a in op)
        owed = lambda: sum(a[5] for a in op if not old or a[3] is None or a[3] > d)   # old: a challenge that passes on the day it is bought is not reserved for (CFDSECOND)
        if not npay:
            if s1 in ("X", "XF") and not has("fxify"):
                z = size("fxify", cash - (111 if s1 == "XF" else 0))
                if z:
                    buy("fxify", z, d)
            k = {"W": "wsf", "P": "prime"}.get(s1, "fpips")
            if s1 != "X" and not has(k):
                z = size(k, cash - owed(), {"FP": z0, "XF": 10}.get(s1, 50))
                if z:
                    buy(k, z, d)
        else:
            if first is None:
                first = (d - t0).days
            if gate is not None and bill is None and cash >= gate and cash - PR.FIRST - PR.CROSS - owed() >= 2 * sum(a[4] for a in op):
                f = list(lu.flows(d, 1))
                cash -= PR.FIRST + PR.CROSS
                bill = d + dt.timedelta(30)
                if f:
                    f[0] = (f[0][0], f[0][1] + PR.FIRST)
                slots.append(f)
            for k in E.ORD["a"]:
                own = [a[1] for a in op if a[0] == k]
                z = (z0 if k == "fpips" else W.FULL[k] if k in ("fin1", "flex") else 50) if cash < 1e4 else W.FULL[k]
                if s2 in STEP and cash < 1e4:
                    if k == "fpips":
                        z = size(k, cash / STEP[s2], 100 if cash >= 5000 else 50)
                    elif k == "fxify":
                        z = max([y for y, c in ACT.items() if c <= (cash - 5) / 3], default=None)
                if z is None or own and not (s2 in STEP and k == "fpips" and len(own) == 1 and z > own[0]):
                    continue
                if len(op) >= 1 + npay:
                    break
                fee, act = W.F[k][1][z]
                if cash - fee - act - owed() >= 2 * sum(a[4] for a in op):
                    buy(k, z, d)
        if y1 is None and (d - t0).days >= 365:
            y1 = cash - cash0
    return y1, cash - cash0, first if first is not None else np.nan


def gjob(j):
    q, h = j
    lv, lu = S.Lives(q, h, 1.), PR.Lucid(G["paths"][q][h])
    if h < 3 and not TAG:
        assert np.allclose(grow(lv, lu, 1000., ("FP", "T0", 0.), True)[:2], S.grow(lv, lu, 1000., "base")), (q, h)
    return j, [[grow(lv, lu, c, v) for c in STARTS] for v in PL]


def report():
    a = {q: [np.load(f"data/cache/cfdtiny{TAG}_{q}_{s}.npy") for s in (1, 2)] for q in ("16-23", "24-26")}   # history, plan, start, (year 1, two years, first payout day)
    st = {}
    for q, x in a.items():
        big = np.array([(y[:, :, :, 1] < -.5 * np.array(STARTS)).mean(0) for y in x]) * 100
        win = np.array([(y[:, :, :, 1] >= 1e4).mean(0) for y in x]) * 100
        st[q] = big, win, np.mean([np.median(y[:, :, :, 0], 0) for y in x], 0), np.mean([np.median(y[:, :, :, 1], 0) for y in x], 0), np.mean([y[:, :, :, 0].mean(0) for y in x], 0), np.mean([np.nanmedian(y[:, :, :, 2], 0) for y in x], 0)
    f = lambda q, i, s: f"success {st[q][1][:, i, s].mean():.1f}% ({st[q][1][0, i, s]:.1f}/{st[q][1][1, i, s]:.1f}), big loss {st[q][0][:, i, s].mean():.1f}% ({st[q][0][0, i, s]:.1f}/{st[q][0][1, i, s]:.1f}), year 1 median {st[q][2][i, s]:,.0f} average {st[q][4][i, s]:,.0f}, 2 years median {st[q][3][i, s]:,.0f}, first payout day {st[q][5][i, s]:.0f}"
    for s, c in enumerate(STARTS):
        b = PL.index(("FP", "T0", 0. if c >= 1000 else None))
        big, win = st["16-23"][0][:, :, s].mean(0), st["16-23"][1][:, :, s].mean(0)
        ok = [i for i in range(len(PL)) if c < 500 or big[i] <= big[b] + 1e-9]
        i = max(ok, key=lambda i: (win[i], -big[i]))
        print(f"\n${c:,.0f} start")
        for t, k in (("present", b), ("chosen", i)):
            for q in ("16-23", "24-26"):
                print(f"  {t:8s} {str(PL[k]):22s} {q}: {f(q, k, s)}")
        B, V = st["24-26"][0][:, :, s], st["24-26"][1][:, :, s]
        print("  ->", "information" if c < 500 else "ADOPT" if (V[:, i] >= V[:, b] + 3).all() and B[:, i].mean() <= B[:, b].mean() + 1e-9 else "keep present")
        print("  best of each first account on 2016-23 (2024-26 in brackets), success / big loss:", "; ".join(
            f"{n} {PL[k][1]} {PL[k][2]}: {win[k]:.0f}/{big[k]:.0f} ({V[:, k].mean():.0f}/{B[:, k].mean():.0f})" for n in dict.fromkeys(p[0] for p in PL)
            for k in [max((i for i in range(len(PL)) if PL[i][0] == n), key=lambda i: (win[i], -big[i]))]))


def report_g():
    a = {(q, s): np.load(f"data/cache/cfdtinyG_{q}_{s}.npy") for q in ("16-23", "24-26") for s in (1, 2, 3, 4)}
    t = lambda q, ss, i, s: [np.mean([f(a[q, k][:, i, s]) for k in ss]) for f in (lambda y: (y[:, 1] >= 1e4).mean() * 100, lambda y: (y[:, 1] < -.5 * STARTS[s]).mean() * 100, lambda y: np.median(y[:, 0]), lambda y: y[:, 0].mean(), lambda y: np.median(y[:, 1]))]
    for s, c in enumerate(STARTS):
        print(f"\n${c:,.0f} start: success / big loss / year 1 median / average / 2 years median; 2016-23 seeds 1+2 | 3+4 | 2024-26 seeds 1+2 | 3+4")
        for i, p in enumerate(PL):
            print(f"  {p[1]} {p[2]!s:7s}", " | ".join("{:.1f}/{:.1f}/{:,.0f}/{:,.0f}/{:,.0f}".format(*t(q, ss, i, s)) for q in ("16-23", "24-26") for ss in ((1, 2), (3, 4))))
        u = [t("16-23", (1, 2), i, s) for i in range(len(PL))]
        i = max((i for i in range(len(PL)) if u[i][1] <= u[0][1] + 1 + 1e-9), key=lambda i: (u[i][0], -u[i][1]))
        ok = all(t(q, (3, 4), i, s)[0] >= t(q, (3, 4), 0, s)[0] + 3 - 1e-9 and t(q, (3, 4), i, s)[1] <= t(q, (3, 4), 0, s)[1] + 1 + 1e-9 for q in ("16-23", "24-26"))
        print("  chosen", PL[i], "->", "ADOPT" if i and ok else "keep present")


def report_h():
    for q in ("16-23", "24-26"):
        x = [np.load(f"data/cache/cfdtinyH_{q}_{s}.npy") for s in (3, 4)]
        g = [np.load(f"data/cache/cfdtinyG_{q}_{s}.npy") for s in (3, 4)]
        print(f"\n{q}, seeds 3+4; repeat identical:", all(np.array_equal(a[:, i][:, 1:4], b[:, j], equal_nan=True) for a, b in zip(x, g) for i, j in ((0, 0), (2, 3), (4, 4))))
        for s, c in enumerate(STARTS):
            for i, p in enumerate(PL):
                m = lambda f: np.mean([f(a[:, i, s]) for a in x])
                print(f"  ${c:5,.0f} {p[1]} {p[2]!s:6s} success {m(lambda y: (y[:, 1] >= 1e4).mean()):.1%} big loss {m(lambda y: (y[:, 1] < -.5 * c).mean()):.1%} in profit after 1 year {m(lambda y: (y[:, 0] > 0).mean()):.1%} year 1 median {m(lambda y: np.median(y[:, 0])):,.0f} average {m(lambda y: y[:, 0].mean()):,.0f} | 2 years median {m(lambda y: np.median(y[:, 1])):,.0f} | first payout day {m(lambda y: np.nanmedian(y[:, 2])):.0f}, never {m(lambda y: np.isnan(y[:, 2]).mean()):.1%}")


def main():
    C.setup()
    W.NZ = A.NZ = G["nz"]
    K.engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    W.BK = A.book()
    PR.zbook()
    seed = os.environ["LEAN_SEED"]
    old = np.random.default_rng
    np.random.default_rng = lambda s=None: old(int(seed))
    C.lay_paths()
    np.random.default_rng = old
    with mp.get_context("fork").Pool(4) as p:
        for q in os.environ.get("TINY_POOL", "16-23,24-26").split(","):
            np.save(f"data/cache/cfdtiny{TAG}_{q}_{seed}.npy", np.array([v for _, v in sorted(p.imap_unordered(gjob, [(q, h) for h in range(200)], chunksize=2), key=lambda t: t[0][1])], float))


if __name__ == "__main__":
    if os.environ.get("TINY") == "report":
        {"": report, "G": report_g, "H": report_h}[TAG]()
    else:
        main()
