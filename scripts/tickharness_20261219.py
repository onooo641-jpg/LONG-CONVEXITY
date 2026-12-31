"""TICKHARNESS (docs/PREREG_TICKHARNESS_20261219.md): EA v1.26 on real US100 ticks vs the CFDLEVER Python replay.

  --prep OUTDIR          bars (CFDFILLS format), 100 sampled days, binary tick file, harness sources for each run
  --compare OUTDIR GOT   GOT holds journal_<tag>.csv and journal_<tag>.csv.trades.csv per run
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.cfdfills_20261218 as C  # noqa: E402
import scripts.cfdfills_mt5_20261218 as M  # noqa: E402

LEVER = os.environ.get("TICKHARNESS_LEVER", "data/public/cfdlever_us100.csv")   # Addendum B: EA-quote replay
EA = Path(__file__).resolve().parent.parent / "mt5" / "OpeningDriveScaled.mq5"
NY = "America/New_York"
NDAYS, SEED, MAGIC = 100, 1, 6020950
COMMON = dict(InpProgram='"tickharness"', InpMode="0", InpEntryHHMM="935", InpK="8.0", InpF="0.125", InpM="1.0",
              InpRiskPct="1.0", InpEvalRiskPct="0", InpIsFunded="true", InpMinHoldSec="0", InpMaxLev="0",
              InpLimitSec="0", InpLimitAtMid="false", InpAnchorTrigger="true", InpSoftStopH="0",
              InpCatStopMult="5.0", InpAccountSize="100000", InpFlatHHMM="1555", InpRangeDays="20",
              InpLateMinutes="3", InpMaxSpreadPts="1000.0", InpPriceToIndex="1.0", InpServerGmtOffsetMin="120",
              InpServerUsDst="true", InpServerEuDst="false", InpTradeEnabled="true", InpNewsFile='""',
              InpLinkOn="false", InpEarlyCloseFile='"early_close_test.csv"', InpMagic=str(MAGIC))
LB60H2 = dict(InpLimitSec="60", InpMinHoldSec="60")
LB30C = dict(InpLimitSec="30", InpSoftStopH="1.5")
# tag: (inputs, Python column, h2, soft H, extra #defines)
RUNS = {"a1": (dict(), "A1", 0, None, ""),
        "lb60": (dict(InpLimitSec="60"), "LB60", 0, None, ""),
        "lb30c15": (LB30C, "LB30_C1.5", 0, 1.5, ""),
        "lb60h2": (LB60H2, "LB60", 1, None, ""),
        "lb60h2f": (LB60H2, "LB60", 1, None, "#define FAULTS\n"),
        "lb30c15f": (LB30C, "LB30_C1.5", 0, 1.5, "#define FAULTS\n"),
        "lb60h2r": (LB60H2, "LB60", 1, None, "#define RESTART_SEC 20\n"),
        # Addendum A (2026-12-21): the same EA with its timer firing 1 s into each second, the Python model's latency
        "a1p": (dict(), "A1", 0, None, "#define PHASE_MS 1000\n"),
        "lb60p": (dict(InpLimitSec="60"), "LB60", 0, None, "#define PHASE_MS 1000\n"),
        "lb30c15p": (LB30C, "LB30_C1.5", 0, 1.5, "#define PHASE_MS 1000\n"),
        "lb60h2p": (LB60H2, "LB60", 1, None, "#define PHASE_MS 1000\n")}
HAND = "a trade placed by hand is in this account"
SKIP = {"wrongsize": "account size does not fit the settings", "handopen": HAND, "handclosed": HAND}
GUARD = {"wrongsize": (dict(InpAccountSize="1000000"), "A1", 0, None, ""),   # v1.39: $100,000 in the account, settings for $1,000,000: no trade
         "handopen": (dict(), "A1", 0, None, "#define HAND_OPEN\n"), "handclosed": (dict(), "A1", 0, None, "#define HAND_CLOSED\n")}
TWIN = {"lb60h2f": "lb60h2", "lb30c15f": "lb30c15", "lb60h2r": "lb60h2"}   # Addendum A safety runs vs their twin
ORIG = ("a1", "lb60", "lb30c15", "lb60h2", "lb60h2f", "lb30c15f", "lb60h2r")
SOFT_LINE = "CopyRates(_Symbol, PERIOD_M1, 1, 1, r)"


def srv_offset(utc: pd.Timestamp) -> pd.Timedelta:
    return pd.Timedelta(hours=3 if M.dst(pd.Series([utc]), "us")[0] else 2)


def sample_days(early: set[str]) -> list[str]:
    f = pd.read_csv(LEVER)
    f = f[f.rule == "OD575"]
    bad = set()
    for _, v, h2, _, _ in RUNS.values():
        g = f[f.h2 == h2]
        bad |= set(g.loc[g[f"kind_{v}"] == "no_ticks", "date"])
    days = sorted(set(f.date) - bad - early)
    rng = np.random.default_rng(SEED)
    return sorted(rng.choice(days, NDAYS, replace=False).tolist())


def write_sources(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    src = EA.read_text(encoding="utf-8")
    inc = "#include <Trade/Trade.mqh>"
    assert src.count(inc) == 1 and src.count(SOFT_LINE) == 1
    src = src.replace(inc, "// (Trade.mqh dropped: SimBrokerTick.mqh supplies the trade class)")
    src = src.replace(SOFT_LINE, SOFT_LINE.replace("CopyRates", "H_CopyRatesPos"))
    for tag, (extra, _v, _h2, _H, defs) in {**RUNS, **GUARD}.items():
        s = src
        for name, val in {**COMMON, **extra, "InpJournal": f'"journal_{tag}.csv"'}.items():
            pat = re.compile(rf"^(input\s+\w+\s+{name}\s*=\s*)[^;]+;", re.M)
            s, n = pat.subn(lambda m, v=val: m.group(1) + v + ";", s)
            assert n == 1, (name, n)
        (out / f"EaTickUnderTest_{tag}.mqh").write_text(s, encoding="utf-8")
        (out / f"EaTick_{tag}.mq5").write_text(
            f'#define BARS_FILE "us100dk_us_m1.csv"\n#define TICKS_FILE "us100_ticks.bin"\n{defs}'
            f'#include "SimBrokerTick.mqh"\n#include "EaTickUnderTest_{tag}.mqh"\n#include "HarnessTickMain.mqh"\n',
            encoding="utf-8")
    print("wrote sources for", ", ".join([*RUNS, *GUARD]))


def day_hours(day: str) -> list[pd.Timestamp]:
    a = pd.Timestamp(f"{day} 09:29:00", tz=NY).tz_convert("UTC")
    z = pd.Timestamp(f"{day} 16:00:30", tz=NY).tz_convert("UTC")
    return list(pd.date_range(a.floor("h"), z.floor("h"), freq="h"))


def fetch_slice(i: int, n: int, days_csv: str, outdir: str) -> None:
    """Parallel fetch job i of n: download its days' tick hours (CFDFILLS cache) and copy them to outdir."""
    import shutil
    days = sorted(pd.read_csv(days_csv).date)[i::n]
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    miss = 0
    for day in days:
        for h in day_hours(day):
            if C.fetch_hour(h) is None:
                miss += 1
                continue
            f = C.TCACHE / f"US100_{h:%Y%m%d%H}.npy"
            shutil.copy(f, out / f.name)
    print(f"slice {i}/{n}: days {len(days)}, unanswered hours {miss}")


