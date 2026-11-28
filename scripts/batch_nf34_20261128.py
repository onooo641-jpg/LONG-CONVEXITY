"""Batch NF34 #682-#685: new perp listings, first 72 hours, hourly (docs/PREREG_BATCH_NF34_20261128.md).

    uv run python -m scripts.batch_nf34_20261128 | tee docs/jx_runs/batch_nf34_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_nf15_20261128 as B15

PUB = B15.PUB
T = lambda s: pd.Timestamp(s, tz="UTC")  # noqa: E731


def new_listing_trades(g, first_after, mode, cost):
    out = []
    for coin, s in g.groupby("coin"):
        s = s.sort_values("ts").reset_index(drop=True)
        if s["ts"].iloc[0] < first_after:
            continue
        end = s["ts"].iloc[0] + pd.Timedelta(hours=72)
        prevc = s["c"].ffill().shift()
        busy = -1
        for i in range(1, len(s)):
            if s["ts"].iloc[i] >= end:
                break
            if i <= busy or not (s["h"].iloc[i] > s["l"].iloc[i] and s["v_usd"].iloc[i] >= B15.MINVOL):
                continue
            if mode in ("bid4h", "bidA"):
                bid = prevc.iloc[i] * 0.92
                if not (pd.notna(bid) and s["l"].iloc[i] <= bid * (1 - 0.002)):
                    continue
                px = min(bid, s["o"].iloc[i]) if pd.notna(s["o"].iloc[i]) else bid
                xc = s["c"].iloc[i] if mode == "bidA" else s["exit_c"].iloc[i]
                dl = np.nan
            else:  # dump: hour return <= -10%, buy at close
                r = s["c"].iloc[i] / prevc.iloc[i] - 1 if prevc.iloc[i] > 0 else np.nan
                if not (pd.notna(r) and r <= -0.10):
                    continue
                px, xc = s["c"].iloc[i], s["exit_c"].iloc[i]
                dl = np.nan
                if i + 1 < len(s) and s["v_usd"].iloc[i + 1] > 0 and pd.notna(s["exit_c"].iloc[i + 1]) and s["c"].iloc[i + 1] > 0:
                    dl = s["exit_c"].iloc[i + 1] / s["c"].iloc[i + 1] - 1 - cost
            if not (pd.notna(xc) and xc > 0 and px > 0):
                continue
            out.append({"ts": s["ts"].iloc[i], "listed": s["ts"].iloc[0], "coin": coin, "ret": xc / px - 1 - cost, "d": dl,
                        "size": min(B15.CAP, B15.SHARE * s["v_usd"].iloc[i])})
            busy = i + (0 if mode == "bidA" else B15.HOLD)
    return pd.DataFrame(out)


def stats(e):
    if len(e) < 2:
        return dict(n=len(e))
    r = e["ret"]
    srt = (e["size"] * r).sort_values()
    return dict(n=len(e), m=r.mean(), t=r.mean() / (r.std(ddof=1) / np.sqrt(len(r))), win=(r > 0).mean(),
                ex3=srt.iloc[:-3].sum() if len(srt) > 3 else np.nan, coins=e["coin"].nunique())


def fmt(lab, s):
    if not s.get("m") is not None and s.get("n", 0) < 2:
        return f"   {lab}: n {s.get('n', 0)}"
    return f"   {lab}: fills {s['n']} on {s['coins']} listings | mean {s['m']:+.2%} (t {s['t']:.2f}, win {s['win']:.0%}) | sum without 3 best ${s['ex3']:,.0f}"


def report(num, label, e, stress, split, delayed=False):
    print(f"{num} {label}")
    if e.empty:
        print("   no fills\n")
        return
    if split is None:
        a, b = dict(n=0), stats(e)
        print(fmt("all (2026)", b))
    else:
        a, b = stats(e[e["listed"] < split]), stats(e[e["listed"] >= split])
        print(fmt("Stage 1 (listed 2020-2021)", a))
        print(fmt("Stage 2 (listed 2022-01..2023-05)", b))
    s2 = e[e["listed"] >= split] if split is not None else e
    print(f"   stress Stage 2 mean {(s2['ret'] - stress).mean():+.2%}")
    dok = True
    if delayed:
        dd = s2.dropna(subset=["d"])
        dok = bool(len(dd) and dd["d"].mean() > 0)
        print(f"   one-hour-delayed entry Stage 2: n {len(dd)}, mean {dd['d'].mean():+.2%}")
    if a.get("n", 0) >= 30 and not (a["m"] > 0):
        v = "KILL (Stage 1)"
    elif b.get("n", 0) < 30:
        v = "FAIL (too few)"
    else:
        ok = b["m"] >= 0.003 and b["t"] >= 2 and b["ex3"] > 0 and (s2["ret"] - stress).mean() > 0 and dok
        v = "PASS" if ok else "FAIL"
    if v == "PASS":
        v += " (forward log)" if b["t"] >= 2.5 else " (t < 2.5: not forward-logged)"
    print(f"   VERDICT {v}\n")


def main():
    bn = pd.read_parquet(PUB / "batchd3_binance_1h.parquet")
    gb = B15.prep(bn.assign(t=bn["t"].astype("int64")))
    hl = pd.read_parquet(PUB / "wickscale_hl_1h.parquet")
    gh = B15.prep(hl.assign(v_usd=hl["v"] * hl["c"])[["coin", "t", "o", "h", "l", "c", "v_usd"]])
    print(f"Binance hourly {gb['coin'].nunique()} symbols; HL hourly {gh['coin'].nunique()} coins\n")
    split = T("2022-01-01")
    report("#682", "Binance new listings, first 72h: bid at prev-hour close x 0.92, exit +4h",
           new_listing_trades(gb, T("2020-01-08"), "bid4h", 0.0007), 0.00035, split)
    report("#683", "Binance new listings, first 72h: same bid, exit same-hour close",
           new_listing_trades(gb, T("2020-01-08"), "bidA", 0.0007), 0.00035, split)
    report("#684", "HL new perps (2026), first 72h: #682 rule",
           new_listing_trades(gh, T("2026-04-26"), "bid4h", 0.0006), 0.0003, None)
    report("#685", "Binance new listings, first 72h: hour <= -10% -> buy close, exit +4h",
           new_listing_trades(gb, T("2020-01-08"), "dump", 0.0010), 0.0005, split, delayed=True)


if __name__ == "__main__":
    main()
