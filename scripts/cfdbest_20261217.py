"""CFDBEST (docs/PREREG_CFDBEST_20261217.md): search for a better CFD strategy than CFDSCALE.

Day-by-day setups (each uses only bars closed at its decision time), trade-by-trade accounts on the CFDVERIFY replay engine,
official rules (CFDVERIFY Addendum B, FundingPips 1:20, rule-based 10:00 news calendar). One shared setting for all programs.

    VMODE=search uv run python -m scripts.cfdbest_20261217    # grid on NQ 2016-23, choice, judge vs baseline
"""
from __future__ import annotations

import collections
import multiprocessing as mp
import os

import numpy as np
import pandas as pd

import scripts.cfdscale_20261217 as SC
import scripts.cfdverify_replay_20261217 as R
from ict import data as D

FS = (0.075, 0.10, 0.125, 0.15, 0.20)
KS = (2, 3, 4, 6, 8)
TS_OD = (575, 580, 585, 590, 600, 615, 630)
TS_ORB = (585, 600, 615)
FAMS = [("OD", t) for t in TS_OD] + [("ODF", t) for t in TS_OD] + [("ODT", t) for t in TS_OD] + \
       [("ORB", t) for t in TS_ORB] + [("GAP", 575), ("GAPF", 575)]
NEVER = {"NQ 2013-15": ("NQ", "2013-01-01", "2016-01-01"), "ES 2010-15": ("ES", "2010-06-07", "2016-01-01"),
         "YM 2010-15": ("YM", "2010-06-07", "2016-01-01"), "RTY 2017-26": ("RTY", "2017-07-10", "2026-10-29")}
IN = {"16-20": R.WIN["16-20"], "21-23": R.WIN["21-23"]}
COLS = ["ts", "open", "high", "low", "close", "trading_date", "minutes_from_midnight"]


def bars(mk, lo, hi):
    if mk == "NQ":
        return R.nq_bars(lo, hi)
    b = D.add_time_columns(D.load_raw(f"{mk}_v_0_1m_*.parquet"))
    b = b[(b.ts >= pd.Timestamp(lo, tz="UTC")) & (b.ts < pd.Timestamp(hi, tz="UTC"))]
    return b[COLS].reset_index(drop=True)


def family_setups(b):
    """-> ({(fam, T): [setup dicts]}, arrs, M). A setup: e (entry bar), last (15:55 bar), px, drive, ent, day."""
    o, h, l, c = (b[x].to_numpy(float) for x in ("open", "high", "low", "close"))
    mins = b.minutes_from_midnight.to_numpy()
    ts = b.ts.dt.tz_convert(None).to_numpy()
    td = pd.to_datetime(b.trading_date).to_numpy()
    cut = np.flatnonzero(td[1:] != td[:-1]) + 1
    starts, ends = np.r_[0, cut], np.r_[cut, len(b)]
    M = SC.prior_range(b)
    out = collections.defaultdict(list)
    closes = []                                    # previous RTH closes (15:55 bar), for trend and gap
    for a, z in zip(starts, ends):
        m = mins[a:z]
        in_rth = np.flatnonzero((m >= 570) & (m <= 955))
        if not len(in_rth):
            continue
        first, last = a + in_rth[0], a + in_rth[-1]
        if m[in_rth[0]] != 570:                    # no 09:30 bar: skip the day (as missing data), keep close history
            closes.append(c[last])
            continue
        day = td[first]
        prev = closes[-1] if closes else np.nan
        trend = np.sign(prev - np.mean(closes[-20:])) if len(closes) >= 20 else 0

        def add(key, e, d):
            if e < last and d != 0:
                out[key].append(dict(e=e, last=last, px=c[e], drive=int(d), ent=ts[e], day=day))

        for T in TS_OD:
            cand = np.flatnonzero((m >= T) & (m < 1080))
            if not len(cand):
                continue
            e = a + cand[0]
            d = int(np.sign(c[e] - o[first]))
            add(("OD", T), e, d)
            add(("ODF", T), e, -d)
            if trend != 0 and d == trend:
                add(("ODT", T), e, d)
        for T in TS_ORB:
            rng_ = np.flatnonzero((m >= 570) & (m < T))
            if not len(rng_):
                continue
            hi_, lo_ = h[a + rng_].max(), l[a + rng_].min()
            after = np.flatnonzero((m >= T) & (m < 720))
            for j in after:
                e = a + j
                if c[e] > hi_:
                    add(("ORB", T), e, 1)
                    break
                if c[e] < lo_:
                    add(("ORB", T), e, -1)
                    break
        if np.isfinite(prev):
            cand = np.flatnonzero((m >= 575) & (m < 1080))
            if len(cand):
                e = a + cand[0]
                g = int(np.sign(o[first] - prev))
                add(("GAP", 575), e, g)
                add(("GAPF", 575), e, -g)
        closes.append(c[last])
    return dict(out), (h, l, c, ts), M


