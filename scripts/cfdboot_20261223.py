"""CFDBOOT Part 1 (docs/PREREG_CFDBOOT_20261223.md): risk sizes of the ready accounts on resampled histories.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv BOOT_ACC=fxify uv run python -u -m scripts.cfdboot_20261223
"""
from __future__ import annotations

import copy
import datetime as dt
import multiprocessing as mp
import os
import pickle
from pathlib import Path

import numpy as np
import pandas as pd

import scripts.cfdfirms3_20261217 as F3

PLAIN = {k: copy.deepcopy(F3.P[k][0]) for k in ("Finotive 1-Phase 100K", "FundingPips 1-Step Flex 100K")}   # before cfdfirms4 clears F3.P

import scripts.cfdbook_20261221 as BK
import scripts.cfdfirms4_20261221 as F4
import scripts.cfdkeep2_20261223 as K
import scripts.cfdnews2_20261223 as N2
import scripts.finpro_20261223 as FP

L = BK.L
LO, HI = "2024-01-01", FP.END
POOLS = {"16-23": ("2016-01-01", "2024-01-01"), "24-26": ("2024-01-01", FP.END)}
ER = (.005, .0075, .01, .0125, .015, .02)
RF = (.0025, .00375, .005, .0075, .01, .0125, .015)
VEN, F1, FPIPS = "Venus 1-Step 100K", "Finotive 1-Phase 100K", "FundingPips 1-Step Flex 100K"
# key: (engine name, current (er, rf), funded cap, leverage options (challenge, funded))
ACC = {"fxify": (K.FX2, (.0075, .005), .0075, [(4, 4)]), "fpips": (FPIPS, (.015, .01), .01, [(20, 5)]),
       "finpro": ("pro", (.02, .0125), .015, [(10, 10), (11.5, 11.5)]), "venus": (VEN, (.01, .01), .015, [(20, 20)]),
       "fin1": (F1, (.01, .01), .015, [(10, 10), (11.5, 11.5)]), "blue": (K.BB, (.0075, .0075), .0125, [(8, 8)])}
_G = {}
PREP = Path("data/cache/cfdboot_prep.pkl")      # day records and rules, rebuilt when missing (55 s)


def rules_of(key):
    return copy.deepcopy(_G["rules"][key])


def setup():
    import scripts.cfdfirms3_20261217 as F3
    import scripts.cfdscale_20261217 as SC
    _G["sim"] = L.build_sim()
    if PREP.exists():
        _G.update(pickle.load(open(PREP, "rb")))
        return lay_paths()
    real, _, _ = FP.load()
    _G["real"] = real
    nd = SC.NEWS_DAYS if SC.NEWS else set()
    x = real.ex.dt.tz_localize("UTC").dt.tz_convert("America/New_York")
    m = x.dt.hour * 60 + x.dt.minute
    _G["nz"] = (m.between(595, 605) & (real.pts > 0) & np.array([SC.NEWS and (nd is None or d in nd) for d in real.day])).to_numpy()
    _G["skip"] = np.array([d in (N2.calendar_days() | N2.ism() | N2.fomc()) for d in real.day])
    r = copy.deepcopy(F4.BATCH["22"][K.FX][0])
    r.update(size=200_000.0, activation=1029.0)
    _G["rules"] = {"fxify": r, "blue": copy.deepcopy(F4.BATCH["22"][K.BB][0]), "venus": copy.deepcopy(F4.BATCH["6"][VEN][0]),
                   "fin1": BK.patch4(F1, PLAIN[F1]), "fpips": PLAIN[FPIPS]}
    pickle.dump({k: _G[k] for k in ("real", "nz", "skip", "rules")}, open(PREP, "wb"))
    lay_paths()


