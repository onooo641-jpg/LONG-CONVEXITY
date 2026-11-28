"""Batch NF40 #724-#727: maker markouts on zero/low-fee perp venues (docs/PREREG_BATCH_NF40_20261128.md).

    uv run python -m scripts.batch_nf40_20261128 | tee docs/jx_runs/batch_nf40_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from scripts.batch_nf15_20261128 import PUB

FEES = {"paradex": (0.0, 0.0), "lighter": (0.0, 0.0), "extended": (0.0, 0.00025), "pacifica": (0.00015, 0.0004), "hl": (0.00015, 0.00045)}
TESTS = [("#724", "paradex"), ("#725", "lighter"), ("#726", "extended"), ("#727", "pacifica"), ("bench", "hl")]


def markouts(g, horizon_ms):
    g = g.sort_values(["t", "id"]).reset_index(drop=True)
    t, p = g["t"].to_numpy(), g["price"].to_numpy()
    buy = (g["taker_side"] == "BUY").to_numpy()
    out = np.full(len(g), np.nan)
    j = 0
    for i in range(len(g)):
        lo, hi = t[i], t[i] + horizon_ms
        j = max(j, i + 1)
        while j < len(g) and t[j] <= hi:
            j += 1
        # trades in (t_i, t_i + h] are indices i+1..j-1 (only those strictly after t_i)
        k0 = np.searchsorted(t, lo, side="right")
        if k0 >= j:
            continue
        seg_b, seg_s = buy[k0:j], ~buy[k0:j]
        pb = p[k0:j][seg_b][-1] if seg_b.any() else np.nan
        ps = p[k0:j][seg_s][-1] if seg_s.any() else np.nan
        mid = (pb + ps) / 2 if (pb == pb and ps == ps) else p[j - 1]
        s = 1.0 if buy[i] else -1.0
        out[i] = -s * (mid / p[i] - 1)
    return out


def main():
    tr = pd.read_parquet(PUB / "batchnf40_trades.parquet")
    vol = pd.read_parquet(PUB / "batchnf40_vol24h.parquet")
    tr = tr[(tr["price"] > 0) & (tr["size"] > 0) & (tr["t"] > 0)].copy()
    tr["t"] = np.where(tr["t"] < 1e11, tr["t"] * 1000, tr["t"]).astype("int64")  # seconds -> ms if needed
    tr["notional"] = tr["price"] * tr["size"]
    print("trades captured per venue:", tr.groupby("venue").size().to_dict(), "\n")
    for num, v in TESTS:
        g = tr[tr["venue"] == v]
        print(f"{num} {v}")
        if len(g) == 0:
            print("   no trades captured -> not testable\n")
            continue
        span_h = (g["t"].max() - g["t"].min()) / 3.6e6
        res = {}
        for h in (10_000, 60_000, 300_000):
            m = np.concatenate([markouts(x, h) for _, x in g.groupby("market")])
            gg = pd.concat([x.sort_values(["t", "id"]) for _, x in g.groupby("market")], ignore_index=True)
            gg["mo"] = m
            res[h] = gg
        g60 = res[60_000].dropna(subset=["mo"])
        mk, tk = FEES[v]
        w = g60["notional"]
        gross = float((g60["mo"] * w).sum() / w.sum())
        net = gross - mk - 0.5 * tk
        majors = g60["market"].astype(str).str.upper().str.contains(r"^(?:BTC|ETH)")
        def wm(x):
            return float((x["mo"] * x["notional"]).sum() / x["notional"].sum()) if len(x) else np.nan
        v24 = float(vol.loc[vol["venue"] == v, "vol24h"].sum())
        cap = net * 0.02 * v24 * 365
        r10, r300 = res[10_000].dropna(subset=["mo"]), res[300_000].dropna(subset=["mo"])
        print(f"   trades {len(g):,} over {span_h:.1f} h in {g['market'].nunique()} markets; with a 60 s markout {len(g60):,}")
        print(f"   maker markout (notional-weighted): 10 s {wm(r10) * 1e4:+.2f} bps | 60 s {gross * 1e4:+.2f} bps | 300 s {wm(r300) * 1e4:+.2f} bps")
        print(f"   60 s: BTC/ETH {wm(g60[majors]) * 1e4:+.2f} bps, other markets {wm(g60[~majors]) * 1e4:+.2f} bps")
        print(f"   net after fees (maker {mk * 1e4:.1f} bps + half of taker {tk * 1e4:.1f} bps): {net * 1e4:+.2f} bps; "
              f"24h volume in these markets ${v24:,.0f}; capacity at 2% share ${cap:,.0f}/yr")
        if num == "bench":
            print("   (benchmark only)\n")
            continue
        kill = len(g) < 2000 or not net > 0 or cap < 1000
        print(f"   VERDICT {'KILL (Stage 1)' if kill else 'SURVIVES Stage 1 (upper bound; Stage 2 forward log needed)'}\n")


def main_s2():
    """Stage 2 (addendum 1): per session, crypto markets only; pass needs non-BTC/ETH net >= +0.5 bps in all 3 sessions."""
    import sys as _s
    sys_path = _s.path
    from scripts.fetch_uncharted import NF40_NONCRYPTO
    tr = pd.read_parquet(PUB / "batchnf40s2_trades.parquet")
    vol = pd.read_parquet(PUB / "batchnf40s2_vol24h.parquet")
    base = lambda m: str(m).upper().split("-")[0].split("_")[0].split("/")[0]  # noqa: E731
    tr = tr[~tr["market"].map(base).isin(NF40_NONCRYPTO)]
    vol = vol[~vol["market"].map(base).isin(NF40_NONCRYPTO)]
    tr = tr[(tr["price"] > 0) & (tr["size"] > 0) & (tr["t"] > 0)].copy()
    tr["t"] = np.where(tr["t"] < 1e11, tr["t"] * 1000, tr["t"]).astype("int64")
    tr["notional"] = tr["price"] * tr["size"]
    sessions = sorted(tr["session"].unique())
    print(f"Stage 2 sessions: {sessions} (verdict needs 3)\n")
    for num, v in TESTS[:4]:
        print(f"{num} {v}")
        oks = []
        for ss in sessions:
            g = tr[(tr["venue"] == v) & (tr["session"] == ss)]
            if g.empty:
                print(f"   {ss}: no trades"); oks.append(False); continue
            m = np.concatenate([markouts(x, 60_000) for _, x in g.groupby("market")])
            gg = pd.concat([x.sort_values(["t", "id"]) for _, x in g.groupby("market")], ignore_index=True).assign(mo=m).dropna(subset=["mo"])
            maj = gg["market"].astype(str).str.upper().str.contains(r"^(?:BTC|ETH)")
            oth = gg[~maj]
            mk, tk = FEES[v]
            w = lambda x: float((x["mo"] * x["notional"]).sum() / x["notional"].sum()) if len(x) else np.nan  # noqa: E731
            net_o = w(oth) - mk - 0.5 * tk
            vv = vol[(vol["venue"] == v) & (vol["session"] == ss)]
            v_oth = float(vv.loc[~vv["market"].astype(str).str.upper().str.match(r"^(?:BTC|ETH)"), "vol24h"].sum())
            cap = net_o * 0.005 * v_oth * 365
            ok = len(oth) >= 1000 and net_o >= 0.00005 and cap >= 1000
            oks.append(ok)
            print(f"   {ss}: trades {len(gg):,} ({len(oth):,} non-BTC/ETH) | 60 s markout all {w(gg) * 1e4:+.2f} bps, BTC/ETH {w(gg[maj]) * 1e4:+.2f}, "
                  f"other {w(oth) * 1e4:+.2f} | other net {net_o * 1e4:+.2f} bps | capacity 0.5% share ${cap:,.0f}/yr -> {'ok' if ok else 'fails'}")
        if len(sessions) < 3:
            print("   (interim: fewer than 3 sessions)\n")
        else:
            print(f"   VERDICT {'PASS (forward bot test next; still not money)' if all(oks) else 'FAIL'}\n")


if __name__ == "__main__":
    import sys
    main_s2() if "--s2" in sys.argv else main()
