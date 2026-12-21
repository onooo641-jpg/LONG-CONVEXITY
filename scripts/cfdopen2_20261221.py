"""CFDOPEN2 (docs/PREREG_CFDOPEN2_20261221.md): the US100 opening-drive rule on DAX, FTSE and Nikkei at their own opens.

stage1: needs data/cache/duka1m/<INS>_1m.parquet (Actions); writes data/public/cfdopen2_trades.csv and prints the
        kill-only table (-> docs/jx_runs/cfdopen2_stage1.txt).
stage2: local firm simulator on the surviving indices (-> docs/jx_runs/cfdopen2_stage2.txt).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

COST_FRAC = 0.000075
F, K = 0.125, 8
IDX = {  # name: (Dukascopy instrument, tz, open local minutes, flat local minutes = first minute NOT held)
    "DAX": ("DEUIDXEUR", "Europe/Berlin", 9 * 60, 14 * 60 + 25),
    "FTSE": ("GBRIDXGBP", "Europe/London", 8 * 60, 13 * 60 + 25),
    "NIKKEI": ("JPNIDXJPY", "Asia/Tokyo", 9 * 60, 14 * 60 + 55),
}
TRADES = Path(os.environ.get("CFDOPEN2_TRADES", "data/public/cfdopen2_trades.csv"))


def pseudo_bars(df, tz, open_m, flat_m):
    """Local-time bars mapped so the cash open is 09:30 (570) for the US100 setup code; bars from the flat minute on are
    dropped, so the setup code's last bar is the bar before the flat minute."""
    loc = df.ts.dt.tz_convert(tz)
    m = loc.dt.hour * 60 + loc.dt.minute
    keep = (loc.dt.dayofweek < 5) & (m >= open_m - 60) & (m < flat_m)
    b = df[keep].copy()
    b["minutes_from_midnight"] = (m[keep] - open_m + 570).astype(int)
    b["trading_date"] = loc[keep].dt.date
    return b.reset_index(drop=True)


COVER = {}


def stage1():
    import scripts.cfdbest_20261217 as B
    import scripts.cfdscale_20261217 as SC
    rows = []
    for name, (ins, tz, om, fm) in IDX.items():
        try:
            df = pd.read_parquet(f"{os.environ.get('CFDOPEN2_CACHE', 'data/cache/duka1m')}/{ins}_1m.parquet")
        except FileNotFoundError:
            print(f"  {name}: no data file", flush=True)
            continue
        # data-coverage guard (mechanical): share of Monday-Friday dates with data, per year 2016-23
        have = set(df.ts.dt.tz_convert(tz).dt.date) if df.ts.dt.tz is not None else set(df.ts.dt.date)
        cov = {}
        for y in range(2016, 2024):
            wd = pd.bdate_range(f"{y}-01-01", f"{y}-12-31").date
            cov[y] = sum(d in have for d in wd) / len(wd)
        COVER[name] = cov
        b = pseudo_bars(df, tz, om, fm)
        st, arrs, M = B.family_setups(b)
        spread = b.spread.to_numpy(float)
        tsn = arrs[3]
        for s in st[("OD", 575)]:
            m = M.get(pd.Timestamp(s["day"]), np.nan)
            if not np.isfinite(m) or m <= 0:
                continue
            S = F * m
            t = B.R.one_trade(s, arrs, s["drive"], S, K)
            jx = int(np.searchsorted(tsn, np.datetime64(t["ex"])))
            cost = max(COST_FRAC * t["px"], spread[s["e"]], spread[min(jx, len(spread) - 1)])
            rows.append(dict(index=name, day=pd.Timestamp(s["day"]).date(), ent=t["ent"], ex=t["ex"], d=s["drive"],
                             px=t["px"], S=S, pts=t["pts"], mae=t["mae"], mfe=t["mfe"], cost=cost))
        print(f"  {name}: {len(df):,} minutes {df.ts.min():%Y-%m-%d}..{df.ts.max():%Y-%m-%d}; median price by year "
              + ", ".join(f"{y}:{v:,.0f}" for y, v in df.groupby(df.ts.dt.year).close.median().items()), flush=True)
    t = pd.DataFrame(rows)
    TRADES.parent.mkdir(parents=True, exist_ok=True)
    t.to_csv(TRADES, index=False, float_format="%.6g")
    print("\nCFDOPEN2 Stage 1 (kill-only): opening-drive rule, f 0.125, k 8, stop S, flat before the US open.")
    print("KILL if 2016-23 mean R at cost x2 < +0.03 or t < 1.0. 2024-26 shown only.\n")
    t["yr"] = pd.to_datetime(t.day).dt.year
    for name, g in t.groupby("index", sort=False):
        out = []
        for cm in (1, 2):
            g = g.assign(**{f"R{cm}": (g.pts - cm * g.cost) / g.S})
        ins = g[(g.yr >= 2016) & (g.yr <= 2023)]
        oos = g[g.yr >= 2024]
        mu, sd, n = ins.R2.mean(), ins.R2.std(), len(ins)
        tt = mu / (sd / np.sqrt(n)) if n > 1 and sd > 0 else np.nan
        print(f"  {name:7s} 2016-23 n {n:4d}  mean R cost x1 {ins.R1.mean():+.3f}  cost x2 {mu:+.3f} (t {tt:.2f})"
              f"  win {np.mean(ins.R2 > 0):.0%}  target hits {np.mean(ins.pts >= K * ins.S * 0.999):.1%}"
              f"  median cost/S {np.median(ins.cost / ins.S):.3f}   | 2024-26 n {len(oos)} mean R x2 {oos.R2.mean():+.3f}")
        out.append("  per year (cost x2): " + "  ".join(f"{y}:{v:+.2f}" for y, v in g.groupby("yr").R2.mean().items()))
        print("\n".join(out))
        cov = COVER.get(name, {})
        low = {y: c for y, c in cov.items() if c < 0.90}
        print("  data coverage 2016-23 (weekdays with data): " + "  ".join(f"{y}:{c:.0%}" for y, c in cov.items()))
        if low or len(cov) < 8:
            print(f"  -> {name}: INCOMPLETE DATA (years under 90%: {sorted(low)}); no verdict, fetch again", flush=True)
            continue
        print(f"  -> {name}: {'KILLED' if (mu < 0.03 or not tt >= 1.0) else 'SURVIVES to Stage 2'}", flush=True)


