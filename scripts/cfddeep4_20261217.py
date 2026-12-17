"""CFDDEEP4 Part S (docs/PREREG_CFDDEEP4_20261217.md): multi-market opening-drive book per CFD program.

US100 = NQ, US500 = ES, US30 = YM (Databento 1m continuous futures as CFD proxies). One account trades every market in
the chosen set each day; total risk per day (split equally) <= 1%; stop = s% of the entry price; target k x stop.
Same programs (the 20 CFDDEEP2 passes), windows, selection and gates as CFDDEEP2.

    uv run python -m scripts.cfddeep4_20261217 | tee docs/jx_runs/cfddeep4_20261217.txt
"""
from __future__ import annotations

import itertools as it
import multiprocessing as mp
import sys

import numpy as np
import pandas as pd

import scripts.cfddeep2_20261217 as D2
import scripts.cfddeep2_union_20261217 as U
import scripts.cfddeep3_20261217 as N
import scripts.cfddeep_20261217 as X
import scripts.cfddeep_firms_20261217 as FF
from ict import data as D
from scripts.cfddeep_firm_20261217 import firm_sim

WIN = D2.WIN
MKTS = ("NQ", "ES", "YM")
COST = {"NQ": 1.5, "ES": 0.5, "YM": 3.0}          # round-trip spread+commission, index points (assumed CFD level)
SUBSETS = [s for r in (1, 2, 3) for s in it.combinations(MKTS, r)]
ODT = {"OD0935": 575, "OD0945": 585, "OD0950": 590, "OD1000": 600, "OD1030": 630}
RULES = tuple(ODT) + ("ORB15", "ORB30", "ODT0935", "ODT0950", "ODF0950")
SP = (.0008, .001, .0015, .002, .003)            # stop as a fraction of the entry price (0.1% ~ 21 NQ pts today)
KS = (2, 3, 4, 6)
FLATS = (720, 955)
R_FREE = (.005, .0075, .01)
R_CAP = (.005, .0075)
SLIP = .0001                                      # robustness: +0.01% of price on every stop exit (~2 NQ pts today)
PROGS = list(U.P)
_M = {}


def load():
    for m in MKTS:
        b = D.load("1m") if m == "NQ" else D.add_time_columns(D.load_raw(f"{m}_v_0_1m_*.parquet"))
        b = b[(b.ts >= pd.Timestamp("2015-01-01", tz="UTC")) & (b.ts < pd.Timestamp("2026-10-29", tz="UTC"))].reset_index(drop=True)
        td = pd.to_datetime(b.trading_date).to_numpy()
        st = np.r_[0, np.nonzero(td[1:] != td[:-1])[0] + 1]
        en = np.r_[st[1:], len(td)]
        _M[m] = dict(ts=b.ts.to_numpy(), op=b.open.to_numpy(), hi=b.high.to_numpy(), lo=b.low.to_numpy(),
                     cl=b.close.to_numpy(), td=td, mn=b.minutes_from_midnight.to_numpy(), days=list(zip(st, en)))


def init_worker():
    FF.FIRMS.update(N.NEW)
    if not _M:
        load()


def exit_scan(A, ei0, last, dr, e, S, k):
    stop, tgt = e - dr * S, e + dr * k * S
    h, l = A["hi"][ei0:last + 1], A["lo"][ei0:last + 1]
    hs = np.nonzero((l <= stop) if dr > 0 else (h >= stop))[0]
    ht = np.nonzero((h >= tgt) if dr > 0 else (l <= tgt))[0]
    fs = hs[0] if len(hs) else 10**9
    ft = ht[0] if len(ht) else 10**9
    if fs == 10**9 and ft == 10**9:
        return last, np.nan, 0
    if fs <= ft:
        return ei0 + fs, stop, 1
    return ei0 + ft, tgt, 0