def prep(outdir: str) -> None:
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    M.make_csv(outdir)
    early = set()
    for ln in (out / "early_close_test.csv").read_text().split():
        if re.match(r"\d{4}\.\d\d\.\d\d", ln):
            early.add(ln.replace(".", "-"))
    days = sample_days(early)
    pd.DataFrame({"date": days}).to_csv(out / "days.csv", index=False)
    write_sources(out / "src")
    print(f"days {len(days)} {days[0]} .. {days[-1]}")


def pack(outdir: str) -> None:
    """Binary tick file for the harness from the tick cache (filled by the fetch jobs)."""
    out = Path(outdir)
    days = sorted(pd.read_csv(out / "days.csv").date)
    blocks, nt, miss = [], 0, 0
    for day in days:
        a = pd.Timestamp(f"{day} 09:29:00", tz=NY).tz_convert("UTC")
        z = pd.Timestamp(f"{day} 16:00:30", tz=NY).tz_convert("UTC")
        hs = []
        h = a.floor("h")
        while h <= z:
            v = C.fetch_hour(h)
            if v is None:
                miss += 1
            elif len(v):
                hs.append(v)
            h += pd.Timedelta(hours=1)
        tk = np.vstack(hs)
        tk = tk[np.argsort(tk[:, 0], kind="stable")]
        i0 = max(0, int(np.searchsorted(tk[:, 0], a.timestamp())) - 1)   # one tick before the window for the quote
        i1 = int(np.searchsorted(tk[:, 0], z.timestamp(), side="right"))
        tk = tk[i0:i1]
        off = srv_offset(a)
        start = int((a + off).timestamp())
        end = int((z + off).timestamp())
        ms = np.round((tk[:, 0] + off.total_seconds() - start) * 1000).astype(np.int64)
        body = np.c_[ms, np.round(tk[:, 1] * 1000), np.round(tk[:, 2] * 1000)].astype(np.int32)
        blocks.append(np.r_[np.array([-1, start, end, len(tk)], np.int32), body.ravel()])
        nt += len(tk)
    np.concatenate(blocks).astype("<i4").tofile(out / "us100_ticks.bin")
    print(f"packed days {len(days)}; ticks {nt}; unanswered hours {miss}")