# ------------------------------------------------------------------ Stage 2 (local)
_G = {"add": ()}
FP, FP_FUNDED_RISK, FP_FUNDED_LEV = "FunderPro Classic 100K", 0.01, 6.0


def frame_cap(recs, rules, lev, risk, cost_mult=1.0):
    """US100 frame at x1 (CFDREGIME frame_m) with FunderPro's funded 20% margin cap (CFDREGIME Addendum A)."""
    import scripts.cfdregime_20261221 as RG
    if _G["firm"] == FP and abs(risk - FP_FUNDED_RISK) < 1e-12:
        lev = FP_FUNDED_LEV
    return RG.frame_m(recs, rules, lev, risk, cost_mult)


def idx_rows(lo, hi, rules, lev, risk, cm, cv):
    """The added indices' trades, sized like the US100 trade (risk over the stop S, leverage cap on notional)."""
    t = _G["T"]
    t = t[t["index"].isin(_G["add"]) & (t.ent >= lo) & (t.ent < hi)]
    size = rules["size"]
    n_r, n_l = risk * size / (t.S * 2.0), lev * size / (t.px * 2.0)
    n = np.minimum(n_r, n_l)
    cst = n * 2.0 * t.cost * cm
    com = 8.0 * n * 2.0 / cv if cv else 0.0        # per-lot commission as BO.comm (one leg)
    net = n * 2.0 * t.pts - cst - com
    return pd.DataFrame({"entry_ts": t.ent.dt.tz_localize("UTC"), "exit_ts": t.ex.dt.tz_localize("UTC"),
                         "mae_usd": n * 2.0 * t.mae, "mfe_usd": n * 2.0 * t.mfe, "gross_pnl": net + cst + com,
                         "net_pnl": net, "fl_usd": n * 2.0 * t.mae + com, "mmax": n_l / n})


def frames_open(n, er, orb, cm, ticks):
    """CFDLEVER frames_lever, then each index trade joins its New York date's row (L.merge_mm, as the ORB second trade:
    adverse excursions are summed, so the open-loss checks see both trades)."""
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdlever_20261219 as L
    tf, te, rules = _G["orig_frames"](n, er, orb, cm, ticks)
    if not _G["add"] or not len(tf):
        return tf, te, rules
    rf, er0, _ = L._G["best"].get(n, (.01, A.SET[n][1], "none"))
    er = er0 if er is None else er
    le, lf = BO.levs(n)
    if n == FP:
        lf = FP_FUNDED_LEV
    cv = BO.COMM.get(n, 0.0)
    lo = tf.entry_ts.min().tz_convert(None).normalize() - pd.Timedelta(days=1)
    hi = tf.entry_ts.max().tz_convert(None).normalize() + pd.Timedelta(days=1)
    tf = L.merge_mm(tf, idx_rows(lo, hi, rules, lf, rf, cm, cv))
    te = L.merge_mm(te, idx_rows(lo, hi, rules, le, er, cm, 0.0))
    return tf, te, rules


