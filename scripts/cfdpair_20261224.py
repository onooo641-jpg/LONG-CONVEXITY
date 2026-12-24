"""CFDPAIR (docs/PREREG_CFDPAIR_20261224.md): PAIR=A early retry, B number of Lucid accounts, C other entry times.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv PAIR=A uv run python -u -m scripts.cfdpair_20261224
"""
import datetime as dt
import multiprocessing as mp
import os
import pickle

import numpy as np
import pandas as pd

import scripts.budget_z_20261208 as Z
import scripts.firmfit_20261208 as FF
import scripts.cfdlean_20261224 as E

W, C, G, A = E.W, E.C, E.G, E.A
CROSS = 49.0
ZB = {}


def zbook():
    """Z at $1,300 as Lucid sees it, grouped by calendar week."""
    t = pickle.load(open("data/cache/futlock_books.pkl", "rb"))["Z"].drop_duplicates("trading_date")
    t = FF.M.capped(FF.C850.recost(t, "A") if hasattr(FF, "C850") else Z.C850.recost(t, "A"), 1200).sort_values("exit_ts").reset_index(drop=True)
    ZB["t"] = t
    wk = np.array([C.FP.week(d) for d in t.trading_date])
    ZB["ix"] = {w: np.where(wk == w)[0] for w in set(wk)}


def zlay(path):
    """Z's trades of the same source weeks as the CFD history, moved by the same number of days."""
    i, sh = path
    day = G["real"].day.to_numpy()
    seen = dict.fromkeys((C.FP.week(day[a]), int(s)) for a, s in zip(i, sh))
    ix = [(k, s) for w, s in seen for k in ZB["ix"].get(w, ())]
    x = ZB["t"].iloc[[k for k, _ in ix]].reset_index(drop=True)
    s = pd.to_timedelta([s for _, s in ix], unit="D")
    x = x.assign(entry_ts=x.entry_ts + s, exit_ts=x.exit_ts + s, trading_date=[a + dt.timedelta(b) for a, (_, b) in zip(x.trading_date, ix)])
    return x.sort_values("exit_ts").reset_index(drop=True)


class Lucid:
    """One account slot from a given day: dated cash flows (fees, resets, payouts, live phase), re-bought after a loss."""

    def __init__(self, path):
        self.t, self.c = zlay(path), {}

    def flows(self, d, n=1):
        if (d, n) not in self.c:
            s0 = pd.Timestamp(d, tz=self.t.entry_ts.dt.tz) - pd.Timedelta(hours=8)
            try:
                r = Z.plan_from([self.t[self.t.entry_ts > s0].reset_index(drop=True)] * n, s0)
                r = r[r.delta != 0].sort_values("ts", kind="mergesort")
                self.c[(d, n)] = [(a.date(), float(v)) for a, v in zip(r.ts, r.delta)]
            except ValueError:
                self.c[(d, n)] = []
        return self.c[(d, n)]


def cross(lv, k, z, d, x):
    """Day a challenge bought on d touches -x before passing (None if it does not): the same account with its challenge loss limit set to x."""
    m = (k, z if W.F[k][2] / (z * 1000.) > .01 else W.FULL[k], None)
    if (m, d, x) not in lv.c:
        R, tf, te = lv.f[m]
        R = E.copy.deepcopy(R)
        for e in R["evals"]:
            e["dd"] = x
        t = G["life"](tf, R, d.isoformat(), C.HI, te=te)[1]
        lv.c[(m, d, x)] = None if t is None else np.datetime64(t, "D").astype(object)
    return lv.c[(m, d, x)]


