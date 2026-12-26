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
    ny = b.ts.dt.tz_convert("America/New_York")                 # early-close test file (Addendum E)
    rth = ny[(ny.dt.hour * 60 + ny.dt.minute >= 570) & (ny.dt.hour * 60 + ny.dt.minute <= 955) & (ny.dt.weekday < 5)]
    last = rth.groupby(rth.dt.date).max()
    early = last[(last.dt.hour * 60 + last.dt.minute) < 950]
    lines = [(t + pd.Timedelta(minutes=1)).strftime("%Y.%m.%d %H:%M") for t in early]
    (out / "early_close_test.csv").write_text("\n".join(lines) + "\n")
    print(f"early-close test days {len(lines)}: {lines[:3]} ...")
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
        h, lw = arrs[0], arrs[1]                       # best price before the exit; the stop's own bar is not counted
        a, z = s["e"] + 1, g["x"] + (g["kind"] != "stop")
        best = 0.0 if z <= a else float((h[a:z].max() - s["px"]) if s["drive"] > 0 else (s["px"] - lw[a:z].min()))
        rows.append(dict(date=str(day.date()), d=s["drive"], S=round(S, 4), kind=g["kind"], R=round(g["pts"] / S, 4),
                         px=round(float(s["px"]), 4), pts=round(float(g["pts"]), 4), best=round(best, 4)))
    m6 = b.assign(day=ny.dt.date.astype(str), m=ny.dt.hour * 60 + ny.dt.minute)       # v1.32: cleanness of 09:30-09:36
    m6 = m6[(m6.m >= 570) & (m6.m <= 575)].groupby("day").agg(o=("open", "first"), c=("close", "last"), h=("high", "max"), l=("low", "min"))
    eff = ((m6.c - m6.o).abs() / (m6.h - m6.l)).to_dict()
    for r in rows:
        r["clean"] = round(float(eff.get(r["date"], np.nan)), 5)
    pd.DataFrame(rows).to_csv(out / "ref_trades.csv", index=False)
    rows2 = []                                          # OD590 with the first-minute hold (H2)
    for s in st.get(("OD", 590), []):
        day = pd.Timestamp(s["day"])
        if not (pd.Timestamp(T0) <= day <= pd.Timestamp(T1)):
            continue
        m = M.get(day, np.nan)
        if not np.isfinite(m) or m <= 0:
            continue
        S = FC.F * m
        g = FC.leg(arrs, s["e"], s["last"], s["px"], s["drive"], S, FC.K, True)
        kind = "close" if g["kind"] == "min1" else g["kind"]   # the EA closes a hold-end exit itself ("flat/other")
        rows2.append(dict(date=str(day.date()), d=s["drive"], S=round(S, 4), kind=kind, R=round(g["pts"] / S, 4),
                          px=round(float(s["px"]), 4), raw=g["kind"]))
    pd.DataFrame(rows2).to_csv(out / "ref_trades_h2.csv", index=False)
    print(f"ref trades h2 {len(rows2)}")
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


def journal2(path: str) -> pd.DataFrame:
    """Harness journal: per NY day the signal (side, S, lots), entry price, exit kind and price."""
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
            out[r.day] = dict(date=r.day, ea_d=int(r.d), ea_S=float(r.f), ea_lots=float(r.g), ea_entry_ny=r.ny[11:16],
                              ea_px=np.nan, ea_kind=None, ea_xpx=np.nan)
        elif r.event == "skip" and r.day not in out:
            out[r.day] = dict(date=r.day, ea_d=0, ea_S=np.nan, ea_lots=np.nan, ea_entry_ny=r.ny[11:16], ea_px=np.nan,
                              ea_kind="skip:" + r.a, ea_xpx=np.nan)
        elif r.event == "entry" and r.day in out and r.a == "ok":
            out[r.day]["ea_px"] = float(r.c)
        elif r.event == "exit" and r.day in out and out[r.day]["ea_kind"] is None:
            out[r.day]["ea_kind"] = {"stop": "stop", "target": "target"}.get(r.a, "close")
            out[r.day]["ea_xpx"] = float(r.b)
    return pd.DataFrame(list(out.values()))