def one2(job):
    import scripts.cfdregime_20261221 as RG
    n, add = job
    _G["add"], _G["firm"] = add, n
    RG.X._G["var"] = ("BASE",)
    RG._G["mult"], RG._G["cap"] = {}, 9.9
    r = RG.X.one((n, ("BASE",)))
    return (n, "+".join(add) or "BASE") + r[2:]


def stage2():
    import ast
    import multiprocessing as mp
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdlever_20261219 as L
    import scripts.cfdregime_20261221 as RG
    import scripts.cfdtick2_20261218 as T2
    X = RG.X
    s1 = open("docs/jx_runs/cfdopen2_stage1.txt").read()
    surv = [nm for nm in IDX if f"-> {nm}: SURVIVES" in s1]
    print(f"CFDOPEN2 Stage 2: indices surviving Stage 1: {surv or 'none'}")
    if not surv:
        return
    t = pd.read_csv(TRADES, parse_dates=["ent", "ex"])
    _G["T"] = t
    BO.setup()
    L.FINAL.clear()
    L.FINAL[FP] = "C1.5"
    CI.leg = lambda *a: T2._tick_on(T2.leg_cs, *a)
    L._G["best"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                    for ln in open("docs/jx_runs/cfdboost_20261218.txt") if ln.strip().startswith("BEST|")}
    L._G["lever"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                     for ln in open("docs/jx_runs/cfdlever_20261219.txt") if ln.strip().startswith("LEVER|")}
    L._G["sim"] = L.build_sim()
    X._G["orig_days"] = CI.days
    CI.days = X.days_v
    CI.frame = frame_cap
    _G["orig_frames"] = L.frames_lever
    L.frames_lever = frames_open
    adds = [()] + [(x,) for x in surv] + ([tuple(surv)] if len(surv) > 1 else [])
    jobs = [(n, a) for n in X.ACCTS for a in adds]
    with mp.get_context("fork").Pool(4) as p:
        res = p.map(one2, jobs)
    R = {}
    for n, vn, yr, win, cash in res:
        R.setdefault(n, {})[vn] = (yr, win, cash)
    train = [str(y) for y in range(2016, 2024)]
    print("US100 + index trades, NQ 1m bars + Dukascopy 1m, cost x2; choice = best mean of the 3 worst years 2016-23;"
          " PASS needs 24-26 >= 1.10x BASE, walk-forward 2019-26 >= 1.05x, cash <= 1.25x\n")
    for n in X.ACCTS:
        r = R[n]
        print(n)
        print(f"   {'variant':18s} {'w3 16-23':>9s} {'16-20':>8s} {'24-26':>8s} {'cash':>7s}   " +
              " ".join(f"{y[2:]:>6s}" for y in X.YW))
        for vn, (yr, win, cash) in r.items():
            print(f"   {vn:18s} {X.w3(yr, train):>9,.0f} {win['16-20']:>8,.0f} {win['24-26']:>8,.0f} {cash:>7,.0f}   " +
                  " ".join(f"{yr[y] / 1000:>6.1f}" for y in X.YW))
        ch = max(r, key=lambda vn: (round(X.w3(r[vn][0], train), 6), vn == "BASE"))
        wf, wb = [], []
        for y in range(2019, 2027):
            past = [str(z) for z in range(2016, y)]
            pick = max(r, key=lambda vn: (round(X.w3(r[vn][0], past), 6), vn == "BASE"))
            wf.append(r[pick][0][str(y)])
            wb.append(r["BASE"][0][str(y)])
        b24, c24 = r["BASE"][1]["24-26"], r[ch][1]["24-26"]
        ok = (ch != "BASE" and c24 >= 1.10 * b24 and np.mean(wf) >= 1.05 * np.mean(wb)
              and r[ch][2] <= 1.25 * r["BASE"][2])
        print(f"   choice {ch}: 24-26 {c24:,.0f} vs BASE {b24:,.0f} ({c24 / b24:.2f}x); walk-forward 2019-26 "
              f"{np.mean(wf):,.0f} vs {np.mean(wb):,.0f} ({np.mean(wf) / np.mean(wb):.2f}x); cash {r[ch][2]:,.0f} vs "
              f"{r['BASE'][2]:,.0f} -> {'STAGE 2 PASS' if ok else 'FAIL'}\n")


if __name__ == "__main__":
    {"stage1": stage1, "stage2": stage2}[sys.argv[1]]()
