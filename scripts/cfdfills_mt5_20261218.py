"""CFDFILLS Part 2 (docs/PREREG_CFDFILLS_20261218.md): the EA in MT5's Strategy Tester vs the Python bar replay.

  --csv OUTDIR        from data/cache/duka1m/USATECHIDXUSD_1m.parquet (BID), write 1m bars in broker server time
                      (UTC+2, +3 on summer time) on the US DST calendar (us100dk_us_m1.csv) and the EU calendar
                      (us100dk_eu_m1.csv), spread 0, 2023-10-01 .. 2026-10-31; and ref_trades.csv = Python OD575 plain
                      trades on the same bars (forward-log code = backtest legs)
  --compare REF JOURNAL_US JOURNAL_EU   per New York day: trade or not, side, S, exit kind
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ict import data as D  # noqa: E402
import scripts.forward_cfd as FC  # noqa: E402

US100 = "data/cache/duka1m/USATECHIDXUSD_1m.parquet"
T0, T1 = "2024-01-01", "2026-10-31"


def nth_sun(y, m, n):
    d = pd.Timestamp(year=y, month=m, day=1, tz="UTC")
    return d + pd.Timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1))


def dst(ts: pd.Series, rule: str) -> np.ndarray:
    out = np.zeros(len(ts), bool)
    for y in ts.dt.year.unique():
        if rule == "us":
            s, e = nth_sun(y, 3, 2) + pd.Timedelta(hours=7), nth_sun(y, 11, 1) + pd.Timedelta(hours=6)
        else:
            s, e = nth_sun(y, 4, 1) - pd.Timedelta(days=7, hours=-1), nth_sun(y, 11, 1) - pd.Timedelta(days=7, hours=-1)
        out |= ((ts >= s) & (ts < e)).to_numpy()
    return out


def make_csv(outdir: str) -> None:
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    b = pd.read_parquet(US100)
    b["ts"] = pd.to_datetime(b["ts"], utc=True)
    b = b[(b.ts >= "2023-10-01") & (b.ts < "2026-11-01")].sort_values("ts").reset_index(drop=True)
    for rule in ("us", "eu"):
        srv = b.ts + pd.to_timedelta(np.where(dst(b.ts, rule), 3, 2), unit="h")
        f = pd.DataFrame({"t": srv.dt.strftime("%Y.%m.%d %H:%M"), "o": b.open.round(2), "h": b.high.round(2),
                          "l": b.low.round(2), "c": b.close.round(2), "s": 0})
        f.to_csv(out / f"us100dk_{rule}_m1.csv", index=False, header=False)
        print(f"{rule}: {len(f)} bars {f.t.iloc[0]} .. {f.t.iloc[-1]}")
    bt = D.add_time_columns(b.copy())
    M = FC.prior_median(FC.rth_ranges(bt))
    st, arrs = FC.od_setups(bt)
    rows = []
    for s in st.get(("OD", 575), []):
        day = pd.Timestamp(s["day"])
        if not (pd.Timestamp(T0) <= day <= pd.Timestamp(T1)):
            continue
        m = M.get(day, np.nan)
        if not np.isfinite(m) or m <= 0:
            continue
        S = FC.F * m
        g = FC.leg(arrs, s["e"], s["last"], s["px"], s["drive"], S, FC.K, False)
        rows.append(dict(date=str(day.date()), d=s["drive"], S=round(S, 4), kind=g["kind"], R=round(g["pts"] / S, 4)))
    pd.DataFrame(rows).to_csv(out / "ref_trades.csv", index=False)
    print(f"ref trades {len(rows)}")


def journal(path: str) -> pd.DataFrame:
    rows = []
    for ln in Path(path).read_text(encoding="latin-1").splitlines()[1:]:
        f = ln.split(",")
        if len(f) >= 4:
            rows.append(f + [""] * (14 - len(f)))
    j = pd.DataFrame(rows).iloc[:, :14]
    j.columns = ["utc", "ny", "program", "event", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]
    j["day"] = j.ny.str[:10].str.replace(".", "-", regex=False)
    out = {}
    for r in j.itertuples():
        if r.event == "signal":
            out[r.day] = dict(date=r.day, ea_d=int(r.d), ea_S=float(r.f), ea_entry_ny=r.ny[11:16], ea_kind=None)
        elif r.event == "skip" and r.day not in out:
            out[r.day] = dict(date=r.day, ea_d=0, ea_S=np.nan, ea_entry_ny=r.ny[11:16], ea_kind="skip:" + r.a)
        elif r.event == "exit" and r.day in out and out[r.day]["ea_kind"] is None:
            out[r.day]["ea_kind"] = {"stop": "stop", "target": "target"}.get(r.a, "close")
    return pd.DataFrame(list(out.values()))


def compare(ref: str, jus: str, jeu: str) -> None:
    rf = pd.read_csv(ref)
    for name, jp in (("US-DST server clock (US100DK, InpServerUsDst=true)", jus),
                     ("EU-DST server clock (US100EU, InpServerEuDst=true)", jeu)):
        print(f"\n== {name}")
        if not Path(jp).exists():
            print("  no journal")
            continue
        ea = journal(jp)
        ea = ea[(ea.date >= T0) & (ea.date <= T1)]
        m = rf.merge(ea, on="date", how="outer", indicator=True)
        both = m[m._merge == "both"]
        side = (both.d == both.ea_d)
        kind = side & (both.kind == both.ea_kind)
        sdiff = (both.ea_S / both.S - 1).abs()
        n = len(m)
        print(f"  days: python {len(rf)}, EA {len(ea)}, both {len(both)}, python only {int((m._merge == 'left_only').sum())},"
              f" EA only {int((m._merge == 'right_only').sum())}")
        print(f"  same side {side.mean():.2%} of shared days; same side and exit kind {kind.mean():.2%};"
              f" all-days match {kind.sum() / n:.2%}")
        print(f"  stop size S: median |EA/python - 1| {sdiff.median():.4%}, max {sdiff.max():.4%}")
        print(f"  EA entry times (NY): {both.ea_entry_ny.value_counts().head(4).to_dict()}")
        dd = pd.to_datetime(m.date)
        near = np.zeros(len(m), bool)
        for y in dd.dt.year.unique():
            for c in (nth_sun(y, 3, 2), nth_sun(y, 11, 1), nth_sun(y, 4, 1) - pd.Timedelta(days=7),
                      nth_sun(y, 11, 1) - pd.Timedelta(days=7)):
                c = c.tz_localize(None)
                near |= ((dd >= c - pd.Timedelta(days=14)) & (dd <= c + pd.Timedelta(days=14))).to_numpy()
        mn = m[near]
        okn = ((mn._merge == "both") & (mn.d == mn.ea_d) & (mn.kind == mn.ea_kind)).sum()
        print(f"  DST-change weeks (+-14 days of each US and EU change): {okn}/{len(mn)} match ({okn / max(len(mn), 1):.2%})")
        bad = m[~((m._merge == "both") & (m.d == m.ea_d) & (m.kind == m.ea_kind))]
        print(f"  mismatches ({len(bad)}):")
        for r in bad.head(40).itertuples():
            print(f"    {r.date} python d={r.d} {r.kind} S={r.S} | EA d={r.ea_d} {r.ea_kind} S={r.ea_S} at {r.ea_entry_ny}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--csv":
        make_csv(a[1])
    elif a[0] == "--compare":
        compare(a[1], a[2], a[3])
