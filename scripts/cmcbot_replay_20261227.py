"""CMCBOT test A (docs/PREREG_CMCBOT_20261227.md): the real bot against the stand-in platform, every weekday, compared with the reference program.

    uv run python -m scripts.cmcbot_replay_20261227 [classic] [nodays] 2024 2025 2026        one process per year; prints days, trades and every difference
Sizes as adopted on 29 Dec (docs/PREREG_SAMEFIRM_20261229.md): 2.4% after the first payout; classic = the two-phase account; nodays = bought with "No Minimum Trading Days" (docs/PREREG_EXTRAS_20261229.md).
"""
import json
import math
import multiprocessing as mp
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "00_JX_START_HERE" / "cmc_pc"), str(ROOT / "tests")]
sys.dont_write_bytecode = True
import bot as B  # noqa: E402
import cmc_fake as FK  # noqa: E402
from ict import data as D  # noqa: E402
from scripts import forward_cfd as F  # noqa: E402

SPREAD, SIZE = 1.6, 10_000
CLASSIC = "classic" in sys.argv
LEAST = 0 if "nodays" in sys.argv else 3


def expected(s, S, arrs, last, stage, prof, days, bal, point, phase=1, base=SIZE):
    """the reference trade of one day, written without the bot's code: (side, lots, kind, points before the spread) or None"""
    if CLASSIC and stage == "challenge":
        risk = 2.4
    elif stage == "challenge":
        lvl = 0 if prof <= -0.02 else 1 if prof < 0 else 2 if prof < 0.05 else 3
        risk = [2, 2, 2, 2][lvl] if s["clean"] >= .5 else [0, 0, 0, 1.5][lvl]
    else:
        risk = (1.0 if CLASSIC else .75) if stage == "funded" else 2.4 if s["clean"] >= .5 else 0
    top = base + (([800, 500][phase - 1]) if CLASSIC else 1_000)
    tiny = stage == "challenge" and bal >= top - .005 and days < LEAST
    if stage == "challenge" and bal >= top - .005 and days >= LEAST:
        return None
    if not risk and not tiny:
        return None
    d, px = s["drive"], s["px"]
    fill = px + SPREAD if d > 0 else px
    lots = .01 if tiny else math.floor(min(risk / 100 * SIZE / (S * point), 20 * SIZE / (fill * point)) * 100 + 1e-7) / 100
    k = F.K
    if stage == "challenge" and not tiny:
        goal = top + SIZE * (.0005 if days >= LEAST - 1 else .003) - bal
        pts = (goal + .00005 * fill * lots * point) / (lots * point)          # from the fill price
        k = min(8.0, (pts + SPREAD) / S)
    h, l, c, ts = arrs
    g = F.leg((h, l, c, ts), s["e"], last, px, d, S, k, False)
    return d, lots, g["kind"], g["pts"]


