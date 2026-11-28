"""Batch NF38 #706-#709: stop-run reversals on thin crypto perps (docs/PREREG_BATCH_NF38_20261128.md).

    uv run python -m scripts.batch_nf38_20261128 | tee docs/jx_runs/batch_nf38_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_wk_20261128 as WK

T = WK.T


def wide(d):
    piv = lambda col: d.pivot(index="day", columns="coin", values=col).sort_index()  # noqa: E731
    return piv("o"), piv("h"), piv("l"), piv("c"), piv("usdvol").fillna(0.0)


def signals(O, H, L, C, V, minvol, mode, k, cost, rng=None):
    lo20 = L.shift(1).rolling(20, min_periods=20).min()
    hi20 = H.shift(1).rolling(20, min_periods=20).max()
    hist = C.notna().cumsum() >= 40
    nxt = C.shift(-1)
    ok = hist & (V >= minvol) & nxt.notna() & C.notna()
    if mode == "long":
        sig = ok & (L <= lo20 * k) & (C > lo20)
        ret = nxt / C - 1 - cost
    else:
        sig = ok & (H >= hi20 * k) & (C < hi20)
        ret = -(nxt / C - 1) - cost
    if rng is not None:  # placebo: same number per day, random eligible coins
        S, OK = sig.to_numpy(), ok.to_numpy()
        P = np.zeros_like(S)
        for i in range(len(S)):
            n, el = S[i].sum(), np.flatnonzero(OK[i])
            if n and len(el):
                P[i, rng.choice(el, size=min(n, len(el)), replace=False)] = True
        sig = pd.DataFrame(P, index=sig.index, columns=sig.columns)
    st = sig.stack()
    st = st[st]
    out = pd.DataFrame({"day": st.index.get_level_values(0), "coin": st.index.get_level_values(1)})
    out["ret"] = [ret.at[d, c] for d, c in zip(out["day"], out["coin"])]
    out["size"] = [min(1500.0, 0.01 * V.at[d, c]) for d, c in zip(out["day"], out["coin"])]
    return out.dropna(subset=["ret"])


def summ(e, lo, hi, extra=0.0):
    g = e[(e["day"] >= lo) & (e["day"] < hi)] if len(e) else e
    if len(g) < 2:
        return dict(n=len(g))
    r = g["ret"] - extra
    pnl = (g["size"] * r).groupby(g["day"]).sum().sort_values()
    yrs = max((hi - lo).days, 1) / 365.25
    return dict(n=len(g), m=r.mean(), t=r.mean() / (r.std(ddof=1) / np.sqrt(len(r))), win=(r > 0).mean(),
                usd=pnl.sum() / yrs, ex3=pnl.iloc[:-3].sum())


def fmt(lab, s):
    if s.get("m") is None:
        return f"   {lab}: n {s.get('n', 0)}"
    return f"   {lab}: trades {s['n']} | mean net {s['m']:+.2%} (t {s['t']:.2f}, win {s['win']:.0%}) | ${s['usd']:,.0f}/yr | sum without 3 best days ${s['ex3']:,.0f}"


def verdict(num, label, e, cost, s1, s2, placebo=None):
    a, b, b15 = summ(e, *s1), summ(e, *s2), summ(e, *s2, extra=0.5 * cost)
    print(f"{num} {label}")
    print(fmt("Stage 1", a))
    print(fmt("Stage 2", b))
    print(f"   costs x1.5 Stage 2 mean {b15.get('m', np.nan):+.2%}")
    pok = True
    if placebo is not None:
        pm = float(np.nanmean(placebo))
        pok = b.get("m") is not None and b["m"] - pm >= 0.003
        print(f"   placebo short Stage 2 mean {pm:+.2%}")
    if a.get("n", 0) >= 30 and not (a["m"] > 0):
        v = "KILL (Stage 1)"
    else:
        ok = (b.get("n", 0) >= 30 and b["m"] >= 0.003 and b["t"] >= 2 and b["ex3"] > 0 and b15["m"] > 0 and b["usd"] >= 1000 and pok)
        v = "PASS" if ok else "FAIL"
    if v == "PASS":
        v += " (forward log)" if b["t"] >= 2.5 else " (t < 2.5: not forward-logged)"
    print(f"   VERDICT {v}\n")


def main():
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    Ob, Hb, Lb, Cb, Vb = wide(bn)
    hl = WK.load_hl("uncharted_385_candles", "coin")
    Oh, Hh, Lh, Ch, Vh = wide(hl)
    bs1, bs2 = (T("2020-01-01"), T("2023-01-01")), (T("2023-01-01"), T("2026-11-01"))
    hs1, hs2 = (T("2023-01-01"), T("2025-01-01")), (T("2025-01-01"), T("2026-11-26"))
    print(f"Binance {Cb.shape[1]} symbols {Cb.index.min().date()}..{Cb.index.max().date()}; HL {Ch.shape[1]} coins {Ch.index.min().date()}..{Ch.index.max().date()}\n")
    verdict("#706", "Binance long: low <= 20d low x 0.98, close back above", signals(Ob, Hb, Lb, Cb, Vb, 1e6, "long", 0.98, 0.001), 0.001, bs1, bs2)
    verdict("#707", "HL long: same rule", signals(Oh, Hh, Lh, Ch, Vh, 5e5, "long", 0.98, 0.0009), 0.0009, hs1, hs2)
    e = signals(Ob, Hb, Lb, Cb, Vb, 1e6, "short", 1.02, 0.001)
    rng = np.random.default_rng(1)
    plac = []
    for _ in range(100):
        p = signals(Ob, Hb, Lb, Cb, Vb, 1e6, "short", 1.02, 0.001, rng=rng)
        plac.append(p[(p["day"] >= bs2[0]) & (p["day"] < bs2[1])]["ret"].mean())
    verdict("#708", "Binance short: high >= 20d high x 1.02, close back below", e, 0.001, bs1, bs2, placebo=plac)
    verdict("#709", "Binance long, deep: low <= 20d low x 0.95, close back above", signals(Ob, Hb, Lb, Cb, Vb, 1e6, "long", 0.95, 0.001), 0.001, bs1, bs2)


if __name__ == "__main__":
    main()
