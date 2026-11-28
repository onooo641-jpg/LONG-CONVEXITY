"""Batch NF39 #714-#717: HL thin-alt lead-lag, residual reversal, hour-of-day, weekend (docs/PREREG_BATCH_NF39_20261128.md).

    uv run python -m scripts.batch_nf39_20261128 | tee docs/jx_runs/batch_nf39_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_nf15_20261128 as B15

T = B15.T
S1_END, S2 = B15.S1_END, B15.S2
LEG, CAP, SHARE, POT, MINV = 0.0009, 1500.0, 0.01, 15000.0, 20_000.0


def load():
    d = pd.read_parquet(B15.PUB / "wickscale_hl_1h.parquet")
    d["ts"] = pd.to_datetime(d["t"], unit="ms", utc=True).dt.floor("h")
    d = d[(d["c"] > 0)].drop_duplicates(["coin", "ts"])
    d["v_usd"] = d["v"] * d["c"]
    idx = pd.date_range(d["ts"].min(), d["ts"].max(), freq="h")
    C = d.pivot(index="ts", columns="coin", values="c").reindex(idx)
    V = d.pivot(index="ts", columns="coin", values="v_usd").reindex(idx).fillna(0.0)
    return C, V


def next_traded(C, V, i, col, kmax=3):
    for k in range(1, kmax + 1):
        if i + k < len(C) and V.iat[i + k, col] > 0 and C.iat[i + k, col] == C.iat[i + k, col]:
            return i + k
    return None


def pot_scale(e, key):
    tot = e.groupby(key)["size"].transform("sum")
    e["size"] = e["size"] * np.minimum(1.0, POT / tot)
    return e


def stats(e, lo, hi, extra=0.0):
    return B15.summ(e, lo, hi, extra)


def judge(num, label, e, lo, std, legs=1, delayed=None, s1_kill=None):
    print(f"{num} {label}")
    if e.empty:
        print("   no trades\n")
        return
    a, b, b15 = stats(e, lo, S1_END), stats(e, *S2), stats(e, *S2, extra=0.5 * LEG * legs)
    print(B15.fmt(f"Stage 1 {lo.date()}..2026-08-15", a))
    print(B15.fmt("Stage 2 2026-08-16..2026-11-25", b))
    print(f"   costs x1.5 Stage 2 mean {b15.get('m', np.nan):+.2%}")
    dok = True
    if delayed is not None:
        dd = delayed[(delayed["ts"] >= S2[0]) & (delayed["ts"] < S2[1])].dropna(subset=["d"])
        t = dd["d"].mean() / (dd["d"].std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 1 else np.nan
        dok = bool(len(dd) and dd["d"].mean() > 0)
        print(f"   stale-print check, Stage 2 one traded hour later: n {len(dd)}, mean {dd['d'].mean():+.2%} (t {t:.2f})")
    if s1_kill if s1_kill is not None else (a.get("n", 0) >= 30 and not a["m"] > 0):
        v = "KILL (Stage 1)"
    else:
        n_ok = b.get("n", 0) >= (30 if std else 10)
        m_ok = b.get("m", -1) >= (0.003 if std else 1e-12)
        ok = n_ok and m_ok and b["t"] >= 2 and b["ex3"] > 0 and b15["m"] > 0 and b["usd"] >= 1000 and dok
        v = "PASS" if ok else "FAIL"
        if ok:
            v += " (forward log)" if b["t"] >= 2.5 else " (t < 2.5: not forward-logged)"
    print(f"   VERDICT {v}\n")


def main():
    C, V = load()
    alts = [c for c in C.columns if c not in ("BTC", "ETH")]
    print(f"HL hourly: {len(alts)} alts + BTC, {C.index.min()}..{C.index.max()}\n")
    lo = C.index.min()
    btc = C["BTC"].ffill()
    rb = btc.pct_change(fill_method=None)
    Cf = C.ffill()
    R = Cf.pct_change(fill_method=None)
    cols = {c: j for j, c in enumerate(C.columns)}

    # #714 lead-lag
    rows = []
    for i in np.flatnonzero((rb.abs() >= 0.01).to_numpy()):
        sgn = np.sign(rb.iat[i])
        for c in alts:
            j = cols[c]
            if not (V.iat[i, j] >= MINV and C.iat[i, j] == C.iat[i, j]):
                continue
            x = next_traded(C, V, i, j)
            if x is None:
                continue
            r = sgn * (C.iat[x, j] / C.iat[i, j] - 1) - LEG
            d = np.nan
            y = next_traded(C, V, x, j)
            if y is not None:
                d = sgn * (C.iat[y, j] / C.iat[x, j] - 1) - LEG
            rows.append({"ts": C.index[i], "coin": c, "ret": r, "d": d, "size": min(CAP, SHARE * V.iat[i, j])})
    e = pot_scale(pd.DataFrame(rows), "ts")
    judge("#714", "BTC -> thin-alt lead-lag (|BTC 1h| >= 1%, follow for 1h)", e, lo, True, delayed=e[["ts", "d"]])

    # #715 residual reversal
    rows = []
    days = [t for t in C.index if t.hour == 0 and t >= lo + pd.Timedelta(days=31)]
    V24 = V.rolling(24, min_periods=24).sum()
    for t in days:
        i = C.index.get_loc(t)
        if i + 24 >= len(C):
            break
        win = R.iloc[i - 720 + 1:i + 1]
        vb = win["BTC"].var()
        r24b = btc.iat[i] / btc.iat[i - 24] - 1
        cand = []
        for c in alts:
            j = cols[c]
            if not (V24.iat[i, j] >= 480_000 and V.iat[i, j] > 0 and C.iat[i, j] == C.iat[i, j] and C.iat[i - 24, j] == C.iat[i - 24, j]):
                continue
            beta = win[c].cov(win["BTC"]) / vb if vb > 0 else 1.0
            cand.append((C.iat[i, j] / C.iat[i - 24, j] - 1 - beta * r24b, c, j))
        if len(cand) < 10:
            continue
        cand.sort()
        for sgn, grp in ((1, cand[:5]), (-1, cand[-5:])):
            for _, c, j in grp:
                x = None
                for k in range(24, 28):
                    if i + k < len(C) and V.iat[i + k, j] > 0 and C.iat[i + k, j] == C.iat[i + k, j]:
                        x = i + k
                        break
                if x is None:
                    continue
                rows.append({"ts": t, "coin": c, "ret": sgn * (C.iat[x, j] / C.iat[i, j] - 1) - LEG,
                             "size": min(CAP, SHARE * V24.iat[i, j])})
    judge("#715", "daily residual reversal (long 5 lowest / short 5 highest BTC-residual, 24h)", pd.DataFrame(rows), lo, True)

    # basket hourly return: alts with >= $20K volume in the previous hour and trades in both hours
    ok = (V[alts].shift() >= MINV) & (V[alts] > 0) & C[alts].notna() & C[alts].shift().notna()
    hr = (C[alts] / C[alts].shift() - 1).where(ok)
    bask = hr.mean(axis=1)
    cap = (SHARE * V[alts].shift().where(ok)).sum(axis=1).clip(upper=POT)
    s1 = bask[bask.index < S1_END]
    by_h = s1.groupby(s1.index.hour).mean()
    top = list(by_h.sort_values(ascending=False).index[:3])
    print("#716 hour-of-day: Stage 1 mean basket return by UTC hour (top 3 selected):")
    print("   " + ", ".join(f"{h:02d}h {by_h[h]:+.3%}" for h in top) + f"; all-hours mean {s1.mean():+.3%}")
    sel = bask[bask.index.hour.isin(top)].dropna()
    e = pd.DataFrame({"ts": sel.index, "ret": sel.to_numpy() - LEG, "size": cap.reindex(sel.index).to_numpy()})
    judge("#716", f"hour-of-day basket long in hours {top} (selected on Stage 1)", e, lo, False,
          s1_kill=bool(by_h[top].mean() <= LEG))

    # #717 weekend: basket minus BTC, Sat 00:00 -> Mon 00:00
    rows = []
    for t in [t for t in C.index if t.dayofweek == 5 and t.hour == 0]:
        i = C.index.get_loc(t)
        if i + 48 >= len(C):
            break
        m = (V[alts].iloc[i - 24:i].sum() >= 480_000) & C[alts].iloc[i].notna() & C[alts].iloc[i + 48].notna()
        cs = [c for c in alts if m[c]]
        if len(cs) < 10:
            continue
        rbk = float((C[cs].iloc[i + 48] / C[cs].iloc[i] - 1).mean())
        rows.append({"ts": t, "raw": rbk - (btc.iat[i + 48] / btc.iat[i] - 1), "size": POT})
    w = pd.DataFrame(rows)
    s1m = w.loc[w["ts"] < S1_END, "raw"].mean()
    sgn = 1 if s1m > 0 else -1
    w["ret"] = sgn * w["raw"] - 2 * LEG
    print(f"#717 weekend: Stage 1 mean basket-minus-BTC {s1m:+.2%} over {int((w['ts'] < S1_END).sum())} weekends -> direction "
          f"{'long alts' if sgn > 0 else 'short alts'}")
    judge("#717", "alt weekend drift (basket minus BTC, Sat->Mon, direction from Stage 1)", w, lo, False, legs=2,
          s1_kill=bool(abs(s1m) <= 2 * LEG))


if __name__ == "__main__":
    main()