def compare2(ref: str, jus: str, jeu: str, refh2: str = "", jh2: str = "") -> None:
    """Addendum D criteria: day/side/kind >= 98% (all days and DST weeks); S, entry px, lots, exit R."""
    runs = [("US-DST server clock (InpServerUsDst=true)", ref, jus), ("EU-DST server clock (InpServerEuDst=true)", ref, jeu)]
    if jh2:
        runs.append(("First-minute hold: OD 09:50, InpMinHoldSec=60, US-DST clock", refh2, jh2))
    for name, rpath, jp in runs:
        rf = pd.read_csv(rpath)
        print(f"\n== {name}")
        if not Path(jp).exists():
            print("  no journal")
            continue
        ea = journal2(jp)
        ea = ea[(ea.date >= T0) & (ea.date <= T1)]
        m = rf.merge(ea, on="date", how="outer", indicator=True)
        both = m[m._merge == "both"].copy()
        ok = (m._merge == "both") & (m.d == m.ea_d) & (m.kind == m.ea_kind)
        n = len(m)
        print(f"  days: python {len(rf)}, EA {len(ea)}, both {len(both)}, python only {int((m._merge == 'left_only').sum())},"
              f" EA only {int((m._merge == 'right_only').sum())}")
        print(f"  same trade, side and exit kind: {ok.sum()}/{n} = {ok.sum() / n:.2%}  (bar: 98%)")
        dd = pd.to_datetime(m.date)
        near = np.zeros(len(m), bool)
        for y in dd.dt.year.unique():
            for c in (nth_sun(y, 3, 2), nth_sun(y, 11, 1), nth_sun(y, 4, 1) - pd.Timedelta(days=7),
                      nth_sun(y, 11, 1) - pd.Timedelta(days=7)):
                c = c.tz_localize(None)
                near |= ((dd >= c - pd.Timedelta(days=14)) & (dd <= c + pd.Timedelta(days=14))).to_numpy()
        print(f"  DST-change weeks: {ok[near].sum()}/{near.sum()} = {ok[near].sum() / max(near.sum(), 1):.2%}  (bar: 98%)")
        t = both[(both.d == both.ea_d) & both.ea_px.notna()].copy()
        sd = (t.ea_S / t.S - 1).abs()
        print(f"  stop S: median |EA/py - 1| {sd.median():.5%} (bar < 0.1%), max {sd.max():.4%}")
        pxd = (t.ea_px - t.px).abs()
        print(f"  entry price: |EA - py| <= 0.01 on {(pxd <= 0.01).mean():.2%} of {len(t)} trades; max {pxd.max():.4f}")
        want = np.floor(1000.0 / t.ea_S / 0.01 + 1e-9) * 0.01
        lok = (t.ea_lots - want).abs() < 0.005
        print(f"  lots = floor(1000/S/0.01)x0.01: {lok.mean():.2%} (bar 98%); median lots {t.ea_lots.median():.2f}")
        t["ea_R"] = (t.ea_xpx - t.ea_px) * t.d / t.ea_S
        rd = (t.ea_R - t.R).abs()
        print(f"  exit R: |EA - py| <= 0.01 on {(rd <= 0.01).mean():.2%} (bar 98%); sum R EA {t.ea_R.sum():.2f} vs py {t.R.sum():.2f}")
        bad = m[~ok]
        print(f"  day mismatches ({len(bad)}):")
        for r in bad.head(40).itertuples():
            print(f"    {r.date} python d={r.d} {r.kind} S={r.S} | EA d={r.ea_d} {r.ea_kind} S={r.ea_S} at {r.ea_entry_ny}")
        badr = t[rd > 0.01]
        print(f"  exit-R mismatches ({len(badr)}):")
        for r in badr.head(20).itertuples():
            print(f"    {r.date} d={r.d} py {r.kind} R={r.R:.3f} | EA {r.ea_kind} R={r.ea_R:.3f} px {r.px}/{r.ea_px}")