def walk(setups, arrs, M, f, k, dirs=None):
    """-> list of (unsized trade, S)."""
    res = []
    for s in setups:
        m = M.get(pd.Timestamp(s["day"]), np.nan)
        if not np.isfinite(m) or m <= 0:
            continue
        S = f * m
        d = s["drive"] if dirs is None else dirs[s["day"]]
        res.append((R.one_trade(s, arrs, d, S, k), S))
    return res


def size(walked, cost_mult=1.0):
    out = {}
    for n, (Rr, lev, cell, risk) in R.PROGRAMS.items():
        tr = []
        for t, S in walked:
            n_ = min(risk * R.K / (S * 2.0), lev * R.K / (t["px"] * 2.0))
            cost = n_ * 2.0 * SC.COST_FRAC * t["px"] * cost_mult
            net = n_ * 2.0 * t["pts"] - cost
            if SC.NEWS and net > 0 and SC._news_hit(t["ex"]):
                net = 0.0
            tr.append(dict(ent=t["ent"], ex=t["ex"], net=net, mae=n_ * 2.0 * t["mae"], mfe=n_ * 2.0 * t["mfe"], cost=cost))
        out[n] = tr
    return out


def book(trs, wins, bk="$15K book"):
    R.WINS_NOW = dict(wins)
    res = {n: {w: R.run_program(trs[n], R.PROGRAMS[n][0], lo, hi) for w, (lo, hi) in wins.items()} for n in R.PROGRAMS}
    return {w: R.book_line(res, bk, w) for w in wins}, res


def setup_rules():
    SC.official(20)
    SC.NEWS_DAYS = SC.calendar_days()


_G = {}


def _cell(args):
    fam, f, k = args
    st, arrs, M = _G["st"], _G["arrs"], _G["M"]
    bk, _ = book(size(walk(st.get(fam, []), arrs, M, f, k)), IN)
    return fam, f, k, bk["16-20"][0], bk["21-23"][0]


def evaluate(b, fam, f, k, wins, cost_mult=1.0, cache=None):
    if cache is None or cache.get("b") is not b:
        st, arrs, M = family_setups(b)
        cache = dict(b=b, st=st, arrs=arrs, M=M) if cache is None else cache.update(b=b, st=st, arrs=arrs, M=M) or cache
    bk, res = book(size(walk(cache["st"].get(fam, []), cache["arrs"], cache["M"], f, k), cost_mult), wins)
    return bk, res, cache


def baseline(b, wins, cost_mult=1.0):
    _, bk, _ = SC.books(b, 0.125, wins, cost_mult=cost_mult)
    return bk["$15K book"]


