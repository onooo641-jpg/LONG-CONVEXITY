"""Batch NF33 #674-#677: hourly wick bids on HL, Paradex and thin venues (docs/PREREG_BATCH_NF33_20261128.md).

    uv run python -m scripts.batch_nf33_20261128 | tee docs/jx_runs/batch_nf33_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_nf15_20261128 as B15
import scripts.batch_nf23_20261128 as N23

PUB = B15.PUB
THRU, MINVOL = 0.002, 20_000.0


def wick_fills(g, cost, exit_mode):
    """g: B15.prep() output (coin, ts, o, h, l, c, v_usd, r, sig, exit_c). Returns fills with ret, size, delayed ret."""
    out = []
    for coin, s in g.groupby("coin"):
        s = s.sort_values("ts").reset_index(drop=True)
        prevc = s["c"].ffill().shift()
        x = (4 * s["sig"]).clip(0.01, 0.10)
        bid = prevc * (1 - x)
        ok = (s["h"] > s["l"]) & (s["v_usd"] >= MINVOL) & bid.notna() & x.notna()
        hit = ok & (s["l"] <= bid * (1 - THRU))
        busy = -1
        for i in np.flatnonzero(hit.to_numpy()):
            if i <= busy:
                continue
            px = min(float(bid.iloc[i]), float(s["o"].iloc[i])) if pd.notna(s["o"].iloc[i]) else float(bid.iloc[i])
            if not px > 0:
                continue
            xc = float(s["c"].iloc[i]) if exit_mode == "A" else s["exit_c"].iloc[i]
            if not (pd.notna(xc) and xc > 0):
                continue
            # delayed check: enter at the next traded hour's close, exit 4h after that (traded hour, up to +8h)
            d = np.nan
            if i + 1 < len(s) and s["v_usd"].iloc[i + 1] > 0 and pd.notna(s["exit_c"].iloc[i + 1]) and s["c"].iloc[i + 1] > 0:
                d = float(s["exit_c"].iloc[i + 1]) / float(s["c"].iloc[i + 1]) - 1 - cost
            out.append({"ts": s["ts"].iloc[i], "coin": coin, "ret": xc / px - 1 - cost, "delayed": d,
                        "size": min(B15.CAP, B15.SHARE * float(s["v_usd"].iloc[i]))})
            busy = i + (0 if exit_mode == "A" else B15.HOLD)
    return pd.DataFrame(out)


def report(num, label, g, cost, stress, exit_mode):
    e = wick_fills(g, cost, exit_mode)
    print(f"{num} {label}")
    if e.empty:
        print("   no fills\n")
        return
    B15.COST = (stress - cost) / 0.5 if stress > cost else 0.0  # verdict's stress line subtracts 0.5 x COST
    lo = g["ts"].min()
    B15.verdict(e.assign(ret=e["ret"]), lo)
    s2 = e[e["ts"] >= B15.S2[0]].dropna(subset=["delayed"])
    t = s2["delayed"].mean() / (s2["delayed"].std(ddof=1) / np.sqrt(len(s2))) if len(s2) > 1 else np.nan
    print(f"   stale-print check, Stage 2 one hour later: n {len(s2)}, mean {s2['delayed'].mean():+.2%} (t {t:.2f})\n")


def main():
    hl = pd.read_parquet(PUB / "wickscale_hl_1h.parquet")
    hl = hl.assign(v_usd=hl["v"] * hl["c"])[["coin", "t", "o", "h", "l", "c", "v_usd"]]
    ghl = B15.prep(hl)
    print(f"HL hourly: {ghl['coin'].nunique()} coins, {ghl['ts'].min()}..{ghl['ts'].max()}")
    gpx = B15.prep(N23.hourly_raw("paradex"))
    print(f"Paradex hourly: {gpx['coin'].nunique()} markets")
    thin = []
    for v in ("backpack", "extended", "pacifica"):
        p = PUB / f"batchnf15_{v}_1h.parquet"
        if p.exists():
            d = pd.read_parquet(p)
            thin.append(d.assign(coin=v + ":" + d["coin"].astype(str)))
    gth = B15.prep(pd.concat(thin, ignore_index=True))
    print(f"thin venues hourly: {gth['coin'].nunique()} markets\n")
    report("#674", "HL hourly wick bids, exit same-hour close", ghl, 0.0006, 0.0009, "A")
    report("#675", "HL hourly wick bids, exit +4h", ghl, 0.0006, 0.0009, "B")
    report("#676", "Paradex hourly wick bids (zero fees), exit +4h", gpx, 0.0, 0.0007, "B")
    report("#677", "Backpack + Extended + Pacifica hourly wick bids, exit +4h", gth, 0.0007, 0.00105, "B")


if __name__ == "__main__":
    main()