def comparepass(ref: str, jp: str) -> None:
    """CFDBIG: the EA closing at the challenge target vs a separate Python account, day by day (Finotive: 10%, 3 days, 2%, 10x, -7.5%)."""
    print("\n== Challenge that closes at the target (InpPassPct 10, 3 profitable days, risk 2%, 10x)")
    if not Path(jp).exists():
        print("  no journal")
        return
    rf, ea = pd.read_csv(ref), journal2(jp).set_index("date")
    size, bal, good, sat, n, bad, locks, passes, losses = 1e5, 1e5, 0, False, 0, [], 0, 0, 0
    # the EA also trades the bars before T0: start from its first clean account after T0
    txt = Path(jp).read_text(encoding="latin-1").splitlines()
    exits = {ln.split(",")[1][:10].replace(".", "-"): float(ln.split(",")[6]) for ln in txt[1:] if ln.split(",")[3] == "exit"}
    passed = {ln.split(",")[1][:10].replace(".", "-") for ln in txt[1:] if ln.split(",")[3] == "skip" and ln.split(",")[4].startswith("challenge target")}
    on = False
    for r in rf.itertuples():
        e = ea.loc[r.date] if r.date in ea.index else None
        if not on:                                              # the day the EA sits out after a pass: the next day is a new account
            on = r.date in passed
            continue
        if r.date in passed:
            n += 1
            if not sat:
                bad.append((r.date, f"EA passed, python balance {bal:,.2f}, {good} days"))
            bal, good, sat = size, 0, False
            continue
        sat = False                                             # it can also sit out on a day without a trade
        lots = np.floor(min(np.floor(.02 * size / r.S / .01) * .01, np.floor(10 * size / r.px / .01) * .01) / .01 + 1e-6) * .01
        need = size * 1.1005 - bal
        if good < 3 or need <= 0:
            need = max(need, 550.0)
        dist = round(need / lots, 2)
        lock = dist < 8 * r.S and r.best >= dist
        pnl = lots * (dist if lock else r.pts)
        n += 1
        bal += pnl
        locks += lock
        good += pnl >= 500.0
        got = exits.get(r.date, np.nan)
        if not abs(got - pnl) <= max(3.0, .002 * abs(pnl)):
            bad.append((r.date, f"python {pnl:,.2f} EA {got:,.2f} lock {lock}"))
        if bal <= size * .925:
            bal, good, losses = size, 0, losses + 1
        elif bal >= size * 1.1 - .005 and good >= 3:
            bal, good, sat, passes = size, 0, True, passes + 1
    print(f"  days compared {n}, same result {n - len(bad)} = {(n - len(bad)) / max(n, 1):.2%} (bar 98%); target closes {locks}, passes {passes}, losses {losses}")
    for x in bad[:25]:
        print("   ", *x)


def comparepause(jp: str) -> None:
    """v1.30: the EA must not trade while its closed profit is at least 3%, and must trade again once it is paid (balance reset by the harness)."""
    print("\n== Funded account that pauses at +3% until the payout (InpPausePct 3)")
    if not Path(jp).exists():
        print("  no journal")
        return
    size, bal, waiting, trades, pauses, paid, bad = 1e5, 1e5, False, 0, 0, 0, []
    for ln in Path(jp).read_text(encoding="latin-1").splitlines()[1:]:
        f = ln.split(",")
        if len(f) > 4 and f[3] == "skip" and f[4].startswith("payout secured"):
            pauses += 1
            waiting = True
            if bal < size * 1.03 - .01:
                bad.append(f"{f[1]} paused at {bal:,.2f}")
        elif len(f) > 4 and f[3] == "entry" and f[4] == "ok":
            if waiting:                                         # paid in between
                bal, waiting, paid = size, False, paid + 1
            if bal >= size * 1.03:
                bad.append(f"{f[1]} traded at {bal:,.2f}")
            trades += 1
        elif len(f) > 6 and f[3] == "exit":
            bal += float(f[6])
            if bal <= size * .88:
                bal = size
    print(f"  trades {trades}, days paused {pauses}, payouts {paid}, mistakes {len(bad)} (bar 0)")
    for x in bad[:20]:
        print("   ", x)