def search():
    setup_rules()
    nq = bars("NQ", "2015-01-01", "2026-10-29")
    st, arrs, M = family_setups(nq)
    _G.update(st=st, arrs=arrs, M=M)
    jobs = [(fam, f, k) for fam in FAMS for f in FS for k in KS]
    with mp.get_context("fork").Pool(int(os.environ.get("NPROC", os.cpu_count() or 4))) as p:
        rows = p.map(_cell, jobs, chunksize=4)
    val = {(fam, f, k): (a, c) for fam, f, k, a, c in rows}
    print(f"CFDBEST: {len(jobs)} settings, $15K book on official rules (FP 1:20, calendar news), $/yr after split and FX.\n")
    print("Days per family (NQ 2015-26): " + ", ".join(f"{a}{t}:{len(st.get((a, t), []))}" for a, t in FAMS))
    nb = {}
    for (fam, f, k), (a, c) in val.items():
        i, j = FS.index(f), KS.index(k)
        ns = [val[(fam, FS[x], KS[y])] for x in (i - 1, i, i + 1) for y in (j - 1, j, j + 1)
              if 0 <= x < len(FS) and 0 <= y < len(KS) and (abs(x - i) + abs(y - j)) <= 1]
        nb[(fam, f, k)] = np.mean([np.mean(v) for v in ns])
    elig = [key for key, (a, c) in val.items() if a >= 0 and c >= 0]
    print(f"\neligible cells (both in-sample windows >= 0): {len(elig)} of {len(val)}")
    print("\nbest cell per family/T by neighbourhood value (in-sample only):")
    for fam in FAMS:
        ks = [key for key in elig if key[0] == fam]
        if not ks:
            print(f"  {fam[0]:4s} {fam[1]}: none eligible")
            continue
        kb = max(ks, key=lambda x: nb[x])
        print(f"  {fam[0]:4s} {fam[1]}: f {kb[1]:.3f} k {kb[2]}  16-20 {val[kb][0]:>9,.0f}  21-23 {val[kb][1]:>9,.0f}  "
              f"nbhd {nb[kb]:>9,.0f}")
    win = max(elig, key=lambda x: nb[x])
    (fam, T), f, k = win[0], win[1], win[2]
    print(f"\nWINNER (chosen on 2016-23): {fam} T={T // 60:02d}:{T % 60:02d} f {f} k {k}  in-sample {val[win][0]:,.0f} / "
          f"{val[win][1]:,.0f}  nbhd {nb[win]:,.0f}")
    with open("docs/jx_runs/cfdbest_winner.txt", "w") as fh:
        fh.write(f"{fam} {T} {f} {k}\n")
    judge(win[0], f, k, nq, (st, arrs, M))


def judge(fk, f, k, nq, stam):
    st, arrs, M = stam
    cache = dict(b=nq, st=st, arrs=arrs, M=M)
    wins = dict(R.WIN)
    bk, res, _ = evaluate(nq, fk, f, k, wins, cache=cache)
    bk2, _, _ = evaluate(nq, fk, f, k, wins, cost_mult=2.0, cache=cache)
    base = baseline(nq, wins)
    print("\n== NQ, $15K book $/yr (16-20 / 21-23 / 24-26), cash 24-26")
    for n in R.PROGRAMS:
        print(f"  {n:28s} " + " / ".join(f"{res[n][w][0]:>9,.0f}" for w in wins) + f"  cash {res[n]['24-26'][1]:,.0f}")
    print(f"  {'WINNER book':28s} " + " / ".join(f"{bk[w][0]:>9,.0f}" for w in wins) + f"  cash {bk['24-26'][1]:,.0f}"
          f"  | 2x cost 24-26 {bk2['24-26'][0]:,.0f}")
    print(f"  {'BASELINE book (CFDSCALE)':28s} " + " / ".join(f"{base[w][0]:>9,.0f}" for w in wins) + f"  cash {base['24-26'][1]:,.0f}")
    j1 = bk["24-26"][0] >= base["24-26"][0]
    j3 = bk2["24-26"][0] > 0
    nv, bv = {}, {}
    for name, (mk, lo, hi) in NEVER.items():
        bb = bars(mk, str((pd.Timestamp(lo) - pd.Timedelta(days=60)).date()), hi)
        w = {name: (lo, hi)}
        x, _, _ = evaluate(bb, fk, f, k, w)
        nv[name] = x[name]
        bv[name] = baseline(bb, w)[name]
        print(f"  never-used {name:12s} winner {nv[name][0]:>9,.0f} (cash {nv[name][1]:>7,.0f})   baseline {bv[name][0]:>9,.0f}"
              f" (cash {bv[name][1]:>7,.0f})")
    j2 = all(v[0] >= 0 for v in nv.values()) and sum(v[0] for v in nv.values()) >= sum(v[0] for v in bv.values())
    print(f"\nJ1 2024-26 >= baseline: {bk['24-26'][0]:,.0f} vs {base['24-26'][0]:,.0f} -> {'met' if j1 else 'NOT met'}")
    print(f"J2 never-used all >= 0 and sum >= baseline: {sum(v[0] for v in nv.values()):,.0f} vs "
          f"{sum(v[0] for v in bv.values()):,.0f}, min {min(v[0] for v in nv.values()):,.0f} -> {'met' if j2 else 'NOT met'}")
    print(f"J3 2x cost 24-26 > 0: {bk2['24-26'][0]:,.0f} -> {'met' if j3 else 'NOT met'}")
    print(f"VERDICT: {'BETTER' if j1 and j2 and j3 else 'FAIL (baseline stays)'}")
    context(fk, f, k, nq, cache)