def rows(m, rule, sp, k, flat):
    """-> DataFrame per trade: entry_ts, exit_ts, e, pts, mae, mfe, stop_hit, date (points of market m)."""
    A = _M[m]
    ts, op, hi, lo, cl, td, mn = A["ts"], A["op"], A["hi"], A["lo"], A["cl"], A["td"], A["mn"]
    out, closes = [], []
    for a, z in A["days"]:
        mm = mn[a:z]
        rth = np.nonzero((mm >= 570) & (mm <= 955))[0]
        ends = np.nonzero((mm >= 570) & (mm <= flat))[0]
        if len(rth) == 0 or len(ends) == 0:
            continue
        i930, last = a + rth[0], a + ends[-1]
        trend = np.sign(closes[-1] - np.mean(closes[-20:])) if len(closes) >= 20 else 0.0
        closes.append(cl[a + rth[-1]])
        if rule.startswith("ORB"):
            n = int(rule[3:])
            rng = np.nonzero((mm >= 570) & (mm < 570 + n))[0]
            aft = np.nonzero((mm >= 570 + n) & (mm < 720))[0]
            if len(rng) == 0 or len(aft) == 0:
                continue
            rh, rl = hi[a + rng].max(), lo[a + rng].min()
            for j in a + aft:
                up, dn = hi[j] > rh, lo[j] < rl
                if up and dn:
                    break
                if up or dn:
                    dr = 1 if up else -1
                    e = max(rh, op[j]) if up else min(rl, op[j])
                    if j >= last:
                        break
                    S = sp * e
                    xi, xp, sh = exit_scan(A, j, last, dr, e, S, k)
                    out.append((j, xi, dr, xp, e, j, sh, S))
                    break
            continue
        tmin = ODT.get(rule[:2] + rule[-4:] if rule.startswith(("ODT", "ODF")) else rule)
        ei_c = np.nonzero((mm >= tmin) & (mm < 1080))[0]
        if len(ei_c) == 0:
            continue
        ei = a + ei_c[0]
        od = np.sign(cl[ei] - op[i930])
        dr = -od if rule.startswith("ODF") else od
        if rule.startswith("ODT") and trend != od:
            dr = 0
        if dr == 0 or ei >= last:
            continue
        e = cl[ei]
        S = sp * e
        xi, xp, sh = exit_scan(A, ei + 1, last, int(dr), e, S, k)
        out.append((ei, xi, int(dr), xp, e, ei + 1, sh, S))
    res = []
    for ei, xi, d, xp, e, w0, sh, S in out:
        x = cl[xi] if np.isnan(xp) else xp
        smax, smin = hi[w0:xi + 1].max(), lo[w0:xi + 1].min()
        mae = (e - smin) if d > 0 else (smax - e)
        mfe = (smax - e) if d > 0 else (e - smin)
        if not np.isnan(xp) and (xp - e) * d < 0:
            mae = min(mae, abs(e - xp))
        res.append((ts[ei], ts[xi], e, (x - e) * d, max(0.0, mae), max(0.0, mfe), sh, S, td[ei]))
    return pd.DataFrame(res, columns=["entry_ts", "exit_ts", "e", "pts", "mae", "mfe", "stop", "S", "date"])


def book(tabs, subset, rk, size, lev, cm=1.0, slip=0.0):
    """One row per trading day across the markets in subset (mae/mfe summed: all worst points at once)."""
    parts = []
    for m in subset:
        t = tabs[m]
        u = (rk / len(subset)) * size / t.S.to_numpy()
        c = COST[m] * cm
        sl = slip * t.e.to_numpy() * t.stop.to_numpy()
        parts.append(pd.DataFrame({"date": t.date, "entry_ts": t.entry_ts, "exit_ts": t.exit_ts,
                                   "gross": u * t.pts.to_numpy(), "net": u * (t.pts.to_numpy() - c - sl),
                                   "mae": u * (t.mae.to_numpy() + sl), "mfe": u * t.mfe.to_numpy(), "notional": u * t.e.to_numpy()}))
    p = pd.concat(parts)
    g = p.groupby("date").agg(entry_ts=("entry_ts", "min"), exit_ts=("exit_ts", "max"), gross=("gross", "sum"),
                              net=("net", "sum"), mae=("mae", "sum"), mfe=("mfe", "sum"), notional=("notional", "sum"))
    f = np.minimum(1.0, lev * size / g.notional.to_numpy())
    return pd.DataFrame({"entry_ts": g.entry_ts.to_numpy(), "exit_ts": g.exit_ts.to_numpy(), "gross_pnl": g.gross.to_numpy() * f,
                         "net_pnl": g.net.to_numpy() * f, "mae_usd": g.mae.to_numpy() * f, "mfe_usd": g.mfe.to_numpy() * f}
                        ).assign(entry_ts=lambda d: pd.to_datetime(d.entry_ts, utc=True),
                                 exit_ts=lambda d: pd.to_datetime(d.exit_ts, utc=True)).sort_values("exit_ts").reset_index(drop=True)


def risks(n):
    return R_CAP if FF.FIRMS[n][2] is not None else R_FREE


def job(cell):
    rule, sp, k, flat = cell
    tabs = {m: rows(m, rule, sp, k, flat) for m in MKTS}
    out = {}
    for sub in SUBSETS:
        for rk in R_FREE:
            cache = {}
            for n in PROGS:
                if rk not in risks(n):
                    continue
                rules, lev, _, _ = FF.FIRMS[n]
                key = (rules["size"], lev)
                if key not in cache:
                    cache[key] = book(tabs, sub, rk, rules["size"], lev)
                t = cache[key]
                out[(n, sub, rk)] = tuple(firm_sim(t, rules, lo, hi)[0] for lo, hi in WIN.values())
    return cell, out