def comparewait(ref: str, jus: str, jp: str) -> None:
    """v1.31: identical to the plain run, except that a target reached 09:39-09:50 / 09:54-10:05 is taken in the first minute after the window (or later)."""
    print("\n== Funded account that waits out the news windows (InpNewsWait)")
    if not Path(jp).exists():
        print("  no journal")
        return

    def days(p):
        o = {}
        for ln in Path(p).read_text(encoding="latin-1").splitlines()[1:]:
            f = ln.split(",")
            if len(f) > 6 and f[3] in ("entry", "exit"):
                o.setdefault(f[1][:10], {})[f[3]] = (f[1][11:16], f[4], f[5], f[6])
        return {d: x for d, x in o.items() if "exit" in x}
    a, b, bad, n, moved, gain = days(jus), days(jp), [], 0, 0, 0.
    win = lambda t: "09:39" <= t <= "09:50" or "09:54" <= t <= "10:05"
    for d in sorted(set(a) | set(b)):
        n += 1
        if d not in a or d not in b:
            bad.append((d, "missing in one run"))
            continue
        (ta, wa, pa, ra), (tb, wb, pb, rb) = a[d]["exit"], b[d]["exit"]
        if wb == "target" and win(tb):
            bad.append((d, f"target taken inside a window at {tb}"))
        elif wa == "target" and win(ta):
            moved += 1
            gain += float(rb) - float(ra)
            print(f"    {d}: target {ta} {float(ra):,.0f} -> {wb} {tb} {float(rb):,.0f}")
            if tb != ("09:51" if ta <= "09:50" else "10:06") and wb != "stop":    # reached inside the window: closed in the first minute after it
                bad.append((d, f"left at {tb}"))
        elif abs(float(ra) - float(rb)) > .02 or ta != tb:
            bad.append((d, f"{wa} {ta} {ra} against {wb} {tb} {rb}"))
    print(f"  days {n}, targets moved out of a window {moved} (together {gain:+,.0f} $ on 100K at 1%), mistakes {len(bad)} (bar 0)")
    for x in bad[:25]:
        print("   ", *x)


def compareclean(ref: str, jus: str, jp: str) -> None:
    """v1.32: trades exactly the days with cleanness >= 0.5, each like the plain run; and US100 against the futures label the backtest used."""
    print("\n== Funded account that skips messy opening moves (InpMinClean 0.5)")
    if not Path(jp).exists():
        print("  no journal")
        return
    rf = pd.read_csv(ref).set_index("date")

    def days(p):
        o = {}
        for ln in Path(p).read_text(encoding="latin-1").splitlines()[1:]:
            f = ln.split(",")
            if len(f) > 4 and f[3] in ("clean", "exit"):
                o.setdefault(f[1][:10].replace(".", "-"), {})[f[3]] = f[4:]
        return o
    a, b, bad, n, off = days(jus), days(jp), [], 0, []
    for d in rf.index:
        if d not in a or "exit" not in a[d]:
            continue
        n += 1
        c, got = rf.clean[d], b.get(d, {})
        if "clean" not in got:
            bad.append((d, "no cleanness in the journal"))
            continue
        e = float(got["clean"][0])
        off.append(abs(e - c))
        if abs(e - c) > .002:
            bad.append((d, f"cleanness {e} against {c}"))
        if ("exit" in got) != (e >= .5):
            bad.append((d, f"traded {'exit' in got} at {e}"))
        elif "exit" in got and got["exit"][:3] != a[d]["exit"][:3]:
            bad.append((d, f"exit {got['exit'][:3]} against {a[d]['exit'][:3]}"))
    print(f"  days {n}, traded {sum('exit' in b.get(d, {}) for d in rf.index)}, largest difference in cleanness {max(off, default=0):.4f}, mistakes {len(bad)} (bar 0)")
    for x in bad[:20]:
        print("   ", *x)
    fu = pd.read_csv("data/public/cfdagree_clean.csv").set_index("day").clean
    x = rf.join(fu.rename("fut"), how="inner").dropna(subset=["clean", "fut"])
    same = (x.clean >= .5) == (x.fut >= .5)
    g = lambda m: f"{x.R[m].mean():+.3f} ({m.sum()})"
    print(f"  US100 against futures: {len(x)} days, same label {same.mean():.1%} (bar 85%), median difference {(x.clean - x.fut).abs().median():.3f}")
    print(f"  stops a trade: US100 label clean {g(x.clean >= .5)}, messy {g(x.clean < .5)}; futures label clean {g(x.fut >= .5)}, messy {g(x.fut < .5)}")


