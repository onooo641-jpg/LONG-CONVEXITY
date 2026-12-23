"""FINPRO (docs/PREREG_FINPRO_20261223.md): Finotive Pro with fixed lots, keeping the Pro salary and the 100% split.

CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.finpro_20261223
"""
from __future__ import annotations

import datetime as dt
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.cfdlever_20261219 as L
import scripts.cfdopen2_20261221 as O

N = "Finotive 1-Phase Pro 100K"
SIZE, LEV, FX, FRAC = 100_000.0, 10.0, 0.015, 0.000075
END = "2026-10-29"
PLANS = {"1-Step Pro": dict(fee=914.0, ev=[(.10, 3)], daily=.04, dd=.08),
         "2-Step Pro": dict(fee=744.0, ev=[(.075, 2), (.05, 2)], daily=.05, dd=.10)}
WINS = {"16-20": ("2016-01-01", "2021-01-01"), "21-23": ("2021-01-01", "2024-01-01"), "24-26": ("2024-01-01", END),
        "21-26": ("2021-01-01", END)}
YRS = [(f"{y}-01-01", f"{y + 1}-01-01") for y in range(2016, 2024)]


def load():
    """Day records per $1/point: real trade (US100 ticks from 2024, bars before) and both directions on bars."""
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdtick2_20261218 as T2
    BO.setup()
    t = pd.read_csv(L.OUT_CSV)
    t["T"] = t.rule.str[2:].astype(int)
    dr4 = L.load_dr4(t)
    T2._G["H"] = None
    CI.leg = lambda *a: T2._tick_on(T2.leg_cs, *a)
    c = BO._G["NQ"]
    fam, f, k = ("OD", 575), 0.125, 8          # the bot setting
    st = c["st"][fam]

    def recs(ticks, sign=None):
        A.DR.clear()
        if ticks:
            A.DR.update(dr4[L.vname(("A1", None))])
        dirs = None if sign is None else {s["day"]: sign * s["drive"] for s in st}
        r = CI.days(c, (fam, f, k), False, False, dirs)
        rows = [(e, ts[g[0]["x"]], S, px, g[0]["pts"], g[0]["mae"], g[0]["mfe"]) for e, S, px, g, ts in r]
        d = pd.DataFrame(rows, columns=["ent", "ex", "S", "px", "pts", "mae", "mfe"])
        d["ent"], d["ex"] = pd.to_datetime(d.ent), pd.to_datetime(d.ex)
        d["day"] = d.ent.dt.tz_localize("UTC").dt.tz_convert("America/New_York").dt.date
        return d.sort_values("ent").reset_index(drop=True)
    print("setting", fam, f, k)
    return recs(True), recs(False), recs(False, -1)