def context(fk, f, k, nq, cache):
    # FundingPips 1:5
    p = R.PROGRAMS["FundingPips 1-Step Flex"]
    R.PROGRAMS["FundingPips 1-Step Flex"] = (p[0], 5, p[2], p[3])
    bk5, _, _ = evaluate(nq, fk, f, k, dict(R.WIN), cache=cache)
    b5 = baseline(nq, dict(R.WIN))
    R.PROGRAMS["FundingPips 1-Step Flex"] = p
    print("\ncontext: FundingPips 1:5  winner " + " / ".join(f"{bk5[w][0]:,.0f}" for w in R.WIN)
          + "   baseline " + " / ".join(f"{b5[w][0]:,.0f}" for w in R.WIN))
    # calendar years
    yrs = {str(y): (f"{y}-01-01", f"{y + 1}-01-01" if y < 2026 else "2026-10-29") for y in range(2016, 2027)}
    by, _, _ = evaluate(nq, fk, f, k, yrs, cache=cache)
    ba = baseline(nq, yrs)
    print("context: by calendar year (fresh start each year)  winner " + "  ".join(f"{y} {by[y][0]:,.0f}" for y in yrs))
    print("                                                    baseline " + "  ".join(f"{y} {ba[y][0]:,.0f}" for y in yrs))
    # coin flip
    st = cache["st"].get(fk, [])
    days = sorted({s["day"] for s in st})
    up = {s["day"]: t for s, t in zip(st, walk([dict(s, drive=1) for s in st], cache["arrs"], cache["M"], f, k))}
    dn = {s["day"]: t for s, t in zip(st, walk([dict(s, drive=-1) for s in st], cache["arrs"], cache["M"], f, k))}
    if len(up) != len(st):   # days without M are dropped by walk: rebuild by day
        up, dn = {}, {}
        for s in st:
            for d, store in ((1, up), (-1, dn)):
                w_ = walk([dict(s, drive=d)], cache["arrs"], cache["M"], f, k)
                if w_:
                    store[s["day"]] = w_[0]
    real, _ = book(size(walk(st, cache["arrs"], cache["M"], f, k)), dict(R.WIN))
    rng = np.random.default_rng(1)
    runs = {w: [] for w in R.WIN}
    keys = [d for d in days if d in up]
    for _ in range(200):
        coin = rng.random(len(keys)) < .5
        wk = [up[d] if cf else dn[d] for d, cf in zip(keys, coin)]
        bkc, _ = book(size(wk), dict(R.WIN))
        for w in R.WIN:
            runs[w].append(bkc[w][0])
    print("context: coin flip (200 runs, seed 1) " + "; ".join(
        f"{w} real {real[w][0]:,.0f} flip median {np.median(runs[w]):,.0f} real pctile {np.mean(np.array(runs[w]) < real[w][0]):.0%}"
        for w in R.WIN))
    # CFDHEDGE rule A: flat while Z has an opposite order resting or open
    try:
        import scripts.cfdhedge_20261217 as H
        Z, _ = H.z_intervals()
        MIN = np.timedelta64(60, "s")
        ts = cache["arrs"][3]
        keep = []
        for s in st:
            t0 = s["ent"] + MIN
            ivs = Z.get(pd.Timestamp(s["ent"]).date(), [])
            if any(iv[2] != s["drive"] and iv[0] <= t0 < iv[1] for iv in ivs):
                continue
            later = [iv[0] for iv in ivs if t0 < iv[0] <= ts[s["last"]] + MIN and iv[2] != s["drive"]]
            if later:
                j = int(np.searchsorted(ts, min(later) - MIN, side="right")) - 1
                if j <= s["e"]:
                    continue
                if j < s["last"]:
                    s = dict(s, last=j)
            keep.append(s)
        ha, _ = book(size(walk(keep, cache["arrs"], cache["M"], f, k)), dict(R.WIN))
        print("context: with CFDHEDGE rule A (flat while Z is opposite) " + " / ".join(f"{ha[w][0]:,.0f}" for w in R.WIN)
              + f"  ({len(st) - len(keep)} days skipped)")
    except Exception as ex:  # noqa: BLE001
        print(f"context: hedge rule A not computed ({ex})")