def compareclock(jus: str, jp: str) -> None:
    """v1.34: nothing is clean enough and a payout is booked every 21 days: one 0.01-lot trade on the first morning and one on the first morning after each booking."""
    from datetime import date
    print("\n== Smallest trade on a messy first morning of each payout cycle (InpClockLots 0.01, nothing clean, a payout booked every 21 days)")
    if not Path(jp).exists():
        print("  no journal")
        return
    ev = lambda p, k: [f for f in (x.split(",") for x in Path(p).read_text(encoding="latin-1").splitlines()[1:]) if len(f) > 4 and f[3] == k]
    e, x, sk = ev(jp, "entry"), ev(jp, "exit"), [f for f in ev(jp, "skip") if "messy" in f[4]]
    plain = {f[1][:10]: f[4:6] for f in ev(jus, "exit")}
    d = [date(*map(int, f[1][:10].replace(".", "-").split("-"))) for f in e]
    al = sorted(date(*map(int, k.replace(".", "-").split("-"))) for k in plain)
    if not d:
        print("  no trades")
        return
    gap = [(b - a).days for a, b in zip(d, d[1:])]
    late = sum(1 for a, b in zip(d, d[1:]) if any((m - a).days >= 24 and m < b for m in al))       # a trading morning at least 24 days after the last smallest trade was missed
    same = sum(f[4:6] == plain.get(f[1][:10]) for f in x)
    print(f"  trades {len(e)} in {(al[-1] - al[0]).days} days (about one per 21 days), lots {sorted(set(f[9] for f in e))}, first {e[0][1][:10]} (first day of the plain run {min(plain)}), days between trades {min(gap, default=0)}-{max(gap, default=0)}, missed {late}, exits as in the plain run {same} of {len(x)}, mornings skipped {len(sk)}")


def comparepair(jus: str, jp: str, both: str = "") -> None:
    """v1.36: one trade a day over two accounts. The harness played the other account; who trades and when is worked out here again."""
    print("\n== Two accounts share the days (InpPairOn, rank 2, funded; the harness is the other account" + (", InpPairBoth)" if both else ")"))
    ev = {}
    for name, p in (("us", jus), ("pair", jp)):
        for l in open(p, encoding="utf-8", errors="replace"):
            f = l.rstrip("\r\n").split(",")
            if len(f) > 4 and f[3] in ("scenario", "entry", "exit", "pair"):
                ev.setdefault((name, f[1][:10]), {}).setdefault(f[3], []).append((f[1][11:16], *f[4:]))
    days = sorted(d for n, d in ev if n == "pair" and "scenario" in ev[n, d])
    # scenario -> other account: funded, days since its last trade, answer (None = file not of today)
    O = {0: None, 1: (1, 1, "out"), 2: (1, 1, "traded"), 3: (1, 1, None), 4: (0, 1, None), 5: (0, 25, "traded"), 6: (0, 25, "out"), 7: (1, 1, "claim"), 8: (1, 1, "traded")}
    last, bad, n, cnt = None, [], 0, {}
    for d in days:
        e = ev["pair", d]
        sc, day = int(e["scenario"][0][1]), pd.Timestamp(d.replace(".", "-"))
        base = ev.get(("us", d), {})
        can = [x for x in base.get("entry", []) if x[1] == "ok"]
        mine = (day - last).days if last is not None else 0
        o = O[sc]
        if o is None or both and o[0]:
            want = "09:36"
        elif o[2] == "claim":
            want = None
        else:
            first = mine >= 14 > o[1] or not (o[1] >= 14 and mine < 14) and (mine > o[1] if mine >= 14 and o[1] >= 14 else not o[0])
            want = "09:36" if first else "09:37" if o[2] == "out" else None
        got = [x for x in e.get("entry", []) if x[1] == "ok"]
        if want and can or got:
            n += 1
        if not can and not got:
            continue
        cnt[sc, want] = cnt.get((sc, want), 0) + 1
        if [x[0] for x in got] != ([want] if want else []):
            bad.append((d, sc, f"traded {[x[0] for x in got]}, expected {want}"))
        elif want == "09:36" and (got[0][3:6] != can[0][3:6] or e.get("exit") != base.get("exit")) and [x[2:4] for x in e.get("exit", [])] != [x[2:4] for x in base.get("exit", [])]:
            bad.append((d, sc, "not the same trade as the bot alone"))
        state = e["pair"][-1][1] if "pair" in e else None                        # after the restart at 10:00
        if state != ("traded" if got else "out"):
            bad.append((d, sc, f"file says {state}"))
        if got:
            last = pd.Timestamp(d.replace(".", "-"))
    print(f"  days {len(days)}, trades {n}, situations (scenario, entry): {dict(sorted(cnt.items(), key=str))}")
    print(f"  mistakes {len(bad)} (bar 0)")
    for b in bad[:20]:
        print("   ", b)


