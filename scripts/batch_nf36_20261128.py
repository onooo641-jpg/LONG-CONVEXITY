"""Batch NF36 #699-#702: crowded-side funding traded directionally (docs/PREREG_BATCH_NF36_20261128.md).

    uv run python -m scripts.batch_nf36_20261128 | tee docs/jx_runs/batch_nf36_20261128.txt
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

PUB = Path(__file__).resolve().parent.parent / "data" / "public"
S2 = pd.Timestamp("2026-01-01")
END = pd.Timestamp("2026-11-22")
HOLD, CAP, SHARE, MINVOL = 3, 1500.0, 0.01, 200_000.0


def daily_funding(f, sym_col, t_col, unit):
    f = f.copy()
    f["day"] = pd.to_datetime(f[t_col], unit=unit).dt.normalize()
    return f.groupby([sym_col, "day"])["rate"].sum().rename("F")


def prices(c, sym_col, t_col, unit, vol):
    c = c.copy()
    c["day"] = pd.to_datetime(c[t_col], unit=unit).dt.normalize()
    c["usd"] = vol(c)
    c = c.drop_duplicates([sym_col, "day"])
    return c.pivot(index="day", columns=sym_col, values="c").sort_index(), c.pivot(index="day", columns=sym_col, values="usd").sort_index()


def trades(F, px, vol, thr, direction, cost, lo, rng=None):
    Fw = F.unstack(0) if isinstance(F.index, pd.MultiIndex) else F
    Fw = Fw.reindex(px.index)
    rows, busy = [], {}
    for d in px.index:
        if d < lo or d + pd.Timedelta(days=HOLD) > END or d + pd.Timedelta(days=HOLD) not in px.index:
            continue
        frow = Fw.loc[d] if d in Fw.index else pd.Series(dtype=float)
        hit = frow[(frow <= thr) if direction > 0 else (frow >= thr)].index
        if rng is not None:  # placebo: same count, random eligible coins
            elig = [x for x in px.columns if pd.notna(px.at[d, x]) and pd.notna(px.at[d + pd.Timedelta(days=HOLD), x])
                    and vol.at[d, x] >= MINVOL] if d in vol.index else []
            k = len([h for h in hit if h in px.columns])
            hit = list(rng.choice(elig, size=min(k, len(elig)), replace=False)) if k and elig else []
        for s in hit:
            if s not in px.columns or (s in busy and d < busy[s]):
                continue
            p0, p1, v = px.at[d, s], px.at[d + pd.Timedelta(days=HOLD), s], vol.at[d, s] if d in vol.index else np.nan
            if not (pd.notna(p0) and pd.notna(p1) and p0 > 0 and v >= MINVOL):
                continue
            fwin = Fw.loc[d + pd.Timedelta(days=1): d + pd.Timedelta(days=HOLD), s].fillna(0).sum() if s in Fw.columns else 0.0
            ret = direction * (p1 / p0 - 1) - direction * fwin - cost
            rows.append({"day": d, "coin": s, "ret": ret, "fund": -direction * fwin, "size": min(CAP, SHARE * v)})
            busy[s] = d + pd.Timedelta(days=HOLD)
    return pd.DataFrame(rows)


def summ(e, lo, hi, extra=0.0):
    g = e[(e["day"] >= lo) & (e["day"] < hi)] if len(e) else e
    if len(g) < 2:
        return dict(n=len(g))
    r = g["ret"] - extra
    srt = (g["size"] * r).sort_values()
    yrs = max((hi - lo).days, 1) / 365.25
    return dict(n=len(g), m=r.mean(), t=r.mean() / (r.std(ddof=1) / np.sqrt(len(r))), win=(r > 0).mean(),
                ex3=srt.iloc[:-3].sum(), usd=(g["size"] * r).sum() / yrs, fund=g["fund"].mean())


def fmt(lab, s):
    if s.get("m") is None:
        return f"   {lab}: n {s.get('n', 0)}"
    return (f"   {lab}: trades {s['n']} | mean net {s['m']:+.2%} (t {s['t']:.2f}, win {s['win']:.0%}) | funding received {s['fund']:+.2%} "
            f"| ${s['usd']:,.0f}/yr | sum without 3 best ${s['ex3']:,.0f}")


def verdict(num, label, e, cost, s1lo, s2lo, placebo=None):
    print(f"{num} {label}")
    if e.empty:
        print("   no trades\n")
        return
    a = summ(e, s1lo, s2lo) if s1lo < s2lo else dict(n=0)
    b, b15 = summ(e, s2lo, END), summ(e, s2lo, END, extra=0.5 * cost)
    if s1lo < s2lo:
        print(fmt("Stage 1", a))
    print(fmt("Stage 2", b))
    print(f"   costs x1.5 Stage 2 mean {b15.get('m', np.nan):+.2%}")
    pok = True
    if placebo is not None:
        pm = np.nanmean(placebo)
        pok = b.get("m") is not None and b["m"] - pm >= 0.005
        print(f"   placebo short (random eligible coins, same days, 100 draws) Stage 2 mean {pm:+.2%}")
    if a.get("n", 0) >= 30 and not (a["m"] > 0):
        v = "KILL (Stage 1)"
    else:
        ok = (b.get("n", 0) >= 30 and b["m"] >= 0.005 and b["t"] >= 2 and b["ex3"] > 0 and b15["m"] > 0 and b["usd"] >= 1000 and pok)
        v = "PASS" if ok else "FAIL"
    if v == "PASS":
        v += " (forward log)" if b["t"] >= 2.5 else " (t < 2.5: not forward-logged)"
    print(f"   VERDICT {v}\n")


def main():
    af = pd.read_parquet(PUB / "batchnf27_funding.parquet")
    F = daily_funding(af, "symbol", "t", "ms")
    ac = pd.read_parquet(PUB / "wickscale_aster_1d.parquet")
    px, vol = prices(ac, "coin", "t", "ms", lambda c: c["qvol"])
    print(f"Aster: funding {F.index.get_level_values(0).nunique()} perps; candles {px.shape[1]} perps {px.index.min().date()}..{px.index.max().date()}\n")
    lo = pd.Timestamp("2025-01-01")
    ca = 0.0017
    verdict("#699", "Aster long when daily funding <= -0.30%", trades(F, px, vol, -0.003, 1, ca, lo), ca, lo, S2)
    verdict("#700", "Aster long when daily funding <= -0.75%", trades(F, px, vol, -0.0075, 1, ca, lo), ca, lo, S2)
    e = trades(F, px, vol, 0.003, -1, ca, lo)
    rng = np.random.default_rng(1)
    plac = []
    for _ in range(100):
        p = trades(F, px, vol, 0.003, -1, ca, lo, rng=rng)
        plac.append(p[p["day"] >= S2]["ret"].mean() if len(p) else np.nan)
    verdict("#701", "Aster short when daily funding >= +0.30%", e, ca, lo, S2, placebo=plac)
    hf = pd.read_parquet(PUB / "fivehigh_hl_premium.parquet")
    FH = daily_funding(hf, "coin", "t", "ms")
    hc = pd.read_parquet(PUB / "uncharted_385_candles.parquet")
    hpx, hvol = prices(hc, "coin", "t", "ms", lambda c: c["v"] * c["c"])
    hlo = pd.Timestamp("2026-07-29")
    verdict("#702", "HL long when daily funding <= -0.30% (2026-07-29..)", trades(FH, hpx, hvol, -0.003, 1, 0.0019, hlo), 0.0019, hlo, hlo)


if __name__ == "__main__":
    main()