def rerun():
    setup_rules()
    fam, T, f, k = open("docs/jx_runs/cfdbest_winner.txt").read().split()
    nq = bars("NQ", "2015-01-01", "2026-10-29")
    st, arrs, M = family_setups(nq)
    print(f"RE-RUN winner {fam} {T} f {f} k {k}")
    judge((fam, int(T)), float(f), int(k), nq, (st, arrs, M))


# ---------------------------------------------------------------- Addendum A: per-account steady choice
YRS = {str(y): (f"{y}-01-01", f"{y + 1}-01-01") for y in range(2016, 2024)}


def _steady(args):
    fam, f, k = args
    st, arrs, M = _G["st"], _G["arrs"], _G["M"]
    _, res = book(size(walk(st.get(fam, []), arrs, M, f, k)), YRS)
    return fam, f, k, {n: [res[n][y][0] for y in YRS] for n in R.PROGRAMS}


def mixed(cache, choice, cost_mult=1.0, dirs=None, keep=None):
    out = {}
    for n, (fam, f, k) in choice.items():
        st = cache["st"].get(fam, [])
        if keep is not None:
            st = keep(st)
        out[n] = size(walk(st, cache["arrs"], cache["M"], f, k, dirs), cost_mult)[n]
    return out


def mcache(b):
    st, arrs, M = family_setups(b)
    return dict(b=b, st=st, arrs=arrs, M=M)


def steady():
    setup_rules()
    nq = bars("NQ", "2015-01-01", "2026-10-29")
    c = mcache(nq)
    _G.update(st=c["st"], arrs=c["arrs"], M=c["M"])
    jobs = [(fam, f, k) for fam in FAMS for f in FS for k in KS]
    with mp.get_context("fork").Pool(int(os.environ.get("NPROC", os.cpu_count() or 4))) as p:
        rows = p.map(_steady, jobs, chunksize=4)
    print("CFDBEST Addendum A: each program picks its own setting by the mean of its 3 worst calendar years 2016-23.\n")
    choice = {}
    for n in R.PROGRAMS:
        sc = {(fam, f, k): (np.mean(sorted(v[n])[:3]), np.mean(v[n])) for fam, f, k, v in rows}
        best = max(sc, key=lambda x: sc[x])
        choice[n] = best
        yv = next(v[n] for fam, f, k, v in rows if (fam, f, k) == best)
        print(f"  {n:28s} {best[0][0]}{best[0][1]} f {best[1]} k {best[2]}  worst-3 mean {sc[best][0]:>8,.0f}  "
              f"8-yr mean {sc[best][1]:>8,.0f}  years " + " ".join(f"{x:,.0f}" for x in yv))
    with open("docs/jx_runs/cfdbest_steady_choice.txt", "w") as fh:
        for n, (fk, f, k) in choice.items():
            fh.write(f"{n}|{fk[0]}|{fk[1]}|{f}|{k}\n")
    judge_mixed(choice, c)


