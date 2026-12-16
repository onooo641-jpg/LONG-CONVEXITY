"""CFDNEW (docs/PREREG_CFDNEW_20261216.md): new strategies for CFD/perp prop rules.
Stage 1: zero-edge random brackets (does the rule structure pay?). Stage 2: N1/N2/N3 fixed index strategies.

    uv run python -m scripts.cfdnew_20261216 | tee docs/jx_runs/cfdnew_20261216.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp
import sys

import numpy as np
import pandas as pd

import scripts.cfdsweep_20261216 as S
import scripts.cfdsweep_real_20261216 as REAL
import scripts.cryptostock_price_20261216 as P
from ict import data as D

M = S.M
M.WIN["ALL"] = ("2016-01-01", M.WIN["HOLDOUT"][1])
SWAP = 0.07 / 360
COST = 1.5


def inst(ml, daily, cons, split, price, every, size=100_000):
    r = P.prod(size, 0, daily, ml, price, split, instant=True)
    return dc.replace(r, consistency_target=cons, consistency_days=1, payout_every_days=every)


def tpl(shape, price):
    return dc.replace(S.rules(shape, 100_000, "close-only"), one_time_price=price, reset=price, payout_every_days=14.0)


# key -> (rules, size, leverage, daily limit)
PRODUCTS = {
    "OFP": (inst(.05, .03, None, .80, 1499.0, 30.0), 100_000, 20, .03),
    "BG": (REAL.bg(779.0), 100_000, 10, .03),
    "IFUNDS": (inst(.06, None, None, .50, 2200.0, None), 100_000, 20, None),
    "EVER": (inst(.05, .03, .20, .80, 1699.0, 14.0), 100_000, 20, .03),
    "PROPR": (P.prod(50_000, .10, .03, .05, 495.0, .80), 50_000, 40, .03),
    "VELO": (P.prod(100_000, .10, .04, .07, 499.0, .80), 100_000, 20, .04),
    "TPL-H": (tpl("H instant, 4% day, 6% static, 20% cons", 1000.0), 100_000, 20, .04),
    "TPL-C": (tpl("C 2-step 8/4, 4% day, 8% static, 90%", 500.0), 100_000, 20, .04),
}

_BARS = {}


def bars():
    if "b" not in _BARS:
        b = D.load("1m")
        b = b[(b.ts >= pd.Timestamp("2015-01-01", tz="UTC")) & (b.ts < pd.Timestamp("2026-10-29", tz="UTC"))]
        _BARS["b"] = b.reset_index(drop=True)
    return _BARS["b"]


def _arr():
    b = bars()
    return (b.ts.to_numpy(), b.high.to_numpy(), b.low.to_numpy(), b.close.to_numpy(),
            pd.to_datetime(b.trading_date).to_numpy(), b.minutes_from_midnight.to_numpy())


def base(rows):
    """rows: (entry_i, exit_i, dir, exit_px or nan); returns per-micro base trades."""
    ts, hi, lo, cl, td, mn = _A
    out = []
    for ei, xi, d, xp in rows:
        e = cl[ei]
        x = cl[xi] if np.isnan(xp) else xp
        seg_hi, seg_lo = hi[ei + 1:xi + 1].max(), lo[ei + 1:xi + 1].min()
        mae = (e - seg_lo) if d > 0 else (seg_hi - e)
        mfe = (seg_hi - e) if d > 0 else (e - seg_lo)
        if not np.isnan(xp):
            mae = min(mae, abs(e - xp)) if (xp - e) * d < 0 else mae
        nights = int((pd.Timestamp(td[xi]) - pd.Timestamp(td[ei])).days)
        out.append((ts[ei], ts[xi], e, (x - e) * d, max(0.0, mae), max(0.0, mfe), nights, pd.Timestamp(td[xi]).date()))
    return pd.DataFrame(out, columns=["entry_ts", "exit_ts", "entry_price", "pts", "mae_pts", "mfe_pts", "nights", "trading_date"])


def book(b, units_fn, size, lev, pts_cost=COST, swap=SWAP):
    """units_fn(b) -> micros wanted per trade; capped at lev*size notional; $2 per point per micro."""
    want = units_fn(b)
    cap = lev * size / (b.entry_price.to_numpy() * 2.0)
    c = np.minimum(want, cap)
    notional = c * b.entry_price.to_numpy() * 2.0
    gross = c * 2.0 * b.pts.to_numpy()
    net = gross - c * 2.0 * pts_cost - swap * notional * b.nights.to_numpy()
    return pd.DataFrame({"entry_ts": b.entry_ts, "exit_ts": b.exit_ts, "entry_price": b.entry_price, "contracts": c,
                         "gross_pnl": gross, "net_pnl": net, "mae_usd": c * 2.0 * b.mae_pts.to_numpy(),
                         "mfe_usd": c * 2.0 * b.mfe_pts.to_numpy(), "trading_date": b.trading_date}).sort_values("exit_ts").reset_index(drop=True)


# ---------------- Stage 1: random brackets ----------------
def random_rows(seed, s_pts, k):
    ts, hi, lo, cl, td, mn = _A
    rng = np.random.default_rng(seed)
    rows = []
    for d, (a, z) in _DAYS.items():
        m = mn[a:z]
        cand = np.nonzero((m >= 575) & (m <= 870))[0]
        ends = np.nonzero(m <= 955)[0]
        if len(cand) == 0 or len(ends) == 0:
            continue
        ei = a + cand[rng.integers(len(cand))]
        last = a + ends[-1]
        dr = 1 if rng.random() < 0.5 else -1
        e = cl[ei]
        stop, tgt = e - dr * s_pts, e + dr * k * s_pts
        h, l = hi[ei + 1:last + 1], lo[ei + 1:last + 1]
        if len(h) == 0:
            continue
        hit_s = np.nonzero((l <= stop) if dr > 0 else (h >= stop))[0]
        hit_t = np.nonzero((h >= tgt) if dr > 0 else (l <= tgt))[0]
        fs = hit_s[0] if len(hit_s) else 10**9
        ft = hit_t[0] if len(hit_t) else 10**9
        if fs == 10**9 and ft == 10**9:
            rows.append((ei, last, dr, np.nan))
        elif fs <= ft:
            rows.append((ei, ei + 1 + fs, dr, stop))
        else:
            rows.append((ei, ei + 1 + ft, dr, tgt))
    return rows


def s1_cell(args):
    seed, s_pts, k = args
    b = base(random_rows(seed, s_pts, k))
    out = {}
    for key, (r, size, lev, daily) in PRODUCTS.items():
        for rk in (0.005, 0.01, 0.02):
            if daily is not None and rk >= daily:
                continue
            t = book(b, lambda x: np.full(len(x), rk * size / (s_pts * 2.0)), size, lev, swap=0.0)
            out[(key, s_pts, k, rk, seed)] = P.one(t, r, "ALL")[0]
    return out


# ---------------- Stage 2: fixed strategies ----------------
def strat_rows(name):
    ts, hi, lo, cl, td, mn = _A
    keys = list(_DAYS)
    e_i, x_open, x_close = {}, {}, {}
    for d, (a, z) in _DAYS.items():
        m = mn[a:z]
        ends = np.nonzero(m <= 955)[0]
        opens = np.nonzero(m >= 575)[0]
        if len(ends):
            e_i[d] = a + ends[-1]
        if len(opens):
            x_open[d] = a + opens[0]
    rows = []
    closes = pd.Series({d: cl[i] for d, i in e_i.items()})
    sma = closes.rolling(200).mean()
    for j, d in enumerate(keys[:-3]):
        if d not in e_i:
            continue
        if name in ("N1", "N2"):
            nd = keys[j + 1]
            if nd not in x_open or x_open[nd] <= e_i[d]:
                continue
            if name == "N2" and not (closes.get(d, np.nan) > sma.get(d, np.inf)):
                continue
            rows.append((e_i[d], x_open[nd], 1, np.nan))
        else:  # N3
            nd = keys[j + 1]
            if pd.Timestamp(nd).month == pd.Timestamp(d).month:
                continue
            x = keys[j + 3]
            if x in e_i:
                rows.append((e_i[d], e_i[x], 1, np.nan))
    return rows


LS = (0.5, 1, 2, 3, 5, 10)


def s2_cell(args):
    name, key, L, pts, swap = args
    r, size, lev, _ = PRODUCTS[key]
    b = _S2[name]
    t = book(b, lambda x: L * size / (x.entry_price.to_numpy() * 2.0), size, lev, pts, swap)
    return args, {w: P.one(t, r, w) for w in ("SEARCH", "VALIDATE", "HOLDOUT")}


def init():
    global _A, _DAYS
    _A = _arr()
    td = _A[4]
    starts = np.r_[0, np.nonzero(td[1:] != td[:-1])[0] + 1]
    endsx = np.r_[starts[1:], len(td)]
    _DAYS = {td[a]: (a, z) for a, z in zip(starts, endsx)}


_S2 = {}


def main() -> int:
    init()
    print("CFDNEW (docs/PREREG_CFDNEW_20261216.md). US100 = NQ 1m bars; 1.5 pts/round trip; swap 7%/yr notional per night.")
    # Stage 1
    jobs = [(seed, s, k) for seed in range(1, 21) for s in (15, 30, 60) for k in (1, 2, 4)]
    with mp.get_context("fork").Pool(4) as pool:
        res = {}
        for o in pool.imap_unordered(s1_cell, jobs, chunksize=1):
            res.update(o)
    print("\nSTAGE 1: zero-edge random brackets, 2016-01..2026-10, one account, median of 20 seeds ($/yr after fees)")
    print(f"{'product':<8}{'best cell (S pts, k, risk)':<30}{'median $/yr':>12}{'seeds > 0':>10}{'worst cell median':>18}")
    s1_any = False
    for key in PRODUCTS:
        cells = {}
        for (kk, s, k, rk, seed), v in res.items():
            if kk == key:
                cells.setdefault((s, k, rk), []).append(v)
        med = {c: float(np.median(v)) for c, v in cells.items()}
        best = max(med, key=med.get)
        pos = np.mean([v > 0 for v in cells[best]])
        s1_any |= med[best] > 0
        print(f"{key:<8}{f'S={best[0]}, k={best[1]}, {best[2]:.1%}':<30}{med[best]:>12,.0f}{pos:>10.0%}{min(med.values()):>18,.0f}")
    print(f"Stage 1: structure pays a zero-edge strategy somewhere: {'YES' if s1_any else 'NO'} (kill-only; Stage 2 judges)")
    # Stage 2
    for n in ("N1", "N2", "N3"):
        _S2[n] = base(strat_rows(n))
    print("\nSTAGE 2 own-capital check (no prop): L=1 on $100K, 2016-01..2026-10, net of 1.5 pts + 7% swap")
    own = {}
    for n, b in _S2.items():
        t = book(b, lambda x: 100_000 / (x.entry_price.to_numpy() * 2.0), 100_000, 100)
        t = t[(t.entry_ts >= pd.Timestamp("2016-01-01", tz="UTC"))]
        t0 = book(b, lambda x: 100_000 / (x.entry_price.to_numpy() * 2.0), 100_000, 100, swap=0.0)
        t0 = t0[(t0.entry_ts >= pd.Timestamp("2016-01-01", tz="UTC"))]
        own[n] = t.net_pnl.sum()
        print(f"  {n}: {len(t)} trades, net ${t.net_pnl.sum():,.0f} (${t.net_pnl.sum()/10.83:,.0f}/yr); gross "
              f"${t.gross_pnl.sum():,.0f}; swap 0%: ${t0.net_pnl.sum():,.0f}")
    jobs = [(n, key, L, pts, sw) for n in _S2 for key in PRODUCTS for L in LS for pts in (1.5, 3.0) for sw in (SWAP, 0.0)
            if not (pts == 3.0 and sw == 0.0)]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(s2_cell, jobs, chunksize=4))
    print("\nSTAGE 2: L chosen on 2016-20; 2021-23 and 2024-26 read once. $/yr per account.")
    print(f"{'strat':<6}{'product':<8}{'L':>5}{'16-20':>9}{'21-23':>9}{'24-26':>9}{'cash':>8}{'ROI':>6}{'2x cost':>9}{'nbrs':>6}"
          f"{'swap0 24-26':>12}  verdict")
    npass = 0
    for n in _S2:
        for key in PRODUCTS:
            ks = [k for k in R if k[0] == n and k[1] == key and k[3] == 1.5 and k[4] == SWAP]
            ok_ks = [k for k in ks if R[k]["SEARCH"][0] >= 0]
            if not ok_ks:
                print(f"{n:<6}{key:<8}   no L with 2016-20 >= 0  KILL")
                continue

            def cash(k):
                return max(R[k][w][1] for w in ("SEARCH", "VALIDATE", "HOLDOUT"))
            k = max(ok_ks, key=lambda k: R[k]["SEARCH"][0] / cash(k) if cash(k) > 0 else -1e9)
            o = R[k]
            c = cash(k)
            h = o["HOLDOUT"][0]
            roi = h / c if c > 0 else float("nan")
            c2 = R[(n, key, k[2], 3.0, SWAP)]["HOLDOUT"][0]
            j = LS.index(k[2])
            nb = [R[(n, key, LS[x], 1.5, SWAP)]["HOLDOUT"][0] for x in (j - 1, j + 1) if 0 <= x < len(LS)]
            nb_ok = all(v > 0 for v in nb)
            s0 = R[(n, key, k[2], 1.5, 0.0)]["HOLDOUT"][0]
            ok = (o["VALIDATE"][0] >= 0 and h >= 3000 and roi >= P.TOPSTEP_ROI and c2 > 0 and nb_ok and own[n] > 0)
            npass += ok
            print(f"{n:<6}{key:<8}{k[2]:>5}{o['SEARCH'][0]:>9,.0f}{o['VALIDATE'][0]:>9,.0f}{h:>9,.0f}{c:>8,.0f}{roi:>6.0%}"
                  f"{c2:>9,.0f}{'ok' if nb_ok else 'no':>6}{s0:>12,.0f}  {'PASS' if ok else 'fail'}", flush=True)
    print(f"\nStage 2 passes: {npass}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