def grow(lv, lu, cash0, v):
    """E.grow with the adopted plan (order a, reserve 2, full sizes from $10K, leftover rule); v = None, ("O", x) or ("N", accounts at the first payout, accounts later)."""
    z0 = E.first_size(cash0)
    t0 = dt.date.fromisoformat(C.LO)
    cash = low = cash0
    op, due, npay, y1 = [], [], 0, None
    slots, bill = [], None                                                # Lucid groups: [accounts, remaining cash flows]
    hit = None                                                            # Part A: day the newest challenge touched -x
    x = v[1] if v and v[0] == "O" else None
    n1, n2 = v[1:] if v and v[0] == "N" else (0, 0)

    pip = v[1] if v and v[0] == "P" else 0                                # CFDPWP step 2: 1 PipFarm first, 2 together with FundingPips
    alt = v[1] if v and v[0] == "V" else {}                               # Part C2: which trades each later account takes

    def buy(k, z, d):
        nonlocal cash, hit
        fee, act = (149., 0.) if k == "pip" else W.F[k][1][z]
        ev, lost = lu.get(d) if k == "pip" else (lv.alt[alt[k]] if k in alt else lv).get(k, z, d)
        cash -= fee
        u, on = z / W.FULL.get(k, z), dt.date(2100, 1, 1)
        for t, a in ev:
            if a < 0:
                on = t
                due.append((t, -act))
            else:
                due.append((t + dt.timedelta(5), a * u * (1 - E.FM.FX)))
        op.append([k, z, lost, on if act else dt.date(2000, 1, 1), fee, act])
        if x and k == "fpips":
            hit = cross(lv, k, z, d, x)

    def lucid(d, n):
        nonlocal cash, bill
        f = list(lu.flows(d, n))
        cash -= FIRST * n
        if bill is None:
            cash -= CROSS
            bill = d + dt.timedelta(30)
        if f:                                                             # the engine books the first fees at the first event: give them back there
            f[0] = (f[0][0], f[0][1] + FIRST * n)
        slots.append([n, f])

    for d in lv.days:
        if (d - t0).days >= 730:
            break
        for e in [e for e in due if e[0] <= d]:
            cash += e[1]
            npay += e[1] > 0
            due.remove(e)
        for g in slots[:]:
            while g[1] and g[1][0][0] <= d:
                t, a = g[1].pop(0)
                if a > 0:
                    due.append((t + dt.timedelta(5), a * (1 - E.FM.FX)))
                elif cash + a < 0:
                    slots.remove(g)
                    break
                else:
                    cash += a
        if slots and d >= bill:
            bill += dt.timedelta(30)
            if cash >= CROSS:
                cash -= CROSS
            else:
                slots = []
        op = [a for a in op if a[2] is None or a[2] >= d]
        owed = lambda: sum(a[5] for a in op if a[3] > d)
        if not npay:
            if pip and cash >= 149 and not any(a[0] == "pip" for a in op):
                buy("pip", 100, d)
            fp = sum(a[0] == "fpips" for a in op) + (pip == 1)
            if not fp or x and hit and hit < d and fp < 3:
                z = [z for z, c in W.F["fpips"][1].items() if z <= z0 and sum(c) <= cash]
                if z:
                    buy("fpips", max(z), d)
        else:
            fees = lambda: 2 * sum(a[4] for a in op)
            if n1 and bill is None:
                n = next((n for n in range(n1, 0, -1) if cash - FIRST * n - CROSS >= fees()), 0)
                if n:
                    lucid(d, n)
            if n2 and len(slots) == 1 and slots[0][0] == n1 and cash >= 5000:
                lucid(d, n2)
            for k in E.ORD["a"]:
                if any(a[0] == k for a in op):
                    continue
                if len(op) >= 1 + npay:
                    break
                z = (z0 if k == "fpips" else W.FULL[k] if k in ("fin1", "flex") else 50) if cash < 1e4 else W.FULL[k]
                fee, act = W.F[k][1][z]
                if cash - fee - act - owed() >= fees():
                    buy(k, z, d)
        low = min(low, cash)
        if y1 is None and (d - t0).days >= 365:
            y1 = cash - cash0
    return y1, cash - cash0, low


FIRST = 80.
PART = os.environ.get("PAIR", "A")
VAR = {"P": (None, ("P", 1), ("P", 2)), "A": (None, ("O", .04), ("O", .06), ("O", .08)), "C2": (None, ("V", {"fxify": 575, "fin1": 575, "flex": 575}), ("V", {"fxify": 585, "fin1": 585, "flex": 585}), ("V", {"fxify": 585, "fin1": 575, "flex": 585})),
       "B": (None, ("N", 1, 0), ("N", 2, 0), ("N", 3, 0), ("N", 5, 0), ("N", 1, 4))}.get(PART, ())