def detail(n, cell, sub, rk, cm=1.0, slip=0.0, events=False):
    rules, lev, _, _ = FF.FIRMS[n]
    tabs = {m: rows(m, *cell) for m in sub}
    t = book(tabs, sub, rk, rules["size"], lev, cm, slip)
    return {w: firm_sim(t, rules, lo, hi, 1.0, events) for w, (lo, hi) in WIN.items()}


def lab(cell, sub, rk):
    rule, sp, k, flat = cell
    return f"{'+'.join(sub)} {rule} stop {sp:.2%} k{k} flat {flat // 60}:{flat % 60:02d} risk {rk:.2%}"


def nbrs(val, n, cell, sub, rk):
    rule, sp, k, flat = cell
    rs = risks(n)
    si, ki, ri = SP.index(sp), KS.index(k), rs.index(rk)
    out = []
    for a, b, c in it.product(range(si - 1, si + 2), range(ki - 1, ki + 2), range(ri - 1, ri + 2)):
        if (a, b, c) != (si, ki, ri) and 0 <= a < len(SP) and 0 <= b < len(KS) and 0 <= c < len(rs):
            v = val.get(((rule, SP[a], KS[b], flat), sub, rs[c]))
            if v is not None:
                out.append(v[2])
    return float(np.median(out)) if out else -1.0


def main() -> int:
    cells = list(it.product(RULES, SP, KS, FLATS))
    init_worker()                      # load once; forked workers share the arrays (memory limit)
    import gc
    gc.collect()
    with mp.get_context("fork").Pool(3, initializer=init_worker) as pool:
        res = dict(pool.map(job, cells, chunksize=2))
    init_worker()
    print("CFDDEEP4 Part S: multi-market opening-drive book (NQ=US100, ES=US500, YM=US30) per CFD program; total risk"
          " per day split across markets; chosen on mean(2016-20, 2021-23), both >= 0; 2024-26 read once.\n")
    for n in PROGS:
        val = {(c, s, rk): res[c][(n, s, rk)] for c in cells for s in SUBSETS for rk in risks(n) if (n, s, rk) in res[c]}
        sel = [x for x, v in val.items() if not x[0][0].startswith("ODF") and v[0] >= 0 and v[1] >= 0]
        print(f"== {n}  ({len(val)} configs, {len(sel)} eligible)")
        if not sel:
            print("  FAIL (no eligible config)\n")
            continue
        top = sorted(sel, key=lambda x: val[x][0] + val[x][1], reverse=True)
        cell, sub, rk = top[0]
        d = detail(n, cell, sub, rk)
        d2 = detail(n, cell, sub, rk, cm=2.0)["24-26"][0]
        s2 = detail(n, cell, sub, rk, slip=SLIP)["24-26"][0]
        nb = nbrs(val, n, cell, sub, rk)
        y, dip = d["24-26"][0], d["24-26"][1]
        ok = d["21-23"][0] >= 0 and y >= 3000 and dip > 0 and y / dip >= .49 and d2 > 0 and s2 > 0 and nb > 0
        print(f"  chosen {lab(cell, sub, rk)}: " + " / ".join(f"{d[w][0]:,.0f}" for w in WIN)
              + f", cash {dip:,.0f}, ROI {y / dip if dip else 0:.0%}, 2x {d2:,.0f}, slip {s2:,.0f}, nbrs {nb:,.0f}, "
              f"buys {d['24-26'][2] / X.YRS['24-26']:.1f}/yr, pays {d['24-26'][3] / X.YRS['24-26']:.1f}/yr -> {'PASS' if ok else 'fail'}")
        best_nq = max((x for x in sel if x[1] == ("NQ",)), key=lambda x: val[x][0] + val[x][1], default=None)
        odf = [x for x in val if x[0][0].startswith("ODF")]
        bo = max(odf, key=lambda x: val[x][0] + val[x][1])
        print(f"  top-20 by 2016-23: median 2024-26 {np.median([val[x][2] for x in top[:20]]):,.0f}; best NQ-only "
              f"{lab(*best_nq) if best_nq else '-'} -> {val[best_nq][2] if best_nq else 0:,.0f}; fade control best -> {val[bo][2]:,.0f}")
        mk = {}
        for x in top[:50]:
            mk[x[1]] = mk.get(x[1], 0) + 1
        print("  market sets in the top 50: " + ", ".join(f"{'+'.join(s)} {c}" for s, c in sorted(mk.items(), key=lambda z: -z[1])))
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