def judge_mixed(choice, c):
    wins = dict(R.WIN)
    bk, res = book(mixed(c, choice), wins)
    bk2, _ = book(mixed(c, choice, 2.0), wins)
    base = baseline(c["b"], wins)
    print("\n== NQ, $15K book $/yr (16-20 / 21-23 / 24-26), cash 24-26")
    for n in R.PROGRAMS:
        print(f"  {n:28s} " + " / ".join(f"{res[n][w][0]:>9,.0f}" for w in wins) + f"  cash {res[n]['24-26'][1]:,.0f}")
    print(f"  {'STEADY book':28s} " + " / ".join(f"{bk[w][0]:>9,.0f}" for w in wins) + f"  cash {bk['24-26'][1]:,.0f}"
          f"  | 2x cost 24-26 {bk2['24-26'][0]:,.0f}")
    print(f"  {'BASELINE book (CFDSCALE)':28s} " + " / ".join(f"{base[w][0]:>9,.0f}" for w in wins) + f"  cash {base['24-26'][1]:,.0f}")
    nv, bv = {}, {}
    for name, (mk, lo, hi) in NEVER.items():
        bb = bars(mk, str((pd.Timestamp(lo) - pd.Timedelta(days=60)).date()), hi)
        w = {name: (lo, hi)}
        nv[name] = book(mixed(mcache(bb), choice), w)[0][name]
        bv[name] = baseline(bb, w)[name]
        print(f"  never-used {name:12s} steady {nv[name][0]:>9,.0f} (cash {nv[name][1]:>7,.0f})   baseline {bv[name][0]:>9,.0f}"
              f" (cash {bv[name][1]:>7,.0f})")
    j1 = bk["24-26"][0] >= base["24-26"][0]
    j2 = all(v[0] >= 0 for v in nv.values()) and sum(v[0] for v in nv.values()) >= sum(v[0] for v in bv.values())
    j3 = bk2["24-26"][0] > 0
    print(f"\nJ1 {bk['24-26'][0]:,.0f} vs {base['24-26'][0]:,.0f} -> {'met' if j1 else 'NOT met'}; J2 sum "
          f"{sum(v[0] for v in nv.values()):,.0f} vs {sum(v[0] for v in bv.values()):,.0f}, min {min(v[0] for v in nv.values()):,.0f}"
          f" -> {'met' if j2 else 'NOT met'}; J3 {bk2['24-26'][0]:,.0f} -> {'met' if j3 else 'NOT met'}")
    print(f"VERDICT (Addendum A): {'BETTER (second look: weaker evidence)' if j1 and j2 and j3 else 'FAIL (baseline stays)'}")
    yrs = {str(y): (f"{y}-01-01", f"{y + 1}-01-01" if y < 2026 else "2026-10-29") for y in range(2016, 2027)}
    by, _ = book(mixed(c, choice), yrs)
    ba = baseline(c["b"], yrs)
    print("context: by calendar year  steady   " + "  ".join(f"{y} {by[y][0]:,.0f}" for y in yrs))
    print("                           baseline " + "  ".join(f"{y} {ba[y][0]:,.0f}" for y in yrs))
    p = R.PROGRAMS["FundingPips 1-Step Flex"]
    R.PROGRAMS["FundingPips 1-Step Flex"] = (p[0], 5, p[2], p[3])
    b5, _ = book(mixed(c, choice), wins)
    a5 = baseline(c["b"], wins)
    R.PROGRAMS["FundingPips 1-Step Flex"] = p
    print("context: FundingPips 1:5 steady " + " / ".join(f"{b5[w][0]:,.0f}" for w in wins) + "  baseline "
          + " / ".join(f"{a5[w][0]:,.0f}" for w in wins))
    days = sorted({s["day"] for fk, *_ in choice.values() for s in c["st"].get(fk, [])})
    rng = np.random.default_rng(1)
    runs = {w: [] for w in wins}
    for _ in range(200):
        coin = dict(zip(days, np.where(rng.random(len(days)) < .5, 1, -1)))
        bkc, _ = book(mixed(c, choice, dirs=coin), wins)
        for w in wins:
            runs[w].append(bkc[w][0])
    print("context: coin flip (200 runs, seed 1, one coin per day) " + "; ".join(
        f"{w} real {bk[w][0]:,.0f} flip median {np.median(runs[w]):,.0f} pctile {np.mean(np.array(runs[w]) < bk[w][0]):.0%}"
        for w in wins))