class BarLives(E.Lives):
    """Accounts whose trades come from the 1-minute bars at another entry time; days without a trade are skipped."""

    def __init__(self, T, *a):
        super().__init__(*a)
        self.T = T

    def get(self, k, z, d, rk=None):
        keep = {n: G[n] for n in ("real", "nz", "skip")}
        nz = W.NZ
        G.update(TR[self.T])
        W.NZ = G["nz"]
        if k != "flex":                                                   # only Blueberry Flex skips news days; the others skip days without a trade
            G["skip"] = G["none"] = TR[self.T]["miss"]
        m = (k, z if W.F[k][2] / (z * 1000.) > .01 else W.FULL[k], rk)
        if m not in self.f:
            R, lev, risk, _ = W.rules(*m[:2])
            tf, te = W.frames(k, R, lev, rk or risk, self.x)
            self.f[m] = R, C.lay(tf, self.p, G["skip"]), C.lay(te, self.p, G["skip"])
        o = super().get(k, z, d, rk)
        G.update(keep)
        W.NZ = nz
        return o


class Pip:
    """PipFarm Endurance 2-stage 100K (docs/PREREG_CFDPWP_20261224.md) bought on a given day."""

    def __init__(self, q, h):
        import scripts.cfdpwp_20261224 as P
        self.P, p = P, G["paths"][q][h]
        self.T = P.trades(p, .02, 8, 1.), P.trades(p, .01, 8, 1.)
        self.d, self.c = np.array(self.T[0][0], "M8[D]"), {}

    def get(self, d):
        if d not in self.c:
            ev, lost = self.P.life(self.T, "Endurance 2-stage", int(np.searchsorted(self.d, np.datetime64(d))), 0, .01, .02)
            self.c[d] = ev, None if lost is None else self.T[0][0][lost]
        return self.c[d]


TR = {}


def bar_trades():
    """The bot's day table rebuilt from 1-minute bars for 09:35 and 09:45 (same rows as G["real"], so the same shuffles apply)."""
    import scripts.cfdbest_20261217 as BB
    import scripts.cfdscale_20261217 as SC
    st, arrs, M = BB.family_setups(BB.bars("NQ", "2015-11-01", "2026-10-29"))
    base = {s["day"]: s["drive"] for s in st[("OD", 575)]}
    real = G["real"]
    pos = {np.datetime64(d, "D"): i for i, d in enumerate(real.day)}
    for T in (575, 585):
        x = real.copy()
        ok = np.zeros(len(x), bool)
        cols = {c: x[c].to_numpy().copy() for c in ("S", "px", "pts", "mae", "mfe", "ent", "ex")}
        for s in st[("OD", T)]:
            m = M.get(pd.Timestamp(s["day"]), np.nan)
            i = pos.get(np.datetime64(s["day"], "D"))
            if i is None or base.get(s["day"]) != s["drive"] or not np.isfinite(m) or m <= 0:
                continue
            (t, S), = BB.walk([s], arrs, M, .125, 8)
            pts = t["pts"]
            row = dict(S=S, px=t["px"], pts=pts, mae=t["mae"], mfe=max(t["mfe"] - 1., pts), ent=t["ent"], ex=t["ex"])
            for c, v in row.items():
                cols[c][i] = v
            ok[i] = True
        x = x.assign(**cols)
        e = pd.to_datetime(x.ex).dt.tz_localize("UTC").dt.tz_convert("America/New_York")
        mi = e.dt.hour * 60 + e.dt.minute
        nz = (mi.between(595, 605) & (x.pts > 0) & np.array([d in SC.NEWS_DAYS if SC.NEWS else False for d in x.day])).to_numpy()
        TR[T] = dict(real=x, nz=nz, skip=G["skip"] | ~ok, miss=~ok)
        a = (x.pts / x.S)[ok]
        print(f"bars {T // 60:02d}:{T % 60:02d}: {ok.sum()} of {len(x)} days, mean {a.mean():+.3f} stops before cost; the plan's own trades {(real.pts / real.S).mean():+.3f}, daily correlation {np.corrcoef(a, (real.pts / real.S)[ok])[0, 1]:.2f}")


