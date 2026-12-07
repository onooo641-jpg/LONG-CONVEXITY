"""FILLBAR-B via Databento: real NQ futures trades for the ambiguous fill minutes (data/public/fillbar_b_minutes.csv).

    quote     free: Databento's quoted cost for each schema over the 786 fill minutes (no download)
    download  only within --max-cost-usd (spending needs Jx's approval); settles each trade from NQ's own trades and
              writes ONLY the verdicts (data/public/fillbar_b_verdicts_nq.csv). Raw CME data is licensed and is never
              committed.

Run by .github/workflows/databento_fillbar.yml (DATABENTO_API_KEY repository secret).
"""
import argparse
import os
import sys
from pathlib import Path

import pandas as pd

OUT = Path("data/public")
DATASET, SYMBOL, STYPE_IN = "GLBX.MDP3", "NQ.v.0", "continuous"
TICK = 0.25
COLS = ["model", "i", "verdict", "why", "n_trades", "minute"]


def minutes():
    m = pd.read_csv(OUT / "fillbar_b_minutes.csv", parse_dates=["minute"])
    m["minute"] = pd.to_datetime(m["minute"], utc=True)
    return m


def verdict(r, tr):
    """TAF if a trade at/through the entry (one tick through: strict) comes before a trade one tick through the target."""
    d, px = int(r.direction), tr["price"].to_numpy()
    if d > 0:
        fill, tgt = (px <= r.entry - TICK).nonzero()[0], (px >= r.target + TICK).nonzero()[0]
    else:
        fill, tgt = (px >= r.entry + TICK).nonzero()[0], (px <= r.target - TICK).nonzero()[0]
    if not len(tr):
        return "UNRESOLVED", "no trades"
    if not len(fill) or not len(tgt):
        return "UNRESOLVED", "level not reached"
    return ("TAF" if (tgt > fill[0]).any() else "FAT"), ""


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=("quote", "download"))
    ap.add_argument("--max-cost-usd", type=float, default=0.0)
    a = ap.parse_args(argv)
    import databento as db
    client = db.Historical(os.environ["DATABENTO_API_KEY"])
    m = minutes()
    mins = sorted(m.minute.unique())
    print(f"FILLBAR-B Databento: {len(m)} ambiguous trades, {len(mins)} distinct fill minutes")
    costs = {}
    for schema in (("trades", "ohlcv-1s") if a.mode == "quote" else ("trades",)):
        c = 0.0
        for t in mins:
            c += client.metadata.get_cost(dataset=DATASET, symbols=[SYMBOL], stype_in=STYPE_IN, schema=schema,
                                          start=pd.Timestamp(t).isoformat(),
                                          end=(pd.Timestamp(t) + pd.Timedelta(minutes=1)).isoformat())
        costs[schema] = c
        print(f"  quote {schema:<9}: ${c:,.4f} for all {len(mins)} minutes")
    if a.mode == "quote":
        return 0
    if costs["trades"] > a.max_cost_usd:
        print(f"ABORT: trades quote ${costs['trades']:.4f} > cap ${a.max_cost_usd:.2f}; nothing downloaded")
        return 1
    part = OUT / "fillbar_b_verdicts_nq_partial.csv"     # resume: minutes already settled are not bought again
    rows = [tuple(x) for x in pd.read_csv(part).itertuples(index=False)] if part.exists() else []
    done_min = set(pd.read_csv(part)["minute"]) if part.exists() else set()
    print(f"  resume: {len(done_min)} minutes already settled")
    for n, t in enumerate(mins):
        if pd.Timestamp(t).isoformat() in done_min:
            continue
        tr = client.timeseries.get_range(dataset=DATASET, symbols=[SYMBOL], stype_in=STYPE_IN, schema="trades",
                                         start=pd.Timestamp(t).isoformat(),
                                         end=(pd.Timestamp(t) + pd.Timedelta(minutes=1)).isoformat()).to_df()
        tr = tr.sort_values("ts_event") if len(tr) else tr
        for _, r in m[m.minute == t].iterrows():
            v, why = verdict(r, tr)
            rows.append((r.model, r.i, v, why, len(tr), pd.Timestamp(t).isoformat()))
        if n % 25 == 0:
            pd.DataFrame(rows, columns=COLS).to_csv(part, index=False)
            print(f"  {n}/{len(mins)} minutes", flush=True)
    out = pd.DataFrame(rows, columns=COLS)
    out.to_csv(part, index=False)
    out.to_csv(OUT / "fillbar_b_verdicts_nq.csv", index=False)
    for k, g in out.groupby("model"):
        rs = g[g.verdict != "UNRESOLVED"]
        print(f"  {k}: {len(g)} trades, resolved {len(rs)}, TAF {int((rs.verdict == 'TAF').sum())} "
              f"({(rs.verdict == 'TAF').mean():.0%})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