def srv_ms_to_ny(ms: pd.Series) -> pd.Series:
    srv = pd.to_datetime(ms, unit="ms", utc=True)
    utc = srv - pd.Timedelta(hours=3)
    off = np.where(M.dst(utc, "us"), 3, 2)
    return (srv - pd.to_timedelta(off, unit="h")).dt.tz_convert(NY)


def ea_trades(got: Path, tag: str, h2: int, H) -> tuple[pd.DataFrame, pd.DataFrame]:
    led = pd.read_csv(got / f"journal_{tag}.csv.trades.csv")
    o, c = srv_ms_to_ny(led.open_ms), srv_ms_to_ny(led.close_ms)
    led["date"] = o.dt.strftime("%Y-%m-%d")
    led["pts"] = (led.close_px - led.open_px) * led.dir
    held = (led.close_ms - led.open_ms) / 1000.0
    ex = np.where(c.dt.hour * 3600 + c.dt.minute * 60 + c.dt.second >= 15 * 3600 + 55 * 60 + 59, "close",
                  np.where((h2 == 1) & (held >= 60) & (held <= 64), "min1", "soft"))
    led["kind"] = np.where(led.reason == 4, "hard" if H else "stop", np.where(led.reason == 5, "target", ex))
    led["lim"] = (led.how == "limit").astype(float)
    j = pd.read_csv(got / f"journal_{tag}.csv", dtype=str)
    sg = j[j.event == "signal"][["a", "f"]].rename(columns={"a": "date", "f": "S_ea"})
    sg["date"] = pd.to_datetime(sg.date.str.replace(".", "-")).dt.strftime("%Y-%m-%d")
    sg["S_ea"] = sg.S_ea.astype(float)
    return led.merge(sg, on="date", how="left"), j