def lay_paths():
    real = _G["real"]
    wk = np.array([FP.week(d) for d in real.day])
    ix = {w: np.where(wk == w)[0] for w in set(wk)}
    slot = [FP.week(dt.date.fromisoformat(LO)) + dt.timedelta(7 * k) for k in range(148)]
    _G["paths"] = {}
    for p, (lo, hi) in POOLS.items():
        w = [q for q in sorted(ix) if dt.date.fromisoformat(lo) <= q < dt.date.fromisoformat(hi)]
        rng = np.random.default_rng(1)
        out = []
        for _ in range(200):
            s = [w[(j + b) % len(w)] for j in rng.integers(0, len(w), len(slot) // 4 + 1) for b in range(4)][:len(slot)]
            i = np.concatenate([ix[q] for q in s])
            sh = np.concatenate([np.full(len(ix[q]), (t - q).days) for t, q in zip(slot, s)])
            out.append((i, sh))
        _G["paths"][p] = out


def frame(rules, lev, risk, extra=0.0):
    """Trades at one size: the audited frame (cost = 0.0075% of price) plus `extra` points a round trip."""
    d, size = _G["real"], rules["size"]
    q = np.minimum(risk * size / d.S, lev * size / d.px).to_numpy()
    cost = q * (FP.FRAC * d.px.to_numpy() + extra)
    net = q * d.pts.to_numpy() - cost
    net[_G["nz"] & (net > 0)] = 0.0
    return dict(mae_usd=q * d.mae.to_numpy(), mfe_usd=q * d.mfe.to_numpy(), gross_pnl=net + cost, net_pnl=net, fl_usd=q * d.mae.to_numpy())


def lay(fr, path, skip=None):
    i, sh = path
    if skip is not None:
        k = ~skip[i]
        i, sh = i[k], sh[k]
    d = _G["real"]
    td = pd.to_timedelta(sh, "D")
    df = pd.DataFrame({k: v[i] for k, v in fr.items()})
    df["entry_ts"] = pd.DatetimeIndex(d.ent.to_numpy()[i]) .tz_localize("UTC") + td
    df["exit_ts"] = pd.DatetimeIndex(d.ex.to_numpy()[i]).tz_localize("UTC") + td
    return df


def runs(key, pool, er, rf, lev, extra, n, events=False):
    """-> list of (yr, dip[, events]) over the first n histories."""
    if key == "finpro":
        d = _G["real"]
        FP.LEV = lev[1]
        a = FP.arr(d)
        o = []
        for i, sh in _G["paths"][pool][:n]:
            b = {k: a[k][i] for k in ("S", "px", "pts", "mae", "nz")}
            b["day"] = np.array([x + dt.timedelta(int(s)) for x, s in zip(a["day"][i], sh)], dtype=object)
            r = FP.replay(b, "1-Step Pro", LO, HI, ("risk", er, rf), extra=extra, events=events)
            o.append((r[0], r[1], r[3]) if events else r[:2])
        return o
    R = rules_of(key)
    te, tf = frame(R, lev[0], er, extra), frame(R, lev[1], rf, extra)
    sk = _G["skip"] if key == "blue" else None
    o = []
    for p in _G["paths"][pool][:n]:
        r = _G["sim"](lay(tf, p, sk), R, LO, HI, events=events, te=lay(te, p, sk))
        o.append((r[0], r[1], r[4]) if events else r[:2])
    return o


def job(j):
    return j, np.array(runs(*j))


def stat(x):
    y, d = x.T
    return y.mean(), np.percentile(y, 5), np.mean(y < 0), np.median(d), np.percentile(d, 90)


def check():
    """The real 2024-26 history through this file's frames must give the audited single-history figures."""
    known = {"fxify": (25212, 4136), "fpips": (26243, 2664), "fin1": (23600, 5900), "venus": (50308, 1350), "blue": (15030, 3630)}
    d = _G["real"]
    i = np.where(np.array([str(x) >= LO for x in d.day]))[0]
    _G["paths"]["real"] = [(i, np.zeros(len(i), int))]
    for k, v in known.items():
        r = runs(k, "real", *ACC[k][1], ACC[k][3][0], 0.0, 1)[0]
        print(f"   check {k:6s} {r[0]:>8,.0f} cash {r[1]:>6,.0f}   audited {v[0]:>8,.0f} cash {v[1]:>6,.0f}")


def main():
    setup()
    if os.environ["BOOT_ACC"] == "check":
        return check()
    for key in os.environ["BOOT_ACC"].split(","):
        n, cur, cap, levs = ACC[key]
        cells = [(er, rf, lv) for lv in levs for er in ER for rf in RF if rf <= cap + 1e-9]
        c0 = (*cur, levs[0])
        with mp.get_context("fork").Pool(4) as p:
            r = dict(p.imap_unordered(job, [(key, "16-23", *c, 1.0, 60) for c in cells], chunksize=2))
            sc = {c: r[(key, "16-23", *c, 1.0, 60)][:, 0].mean() for c in cells}
            top = sorted(sc, key=sc.get, reverse=True)[:3]
            full = [c0] + [c for c in top if c != c0]
            q = dict(p.imap_unordered(job, [(key, pool, *c, e, 200) for c in full for pool in POOLS for e in (0.0, 1.0)]))
        print(f"\n== {key}: {n}  current {cur[0]:.2%}/{cur[1]:.3%} (60-history score {sc.get(c0, float('nan')):,.0f}); {len(cells)} cells")
        print(f"   {'cell':32s} {'pool':6s} cost {'mean':>8s} {'5%':>8s} {'lose':>5s} {'cash50':>7s} {'cash90':>7s}")
        pick = max(full, key=lambda c: q[(key, "16-23", *c, 1.0, 200)][:, 0].mean())
        ok = []
        for c in full:
            for pool in POOLS:
                for e in (0.0, 1.0):
                    s = stat(q[(key, pool, *c, e, 200)])
                    tag = "current" if c == c0 else ""
                    print(f"   {c[0]:.2%}/{c[1]:.3%} lev {c[2][0]:g}/{c[2][1]:g} {tag:8s} {pool:6s}  +{e:.0f}  {s[0]:>8,.0f} {s[1]:>8,.0f} {s[2]:>5.1%} {s[3]:>7,.0f} {s[4]:>7,.0f}")
                    if c == pick and pool == "24-26":
                        b = stat(q[(key, pool, *c0, e, 200)])
                        ok.append((s[0] / b[0] >= 1.10 and s[4] <= 1.25 * b[4]) or (s[0] / b[0] >= .95 and s[4] <= .75 * b[4]))
        print(f"   CHOICE {pick[0]:.2%}/{pick[1]:.3%} lev {pick[2]}: " + ("current kept (best)" if pick == c0 else "ADOPT" if all(ok) else "keep current (gate not met)"), flush=True)


if __name__ == "__main__":
    main()