def easter(y):
    a, b, c = y % 19, y // 100, y % 100
    d = (19 * a + b - b // 4 - (b - (b + 8) // 25 + 1) // 3 + 15) % 30
    e = (32 + 2 * (b % 4) + 2 * (c // 4) - d - c % 4) % 7
    f = d + e - 7 * ((a + 11 * d + 22 * e) // 451) + 114
    return dt.date(y, f // 31, f % 31 + 1)


def closed(y):
    """US cash holidays and early closes (bot does not trade early closes): the published calendar, known in advance."""
    nth = lambda m, wd, n: [dt.date(y, m, 1) + dt.timedelta(i) for i in range(31)
                            if (dt.date(y, m, 1) + dt.timedelta(i)).month == m and (dt.date(y, m, 1) + dt.timedelta(i)).weekday() == wd][n]
    obs = lambda d: d - dt.timedelta(1) if d.weekday() == 5 else d + dt.timedelta(1) if d.weekday() == 6 else d
    tg = nth(11, 3, 3)
    s = {nth(1, 0, 2), nth(2, 0, 2), easter(y) - dt.timedelta(2), nth(5, 0, -1), obs(dt.date(y, 7, 4)), nth(9, 0, 0), tg,
         tg + dt.timedelta(1), obs(dt.date(y, 12, 25)), dt.date(y, 12, 24), dt.date(y, 7, 3)}
    if dt.date(y, 1, 1).weekday() != 5:
        s.add(obs(dt.date(y, 1, 1)))
    if y >= 2022:
        s.add(obs(dt.date(y, 6, 19)))
    return s


CLOSED = {d for y in range(2015, 2028) for d in closed(y)}


def week(d):
    return d - dt.timedelta(d.weekday())


def scheduled(w):
    return sum(w + dt.timedelta(i) not in CLOSED for i in range(5))


def arr(d):
    x = d.ex.dt.tz_localize("UTC").dt.tz_convert("America/New_York") if "ex" in d else None
    nz = ((x.dt.hour * 60 + x.dt.minute).between(595, 605) & (d.pts > 0)).to_numpy() if x is not None else np.zeros(len(d), bool)
    return dict(day=d.day.to_numpy(), S=d.S.to_numpy(), px=d.px.to_numpy(), pts=d.pts.to_numpy(), mae=d.mae.to_numpy(), nz=nz,
                ent=d.ent.to_numpy() if "ent" in d else None)


def replay(a, plan, lo, hi, sizing, perks=True, strict=True, extra=0.0, lot=0.0, terms=True, events=False):
    """One account at a time. sizing = ('fixed', r) | ('risk', challenge r, funded r). -> $/yr, cash, info."""
    P = PLANS[plan]
    lo, hi = dt.date.fromisoformat(lo), dt.date.fromisoformat(hi)
    I = [i for i, d in enumerate(a["day"]) if lo <= d < hi]
    ev, info = [], dict(buys=0, funded=0, pays=0, salary=0.0, profit=0.0, down=0, why={}, fdays=0, prodays=0, strikes=0)
    s = None

    def buy(d):
        info["buys"] += 1
        ev.append((d, -P["fee"]))
        return dict(ph=0, bal=0.0, pd=0, lots=None, start=d, fday=None, pro=True, hist=[], weeks={}, brk=None, last=None,
                    st=0, struck=False, sal=0, base=None, lastw=None)

    def salary(s, d, final=False):
        """pay whole accrued 30-day blocks (all accrued days when Pro status or the account ends)."""
        if not perks or s["fday"] is None or s["sal"] is None:
            return
        days = (d - s["fday"]).days
        n = days - s["sal"] if final else (days // 30) * 30 - s["sal"]
        if n > 0:
            ev.append((d, SIZE * .01 / 30 * n))
            info["salary"] += SIZE * .01 / 30 * n
            s["sal"] += n
        if final:
            s["sal"] = None

    def downgrade(s, d, why):
        salary(s, d, True)
        s["pro"] = False
        info["down"] += 1
        info["why"][why] = info["why"].get(why, 0) + 1

    for i in I:
        d = a["day"][i]
        if s is None:
            s = buy(d)
        w = week(d)
        # ---- new week: judge the completed week, plan a break (all known before this week's first trade)
        if s["lastw"] is not None and w != s["lastw"]:
            pw = s["lastw"]
            if s["fday"] and perks and s["pro"]:
                d31 = s["fday"] + dt.timedelta(30)
                if s["base"] is None and pw + dt.timedelta(4) >= d31:
                    full_w = [v for k, v in s["weeks"].items() if k > s["start"] and k + dt.timedelta(4) < d31]
                    full_w = full_w or list(s["weeks"].values())
                    s["base"] = (np.mean([v[0] for v in full_w]), np.mean([v[1] for v in full_w]))
                if s["base"] is not None and pw >= d31 and s["brk"] != pw:
                    x = s["weeks"].get(pw, (0, 0.0))
                    if not (.75 <= x[0] / s["base"][0] <= 1.25 and .75 <= x[1] / s["base"][1] <= 1.25):
                        downgrade(s, d, "week")
        if s["lastw"] != w:
            s["lastw"] = w
            if (perks and s["pro"] and s["fday"] and w >= s["fday"] + dt.timedelta(28) and scheduled(w) <= 3
                    and (s["brk"] is None or (w - s["brk"]).days >= 90)):
                s["brk"] = w
        if s["fday"]:
            salary(s, d)
        if s["brk"] == w:
            continue                                                   # on the asked trading break: no trade
        funded = s["ph"] == len(P["ev"])
        if funded and not terms:                                       # engine check: reviews every 7 days from the 1st funded trade
            now = a["ent"][i]
            while s.get("rev") is not None and s["rev"] <= now:
                if s["bal"] > 1e-9:
                    ev.append((pd.Timestamp(s["rev"]).date(), (.10 if s["struck"] else .80) * s["bal"]))
                    s.update(bal=0.0, struck=False)
                s["rev"] += np.timedelta64(7, "D")
            s.setdefault("rev", now + np.timedelta64(7, "D"))
        q_cap = LEV * SIZE / a["px"][i]
        if sizing[0] == "fixed":
            if s["lots"] is None:
                s["lots"] = min(sizing[1] * SIZE / a["S"][i], q_cap)
            q = s["lots"]
        else:
            q = min(sizing[2 if funded else 1] * SIZE / a["S"][i], q_cap)
        net = q * (a["pts"][i] - FRAC * a["px"][i] - extra - lot)
        mae = q * (a["mae"][i] + extra)
        if not terms and a["nz"][i] and net > 0:                       # engine check only: old 10:00 news rule
            net = 0.0
        x = s["weeks"].get(w, (0, 0.0))
        s["weeks"][w] = (x[0] + 1, x[1] + q)
        lost = s["bal"] - mae <= -P["dd"] * SIZE or mae >= P["daily"] * SIZE
        if funded:
            info["fdays"] += 1
            info["prodays"] += s["pro"]
            if not lost and mae >= .02 * SIZE:
                s["st"] += 1
                s["struck"] = True
                info["strikes"] += 1
                lost = s["st"] >= 5
        if lost:
            if s["pro"]:
                salary(s, d, True)
            s = None
            if not terms:
                s = buy(d)                                             # engine books the new fee on the loss day
            continue
        s["bal"] += net
        s["pd"] += net >= .005 * SIZE
        if not funded:
            tg, need = P["ev"][s["ph"]]
            if s["bal"] >= tg * SIZE and s["pd"] >= need:
                s.update(ph=s["ph"] + 1, bal=0.0, pd=0)
                if s["ph"] == len(P["ev"]):
                    s["fday"] = d
                    info["funded"] += 1
            continue
        s["hist"].append((d, net))
        fd = (d - s["fday"]).days
        if perks and s["pro"] and fd >= 90:
            chk = strict or (fd // 90) > s.get("q90", 0)
            if chk:
                s["q90"] = fd // 90
                if sum(v for k, v in s["hist"] if (d - k).days < 90) < .05 * SIZE:
                    downgrade(s, d, "90d")
        if terms and s["bal"] >= .01 * SIZE and (s["last"] is None or (d - s["last"]).days >= 7):
            sp = .10 if s["struck"] else (1.0 if perks and s["pro"] and fd >= 30 else .80)
            ev.append((d, sp * s["bal"]))
            info["profit"] += sp * s["bal"]
            info["pays"] += 1
            s.update(bal=0.0, last=d, struck=False)
    if s and s["pro"]:
        salary(s, a["day"][I[-1]], True)
    ev.sort(key=lambda x: x[0])
    c = np.concatenate([[0.0], np.cumsum([v for _, v in ev])])
    dip = max(-float((c - np.maximum.accumulate(np.maximum(c, 0))).min()), 0.0)
    y = c[-1] / ((hi - lo).days / 365.25)
    return ((y * (1 - FX) if y > 0 else y), dip, info) + ((ev,) if events else ())


STARTS = [d.strftime("%Y-%m-%d") for d in pd.date_range("2021-01-01", "2025-12-01", freq="MS")]


def row(name, a, plan, sizing, **k):
    r = {w: replay(a, plan, *WINS[w], sizing, **k) for w in WINS}
    sc = np.mean(sorted(replay(a, plan, lo, hi, sizing, **k)[0] for lo, hi in YRS)[:3])
    i = r["24-26"][2]
    dips = [replay(a, plan, x, END, sizing, **k)[1] for x in STARTS]
    r["c50"], r["c90"] = np.median(dips), np.percentile(dips, 90)
    print(f"{name:50s} {sc:>8,.0f} | " + " ".join(f"{r[w][0]:>8,.0f}" for w in ("16-20", "21-23", "24-26"))
          + f" {r['21-26'][1]:>7,.0f} {r['c50']:>7,.0f} {r['c90']:>7,.0f} | buys {i['buys']:>2} funded {i['funded']:>2} salary {i['salary']:>6,.0f} pro-days "
          f"{i['prodays'] / max(i['fdays'], 1):>4.0%} down {i['why']} strikes {i['strikes']}")
    return sc, r


def main():
    real, up, dn = load()
    a = arr(real)
    wk = pd.Series([week(d) for d in real.day]).value_counts()
    print(f"days {len(real)}  trades on calendar-closed days {sum(d in CLOSED for d in real.day)}  weeks by trades "
          f"{wk.value_counts().sort_index().to_dict()}\n")
    print(f"{'':50s} {'score':>8s} | {'16-20':>8s} {'21-23':>8s} {'24-26':>8s} {'cash':>7s} {'cash50':>7s} {'cash90':>7s}")
    cur = ("risk", .02, .0125)
    row("ENGINE CHECK 1-Step risk 2/1.25, no perks", a, "1-Step Pro", cur, perks=False, terms=False)
    _, b0 = row("current setting, Terms payouts, no perks", a, "1-Step Pro", cur, perks=False)
    _, b1 = row("current setting + perks it really keeps", a, "1-Step Pro", cur)
    pick = {}
    for plan in PLANS:
        for r in (.0075, .01, .0125, .015):
            sc, res = row(f"{plan} fixed lots r={r:.2%} STRICT", a, plan, ("fixed", r))
            if plan not in pick or sc > pick[plan][0]:
                pick[plan] = (sc, r, res)
    print()
    for plan, (sc, r, res) in pick.items():
        z = ("fixed", r)
        print(f"CHOSEN {plan} r={r:.2%}: 24-26 {res['24-26'][0]:,.0f} vs current {b1['24-26'][0]:,.0f} (x{res['24-26'][0] / b1['24-26'][0]:.2f}), "
              f"cash median {res['c50']:,.0f} vs {b1['c50']:,.0f} (x{res['c50'] / b1['c50']:.2f}), 90th {res['c90']:,.0f} vs {b1['c90']:,.0f} "
              f"(x{res['c90'] / b1['c90']:.2f})")
        row("   LOOSE 90-day test (context)", a, plan, z, strict=False)
        row("   no perks at all", a, plan, z, perks=False)
        for e in (1.0, 2.0):
            row(f"   +{e:g} point cost", a, plan, z, extra=e)
        for m in (2.0, 5.0):
            row(f"   ${m:g} per lot commission", a, plan, z, lot=m)
        # coin flip on bars: both directions walked with the same stop and target
        j = up.merge(dn, on="day", suffixes=("", "_d"))
        rng = np.random.default_rng(1)
        ru = replay(arr(up), plan, *WINS["24-26"], z)[0]
        v = []
        for _ in range(200):
            m = rng.random(len(j)) < .5
            f = {k: np.where(m, j[k], j[k + "_d"]) for k in ("S", "px", "pts", "mae")}
            f["nz"] = np.zeros(len(j), bool)
            v.append(replay({"day": j.day.to_numpy(), **f}, plan, *WINS["24-26"], z)[0])
        print(f"   coin flip 24-26 (bars): real {ru:,.0f}, flips median {np.median(v):,.0f}, 5-95% {np.percentile(v, 5):,.0f} to "
              f"{np.percentile(v, 95):,.0f}, positive {np.mean(np.array(v) > 0):.0%}, real beats {np.mean(np.array(v) < ru):.0%}\n")


if __name__ == "__main__":
    main()