def gjob(j):
    q, h = j
    lv, lu = E.Lives(q, h, 1.), Lucid(G["paths"][q][h]) if PART == "B" else Pip(q, h) if PART == "P" else None
    if PART == "C2":
        lv.alt = {T: BarLives(T, q, h, 1.) for T in TR}
    if h < 3:
        for c in E.STARTS:
            assert np.allclose(grow(lv, lu, c, None)[:2], E.grow(lv, c, E.NOW[:4] + (True,))[:2]), (q, h, c)
    return j, [[grow(lv, lu, c, v) for c in E.STARTS] for v in VAR]


def replay(p):
    for q in os.environ.get("PAIR_POOL", "16-23,24-26").split(","):
        r = [v for _, v in sorted(p.imap_unordered(gjob, [(q, h) for h in range(200)], chunksize=2), key=lambda t: t[0][1])]
        a = np.array(r, float)
        b, y, z = np.mean(a[:, :, :, 1] < -.5 * np.array(E.STARTS), axis=0), np.median(a[:, :, :, 0], axis=0), np.median(a[:, :, :, 1], axis=0)
        E.show(f"{q}, +1, seed {os.environ.get('LEAN_SEED', '1')}", [v or "present" for v in VAR], (b, y, z))
        for i, c in enumerate(E.STARTS):
            ok = [k for k in range(len(VAR)) if y[k, i] >= y[0, i]]
            k = min(ok, key=lambda k: (b[k, i], -y[k, i]))
            print(f"  lowest big loss at ${c:,.0f}: {VAR[k] or 'present'}")


def times():
    """Part C, stage 1."""
    import scripts.cfdbest_20261217 as BB
    import scripts.cfdscale_20261217 as SC
    st, arrs, M = BB.family_setups(BB.bars("NQ", "2015-11-01", "2026-10-29"))
    base = {s["day"]: s["drive"] for s in st[("OD", 575)]}
    o = {}
    for T in (575, 580, 585, 590, 600, 615):
        s = [x for x in st[("OD", T)] if base.get(x["day"]) == x["drive"]]
        o[T] = pd.Series({x["ent"].astype("datetime64[D]"): (t["pts"] - SC.COST_FRAC * t["px"] - 1.) / S for x, (t, S) in zip([x for x in s if np.isfinite(M.get(pd.Timestamp(x["day"]), np.nan)) and M[pd.Timestamp(x["day"])] > 0], BB.walk(s, arrs, M, .125, 8))})
    for lab, lo, hi in (("2016-23", "2016-01-01", "2024-01-01"), ("2024-26", "2024-01-01", "2026-10-29")):
        b = o[575][lo:hi]
        print(f"{lab}: entry | trades | mean per trade in stops | share of 09:35 | t | daily correlation with 09:35 | both traded: 09:35's mean on the same days")
        for T, v in o.items():
            v = v[lo:hi]
            v = v[v.index < np.datetime64(hi)]
            c = pd.concat([b, v], axis=1).fillna(0.)
            m, cc = v.mean(), c.corr().iloc[0, 1]
            print(f"  {T // 60:02d}:{T % 60:02d} | {len(v)} | {m:+.3f} | {m / b.mean():.0%} | {m / v.std() * len(v) ** .5:.1f} | {cc:.2f} | {b.reindex(v.index).mean():+.3f}", "SURVIVES" if lab == "2016-23" and T > 575 and m >= .8 * b.mean() and cc <= .7 else "")


def main():
    if PART == "C":
        return times()
    C.setup()
    W.NZ = A.NZ = G["nz"]
    A.Q.reset_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    W.BK = A.book()
    if PART == "B":
        zbook()
    if PART == "C2":
        bar_trades()
    if os.environ.get("LEAN_SEED"):
        old = np.random.default_rng
        np.random.default_rng = lambda s=None: old(int(os.environ["LEAN_SEED"]))
        C.lay_paths()
        np.random.default_rng = old
    with mp.get_context("fork").Pool(4) as p:
        replay(p)


if __name__ == "__main__":
    main()