def rerun_steady():
    setup_rules()
    choice = {}
    for line in open("docs/jx_runs/cfdbest_steady_choice.txt"):
        n, fam, T, f, k = line.strip().split("|")
        choice[n] = ((fam, int(T)), float(f), int(k))
    print("RE-RUN steady choice")
    judge_mixed(choice, mcache(bars("NQ", "2015-01-01", "2026-10-29")))


def steady_ctx():
    """Context for the Addendum A choice: CFDHEDGE rule A, and each program's neighbour cells (worst-3 mean, 2016-23)."""
    import scripts.cfdhedge_20261217 as H
    setup_rules()
    choice = {}
    for line in open("docs/jx_runs/cfdbest_steady_choice.txt"):
        n, fam, T, f, k = line.strip().split("|")
        choice[n] = ((fam, int(T)), float(f), int(k))
    c = mcache(bars("NQ", "2015-01-01", "2026-10-29"))
    Z, _ = H.z_intervals()
    MIN = np.timedelta64(60, "s")
    ts = c["arrs"][3]

    def keep(st):
        out = []
        for s in st:
            t0 = s["ent"] + MIN
            ivs = Z.get(pd.Timestamp(s["ent"]).date(), [])
            if any(iv[2] != s["drive"] and iv[0] <= t0 < iv[1] for iv in ivs):
                continue
            later = [iv[0] for iv in ivs if t0 < iv[0] <= ts[s["last"]] + MIN and iv[2] != s["drive"]]
            if later:
                j = int(np.searchsorted(ts, min(later) - MIN, side="right")) - 1
                if j <= s["e"]:
                    continue
                if j < s["last"]:
                    s = dict(s, last=j)
            out.append(s)
        return out

    wins = dict(R.WIN)
    a, _ = book(mixed(c, choice), wins)
    h, _ = book(mixed(c, choice, keep=keep), wins)
    print("STEADY book with CFDHEDGE rule A (flat while Z has an opposite order resting or open):")
    print("  unfiltered " + " / ".join(f"{a[w][0]:,.0f}" for w in wins) + "   rule A " + " / ".join(f"{h[w][0]:,.0f}" for w in wins)
          + f"  (kept {h['24-26'][0] / a['24-26'][0]:.0%} of 2024-26)")
    print("\nneighbour cells (adjacent f or k, same family/T), worst-3 calendar-year mean 2016-23 per program:")
    for n, (fk, f, k) in choice.items():
        i, j = FS.index(f), KS.index(k)
        cells = [(FS[x], KS[y]) for x, y in ((i, j), (i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1))
                 if 0 <= x < len(FS) and 0 <= y < len(KS)]
        vals = []
        for ff, kk in cells:
            _, res = book(size(walk(c["st"][fk], c["arrs"], c["M"], ff, kk)), YRS)
            v = [res[n][y][0] for y in YRS]
            vals.append(f"f{ff} k{kk}: {np.mean(sorted(v)[:3]):,.0f}")
        print(f"  {n:28s} {fk[0]}{fk[1]}  " + "; ".join(vals))


if __name__ == "__main__":
    {"search": search, "rerun": rerun, "steady": steady, "rerun_steady": rerun_steady, "steady_ctx": steady_ctx}[os.environ.get("VMODE", "search")]()