def comparebands(ref: str, jc: str, jb: str) -> None:
    """v1.35: size by balance band and cleanness (test table 0.6/0.8/1.0/1.2 clean, 0/0.3/0.5/0.7 messy; target 10%, loss 10%) against a separate account in Python."""
    print("\n== Challenge risk by balance band and cleanness (InpChalClean / InpChalMessy)")
    if not Path(jb).exists():
        print("  no journal")
        return
    ev = lambda p, k: {f[1][:10].replace(".", "-"): f for f in (x.split(",") for x in Path(p).read_text(encoding="latin-1").splitlines()[1:]) if len(f) > 4 and f[3] == k}
    band, entry, ex, clean = ev(jb, "band"), ev(jb, "entry"), ev(jb, "exit"), ev(jc, "clean")
    S = pd.read_csv(ref).set_index("date").S
    T = {True: (.6, .8, 1., 1.2), False: (0., .3, .5, .7)}
    bal, bad, use, size, resets, cents = 1e5, [], {}, 1e5, 0, []
    for d in sorted(band):
        c, r, b = float(band[d][4]), float(band[d][5]), float(band[d][6])
        if abs(b - bal) > .02:                                              # only a lost or a passed account may start again
            if abs(b - bal) <= .05:                                         # the journal rounds each profit to the cent: listed apart
                cents.append(round(b - bal, 2))
                bal = b
            elif abs(b - size) < .01 and (bal <= .9 * size + .01 or bal >= 1.1 * size - .01):
                bal, resets = b, resets + 1
            else:
                bad.append((d, f"balance EA {b:,.2f} python {bal:,.2f}"))
                bal = b
        x = bal / size * 100 - 100
        k = 0 if x <= -10 / 3 else 1 if x < -1e-7 else 2 if x < 5 - 1e-7 else 3
        want = T[c >= .5][k]
        use[c >= .5, k] = use.get((c >= .5, k), 0) + 1
        if abs(want - r) > 1e-9 or d in clean and abs(float(clean[d][4]) - c) > 1e-6:
            bad.append((d, f"risk EA {r} python {want}, clean {c}"))
        if bal >= 1.1 * size - .01:                                         # passed: the bot waits
            if d in entry:
                bad.append((d, "traded after the pass"))
        elif (want > 0) != (d in entry):
            bad.append((d, f"risk {want}, trade {d in entry}"))
        elif d in entry and d in S.index:
            lots = np.floor(want / 100 * size / S[d] / .01 + 1e-9) * .01
            if abs(lots - float(entry[d][9])) > .0101:
                bad.append((d, f"lots EA {entry[d][9]} python {lots:.2f}"))
        if d in ex:
            bal += float(ex[d][6])
    print(f"  mornings {len(band)}, trades {len(entry)}, new accounts {resets}, use of the bands (clean, band): {dict(sorted(use.items()))}, balance off by 3-5 cents (journal rounding) {len(cents)}, mistakes {len(bad)} {bad[:5]}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--csv":
        make_csv(a[1])
    elif a[0] == "--compare":
        compare(a[1], a[2], a[3])
    elif a[0] == "--compare2":
        compare2(*a[1:6])
    elif a[0] == "--comparepass":
        comparepass(*a[1:3])
    elif a[0] == "--comparepause":
        comparepause(a[1])
    elif a[0] == "--comparewait":
        comparewait(*a[1:4])
    elif a[0] == "--comparepair":
        comparepair(*a[1:4])
    elif a[0] == "--comparebands":
        comparebands(*a[1:4])
    elif a[0] == "--compareclock":
        compareclock(*a[1:3])
    elif a[0] == "--compareclean":
        compareclean(*a[1:4])