def compare(outdir: str, gotdir: str) -> None:
    out, got = Path(outdir), Path(gotdir)
    days = set(pd.read_csv(out / "days.csv").date)
    lever = pd.read_csv(LEVER)
    lever = lever[(lever.rule == "OD575") & lever.date.isin(days)]
    allpass, means, oks, eas = True, {}, {}, {}
    for tag, (_e, v, h2, H, defs) in RUNS.items():
        py = lever[lever.h2 == h2][["date", "d", "S", f"pts_{v}", f"kind_{v}", f"lim_{v}"]].copy()
        py.columns = ["date", "d", "S", "pts_py", "kind_py", "lim_py"]
        py["R_py"] = py.pts_py / py.S
        try:
            ea, jr = ea_trades(got, tag, h2, H)
        except (FileNotFoundError, pd.errors.EmptyDataError) as e:
            print(f"== {tag}: no output ({e})")
            allpass = False
            continue
        dup = int(ea.date.duplicated().sum())
        m = py.merge(ea.drop_duplicates("date"), on="date", how="left")
        sh = m[m.pts.notna()].copy()
        sh["R_ea"] = sh.pts / sh.S
        cov = len(sh) / len(py)
        side = (sh.dir == sh.d).mean()
        sdev = (sh.S_ea / sh.S - 1).abs().median()
        fill = (sh.lim == sh.lim_py).mean()
        kind = (sh.kind == sh.kind_py).mean()
        dR = (sh.R_ea - sh.R_py).mean()
        magic_ok = bool((ea.magic == MAGIC).all())
        ok = [cov >= 0.97, side == 1.0 and sdev < 0.001, v == "A1" or fill >= 0.95, kind >= 0.95, abs(dR) <= 0.02,
              dup == 0 and magic_ok]
        if tag in ORIG:
            allpass &= all(ok)
        oks[tag] = ok
        eas[tag] = sh.set_index("date")[["d", "R_ea", "kind", "lim"]]
        means[tag] = (sh.R_ea.mean(), sh.R_py.mean())
        ev = jr.event.fillna("") + ":" + jr.a.fillna("").str.slice(0, 32)
        notable = ev[ev.str.contains("FAILED|still resting|limit:|hold:|flat:soft|flat:hold", regex=True)].value_counts()
        print(f"== {tag} (Python {v}, h2={h2}{', ' + defs.strip() if defs else ''}): days {len(py)}, "
              f"EA trades {len(ea)}, shared {len(sh)}")
        print(f"  1 coverage {cov:.1%} | side {side:.1%} | median |S_EA/S_py-1| {sdev:.4%}  -> {'ok' if ok[0] and ok[1] else 'FAIL'}")
        print(f"  2 fill type same {fill:.1%} (EA limit {sh.lim.mean():.1%}, Python {sh.lim_py.mean():.1%})  -> {'ok' if ok[2] else 'FAIL'}")
        print(f"  3 exit kind same {kind:.1%}  -> {'ok' if ok[3] else 'FAIL'}")
        print(f"  4 mean R EA {sh.R_ea.mean():+.4f} vs Python {sh.R_py.mean():+.4f}: diff {dR:+.4f} "
              f"(mean |diff| {(sh.R_ea - sh.R_py).abs().mean():.4f})  -> {'ok' if ok[4] else 'FAIL'}")
        print(f"  5 one trade a day (duplicates {dup}), every position carries the EA's magic {magic_ok}  -> {'ok' if ok[5] else 'FAIL'}")
        print("  journal events: " + "; ".join(f"{k} x{n}" for k, n in notable.items()))
        print("  exit kinds EA (rows) x Python (cols):\n    " + pd.crosstab(sh.kind, sh.kind_py).to_string().replace("\n", "\n    "))
        bad = sh[(sh.kind != sh.kind_py) | ((sh.lim != sh.lim_py) & (v != "A1")) | ((sh.R_ea - sh.R_py).abs() > 0.05)]
        for _, r in bad.iterrows():
            print(f"    {r.date} d{int(r.d):+d} S {r.S:.2f} EA {r.how}/{r.kind} R {r.R_ea:+.3f} | py lim {r.lim_py:.0f}/{r.kind_py} R {r.R_py:+.3f}")
        for _, r in m[m.pts.isna()].iterrows():
            print(f"    {r.date} no EA trade (Python {r.kind_py}, R {r.R_py:+.3f})")
    if "a1" in means and "lb60" in means:
        print(f"report: limit gain lb60 - a1 per trade: EA {means['lb60'][0] - means['a1'][0]:+.4f} R, "
              f"Python {means['lb60'][1] - means['a1'][1]:+.4f} R")
    print("VERDICT (original criteria, 7 runs):", "PASS" if allpass else "FAIL")
    print("\n== Addendum A")
    a_ok = True
    for tag in ("a1p", "lb60p", "lb30c15p", "lb60h2p"):
        k = tag in oks and all(oks[tag])
        a_ok &= k
        print(f"  A1 {tag}: criteria 1-5 vs the Python model at equal (1 s) timing -> {'ok' if k else 'FAIL'}")
    log = Path(gotdir).parent / "tickharness_log.txt"
    lefts = [int(x) for x in re.findall(r"left open (\d+)", log.read_text(errors="ignore"))] if log.exists() else []
    for tag, tw in TWIN.items():
        if tag not in eas or tw not in eas:
            print(f"  A2 {tag}: missing output -> FAIL"); a_ok = False; continue
        j = eas[tw].join(eas[tag], rsuffix="_x", how="outer")
        same = j.R_ea_x.notna().all() and j.R_ea.notna().all() and (j.d == j.d_x).all()
        dR = (j.R_ea_x - j.R_ea).mean()
        k = bool(same and abs(dR) <= 0.02 and all(oks[tag][i] for i in (0, 1, 5)))
        a_ok &= k
        print(f"  A2 {tag} vs {tw}: same days and side {same}, mean R diff {dR:+.4f} (|diff| mean "
              f"{(j.R_ea_x - j.R_ea).abs().mean():.4f}), magic/one-a-day {oks[tag][5]} -> {'ok' if k else 'FAIL'}")
    k = len(lefts) > 0 and max(lefts) == 0
    a_ok &= k
    print(f"  A3 positions left open at any window end, all runs: {lefts} -> {'ok' if k else 'FAIL'}")
    print("  report, timing sensitivity (EA timer at +0 s minus at +1 s, mean R per trade):")
    for t0, t1 in (("a1", "a1p"), ("lb60", "lb60p"), ("lb30c15", "lb30c15p"), ("lb60h2", "lb60h2p")):
        if t0 in means and t1 in means:
            print(f"    {t0:8s} {means[t0][0]:+.4f} vs {means[t1][0]:+.4f}: {means[t0][0] - means[t1][0]:+.4f}")
    if "a1p" in means and "lb60p" in means:
        print(f"  report: limit gain at +1 s, lb60p - a1p: EA {means['lb60p'][0] - means['a1p'][0]:+.4f} R, "
              f"Python {means['lb60p'][1] - means['a1p'][1]:+.4f} R")
    print("VERDICT (Addendum A):", "PASS" if a_ok else "FAIL")
    for tag in GUARD:
        f = got / f"journal_{tag}.csv"
        j = pd.read_csv(f, dtype=str) if f.exists() else pd.DataFrame(columns=["event", "a"])
        n = int(((j.event == "skip") & (j.a == SKIP[tag])).sum())
        print(f"v1.39 guard ({tag}): {n} of {len(days)} days refused, orders sent {int((j.event == 'entry').sum())} -> "
              f"{'PASS' if n == len(days) and not (j.event == 'entry').any() else 'FAIL'}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--prep":
        prep(a[1])
    elif a[0] == "--fetch":
        fetch_slice(int(a[1]), int(a[2]), a[3], a[4])
    elif a[0] == "--pack":
        pack(a[1])
    elif a[0] == "--sources":
        write_sources(Path(a[1]))
    elif a[0] == "--compare":
        compare(a[1], a[2])