def year(y):
    lo = pd.Timestamp(f"{y - 1}-11-01", tz="UTC") if y > 2010 else None
    b = D.load("1m")
    b = D.add_time_columns(b[(b.ts >= lo) & (b.ts < pd.Timestamp(f"{y + 1}-01-01 05:00", tz="UTC"))].reset_index(drop=True))
    med = F.prior_median(F.rth_ranges(b))
    st, arrs = F.od_setups(b)
    setups = {str(pd.Timestamp(s["day"]).date()): s for s in st[("OD", 575)]}
    mins = b.minutes_from_midnight.to_numpy()
    day = b.trading_date.astype(str).str[:10].to_numpy()
    rth = (mins >= 570) & (mins <= 955)
    lastmin = pd.Series(mins[rth]).groupby(day[rth]).max()
    early = {d: 775 for d, m in lastmin.items() if m < 955}
    sec = (b.ts.astype("int64") // 10 ** 9).to_numpy() if str(b.ts.dtype).startswith("datetime64[ns") else b.ts.map(lambda x: int(x.timestamp())).to_numpy()
    bars = list(zip(sec.tolist(), *(b[c].to_numpy(float).tolist() for c in ("open", "high", "low", "close"))))
    clock = FK.SimClock(sec[0])
    point = 1.0
    out = dict(year=y, days=0, trades=0, skips=0, passes=0, fails=0, payouts=0, diff=[], over=0, calls=0)
    ever, stage, phase, base, pause, t_ph = False, "challenge", 1, float(SIZE), 0, 0

    def account(stage, t):
        f = FK.Fake(clock, bars, spread=SPREAD, point=point)
        f.created = t
        tmp = tempfile.mkdtemp()
        (Path(tmp) / "cmc_config.json").write_text(json.dumps(dict(stage=stage, size=SIZE, quiet=True, programme="classic" if CLASSIC else "direct", nodays=not LEAST)))
        return f, tmp

    fake = None
    for d in pd.bdate_range(f"{y}-01-01", f"{y}-12-31"):
        k = str(d.date())
        t0 = B.at(k, 552)
        if t0 > sec[-1]:
            break
        clock.t = float(t0)
        if fake is None:
            fake, tmp = account(stage, t0 - 60)
            since, phase, base, pause, t_ph = t0, 1, float(SIZE), 0, 0
        fake.seen = t0
        bal, n0 = fake.balance, len(fake.log)
        days = len({pd.Timestamp(p["openTime"], unit="ms").date() for p in fake.done if p["openTime"] >= t_ph * 1000})
        said = "paid" if stage != "challenge" and (ever or any(x["type"] == "WITHDRAWAL" for x in fake.book)) else stage
        bot = B.Bot(tmp, send=fake, clock=clock, early=early, journals=[])
        try:
            r = bot.tonight()
        except B.Stop as e:
            r = "STOP " + str(e)
        out["days"] += 1
        s, m = setups.get(k), med.get(pd.Timestamp(k), np.nan)
        want = None
        if s is not None and np.isfinite(m) and m > 0:
            last = s["last"]
            if k in early:
                while last > s["e"] and mins[last] >= 775:
                    last -= 1
            if last > s["e"] and pause <= 0:
                want = expected(s, .125 * m, arrs, last, said, bal / SIZE - 1, days, bal, point, phase, base)
        got = fake.log[n0:]
        bad = lambda x: out["diff"].append(f"{k} {said} {x} | {r}")  # noqa: E731
        if fake.open or len(got) > 1:
            bad(f"open {len(fake.open)}, orders {len(got)}")
        if want is None:
            out["skips"] += 1
            if got:
                bad("traded, reference did not")
        elif not got:
            bad(f"no trade, reference {want}")
        else:
            out["trades"] += 1
            p = fake.done[-1]
            side = 1 if p["side"] == "BUY" else -1
            pts = (p["closePrice"] - p["openPrice"]) * side + SPREAD
            kind = {"STOP_LOSS": "stop", "TAKE_PROFIT": "target", "MARKET": "close"}[p["closeReason"]]
            S = abs(got[0][1]["slPrice"] - (s["px"] + (SPREAD if side < 0 else 0)))
            late = B.minute(p["closeTime"] / 1000) - (775 if k in early else 956)
            if side != want[0] or abs(p["volume"] - want[1]) > 1e-9 or kind != want[2] or abs(pts - want[3]) > .02 or abs(S - .125 * m) > .01 or late > 1:
                bad(f"got {side, p['volume'], kind, round(pts, 2), round(S, 3)} want {want} S {.125 * m:.3f}")
        # the firm: loss limits, pass, payout
        prof = fake.balance - SIZE
        days = len({pd.Timestamp(p["openTime"], unit="ms").date() for p in fake.done if p["openTime"] >= t_ph * 1000})
        out["over"] += fake.over
        if pause and s is not None:                                  # Classic's first phase is passed: two market evenings without a trade, then the second phase
            pause -= 1
            if not pause:
                phase, base, t_ph = 2, fake.balance, clock.t + 3600
        if fake.lowest <= SIZE * (.90 if CLASSIC else .94) or fake.lowest <= bal - (.05 if CLASSIC else .04) * SIZE:
            out["fails"] += 1
            fake, stage = None, "challenge"
        elif CLASSIC and stage == "challenge" and phase == 1:
            if not pause and prof >= 800 - .005 and days >= LEAST:
                pause = 2
                out["phase1"] = out.get("phase1", 0) + 1
        elif stage == "challenge" and fake.balance - base >= (500 if CLASSIC else 1_000) - .005 and days >= LEAST:
            out["passes"] += 1
            fake, stage = None, "funded" if not ever else "paid"
        elif stage != "challenge" and prof >= 62.5 and clock.t - since >= 48 * 3600:
            out["payouts"] += 1
            ever = True
            fake.balance = float(SIZE)
            fake.book.append(dict(id="w", type="WITHDRAWAL", amount=-prof, timestamp=int((clock.t + 3600) * 1000), comment=""))
        if fake is not None:
            fake.lowest = fake.balance
    return out


if __name__ == "__main__":
    ys = [int(a) for a in sys.argv[1:] if a.isdigit()] or [2024, 2025, 2026]
    with mp.get_context("fork").Pool(4) as p:
        rs = p.map(year, ys, chunksize=1)
    for r in rs:
        d = r.pop("diff")
        print(r, "differences:", len(d))
        for x in d[:12]:
            print("   ", x)
    print("TOTAL days", sum(r["days"] for r in rs), "trades", sum(r["trades"] for r in rs))
