"""CFDDEEP Stage 1/2 generic firm simulator (docs/PREREG_CFDDEEP_20261217.md). Independent of recycle().

firm_sim(t, F, lo, hi) walks trades (one per day) in time order: evaluation phases -> funded -> payouts; buys a new
account after any breach. Validated against tfw_price.sim and cfdnew_indep.indep (see `selftest`).

    uv run python -m scripts.cfddeep_firm_20261217 selftest
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

FX = 0.015


def firm_sim(t, F, lo, hi, cm=1.0, events=False):
    """F keys: size, fee, refund_after (payouts, or None), evals [dict(target, daily, dd, trail, lock, min_days)],
    funded dict(daily, dd, trail, lock, split, mode ('every', days) | ('ondemand', qual_days, qual_pct, threshold),
    min_pay (fraction of size), min_days, cons (None|c), caps (list of $ caps for payouts 1..n), risk_cap, float_cap,
    after ('keep'|'reset'), cap_keep (profit above a cap stays in the account), pay_frac, buffer, day_cap, floor_after_pay);
    evals may carry cons (best-day share at pass), min_pd/pd_pct (profitable days); funded may carry first (days to the
    first 'every' review) and strike=(thr, n, share) (CFDAUDIT4). F['live'] = dict(after=N, cooldown=days, funded=dict(...)): after N
    payouts the funded account becomes a fresh Live account with its own rules; no purchases while Live; a Live breach
    starts a cooldown before the next purchase (CFDDEEP2 Addendum B, Tradeify FX). dd/daily/target/lock are fractions of size; lock = level the trailing floor stops at
    (relative to start, e.g. 0.0 = start, -0.03); trail False = static floor at -dd.
    Returns ($/yr after FX if > 0, worst dip of cumulative cash, accounts bought, payouts)."""
    lo, hi = pd.Timestamp(lo, tz="UTC"), pd.Timestamp(hi, tz="UTC")
    t = t[(t.entry_ts >= lo) & (t.entry_ts < hi)]
    ent, ex = t.entry_ts.dt.tz_convert(None).to_numpy(), t.exit_ts.dt.tz_convert(None).to_numpy()
    mae, mfe = t.mae_usd.to_numpy(), t.mfe_usd.to_numpy()
    cost = (t.gross_pnl - t.net_pnl).to_numpy()
    net = t.net_pnl.to_numpy() - (cm - 1.0) * cost
    fl = mae + cm * cost
    risk = t.get("risk_usd", pd.Series(np.zeros(len(t)))).to_numpy()
    size = F["size"]
    fu = F["funded"]
    fu0 = fu
    live = F.get("live")
    ev = [(np.datetime64(lo.tz_convert(None)), -F["fee"])]
    st = {}

    def new_account():
        st.update(phase=0, bal=0.0, peak=0.0, locked=False, days=0, qd=0, fpd=0, npay=0, best=0.0, start=None, rev=None, live=False,
                  pd=0, strikes=0, struck=False, paid=0.0)

    new_account()
    buys, pays = 1, 0
    phases = F["evals"] + [fu]
    cool = None

    def floor(P):
        if P is fu and fu.get("floor_after_pay") is not None and st["npay"] >= 1:
            return fu["floor_after_pay"] * size      # e.g. E8 Pro: static floor moves to the start after the 1st payout
        if not P.get("trail", False):
            return -P["dd"] * size
        if st["locked"]:
            return P.get("lock", 0.0) * size
        return max(-P["dd"] * size, st["peak"] - P["dd"] * size)

    def maybe_lock(P):
        if P.get("trail", False) and st["peak"] - P["dd"] * size >= P.get("lock", 0.0) * size:
            st["locked"] = True

    def pay(when):
        nonlocal pays
        if fu.get("paid_hwm"):         # CFDOTHER (Vanta): a reward never reduces equity; the same profit is never paid twice
            amt = st["bal"] - st["paid"]
            ev.append((when, fu["split"] * amt))
            st["paid"] = st["bal"]
            pays += 1
            st["npay"] += 1
            st["days"] = 0
            return
        b = (st["bal"] - fu.get("buffer", 0.0) * size) * fu.get("pay_frac", 1.0)
        caps = fu.get("caps", [])
        amt = min(b, caps[st["npay"]]) if st["npay"] < len(caps) else b
        ev.append((when, (fu["strike"][2] if st.get("struck") else fu["split"]) * amt))   # strike: cycle paid at reduced share
        st["struck"] = False
        if fu.get("lock_on_pay"):      # CFDRESCUE2 (FXIFY FAQ): the max drawdown locks at the start level once a payout is processed
            st["locked"] = True
        pays += 1
        st["npay"] += 1
        if F.get("refund_after") and st["npay"] == F["refund_after"]:
            ev.append((when, F["fee"]))
        st["bal"] -= amt if fu.get("cap_keep") else b   # buffer and unpaid share stay; above a cap removed unless cap_keep
        st["qd"] = 0
        st["fpd"] = 0
        st["best"] = 0.0
        st["days"] = 0
        if fu.get("after", "keep") == "reset":
            st["peak"] = 0.0
            st["locked"] = False
        if live and not st["live"] and st["npay"] >= live["after"]:
            go_live()

    def go_live():
        nonlocal fu, phases
        fu = live["funded"]
        phases = F["evals"] + [fu]
        st.update(phase=len(phases) - 1, bal=0.0, peak=0.0, locked=False, days=0, qd=0, fpd=0, npay=0, best=0.0, rev=None, live=True, paid=0.0)

    def every_review(now):
        while st["rev"] is not None and st["rev"] <= now:
            ok = (st["bal"] - (st["paid"] if fu.get("paid_hwm") else 0.0) >= max(fu.get("min_pay", 0.0) * size, 1e-9) and st["days"] >= fu.get("min_days", 0)
                  and st.get("fpd", 0) >= fu.get("min_pd", 0)      # CFDRESCUE2: funded profitable days (opt-in)
                  and (fu.get("cons") is None or st["best"] <= fu["cons"] * st["bal"]))
            if ok:
                pay(st["rev"])
                if st["rev"] is None:      # went Live (fresh account, no review date yet)
                    break
            st["rev"] = st["rev"] + np.timedelta64(int(fu["mode"][1]), "D")

    for i in range(len(ex)):
        if cool is not None:
            if ent[i] < cool:
                continue
            ev.append((cool, -F["fee"]))
            buys += 1
            cool = None
        P = phases[st["phase"]]
        funded = st["phase"] == len(phases) - 1
        if funded and fu["mode"][0] == "every":
            every_review(ent[i])
            if st["rev"] is None:
                st["rev"] = ent[i] + np.timedelta64(int(fu.get("first", fu["mode"][1])), "D")
        if P.get("basis", "equity") == "equity":
            st["peak"] = max(st["peak"], st["bal"] + mfe[i])     # pessimistic: MFE raises a trailing floor first
        maybe_lock(P)
        f = floor(P)
        lost = st["bal"] - mae[i] <= f or mae[i] >= P["daily"] * size
        if funded and (fu.get("float_cap") and fl[i] >= fu["float_cap"] * size):
            lost = True
        if funded and fu.get("strike") and not lost and fl[i] >= fu["strike"][0] * size:   # (thr, n, share): CFDAUDIT4
            st["strikes"] += 1
            st["struck"] = True
            if st["strikes"] >= fu["strike"][1]:
                lost = True
        if lost:
            if st["live"]:
                fu = fu0
                phases = F["evals"] + [fu]
                new_account()
                cool = ex[i] + np.timedelta64(int(live["cooldown"]), "D")
                continue
            ev.append((ex[i], -F["fee"]))
            buys += 1
            new_account()
            continue
        nv = min(net[i], P["day_cap"] * size) if P.get("day_cap") else net[i]   # only day_cap of a day's profit counts
        st["bal"] += nv
        st["peak"] = max(st["peak"], st["bal"])
        maybe_lock(P)
        st["days"] += 1
        st["best"] = max(st["best"], nv)
        if funded and fu.get("min_pd") and nv >= fu.get("pd_pct", .005) * size:
            st["fpd"] = st.get("fpd", 0) + 1
        if not funded:
            if nv >= P.get("pd_pct", .005) * size:
                st["pd"] += 1
            if (st["bal"] >= P["target"] * size and st["days"] >= P.get("min_days", 0) and st["pd"] >= P.get("min_pd", 0)
                    and (P.get("cons") is None or st["best"] <= P["cons"] * st["bal"])):
                st.update(phase=st["phase"] + 1, bal=0.0, peak=0.0, locked=False, days=0, best=0.0, pd=0, fpd=0)
                if F.get("activation"):
                    ev.append((ex[i], -F["activation"]))
            continue
        if live and live.get("bal") and not st["live"] and st["bal"] >= live["bal"] * size:   # CFDOTHER: promotion at a profit level
            if st["bal"] - st["paid"] > 0:
                pay(ex[i])
            go_live()
            continue
        if fu["mode"][0] == "ondemand":
            _, qdays, qpct, thr = fu["mode"]
            if nv >= qpct * size:
                st["qd"] += 1
            if (st["qd"] >= qdays and st["bal"] >= max(thr, fu.get("min_pay", 0.0)) * size
                    and (fu.get("cons") is None or st["best"] <= fu["cons"] * st["bal"])):
                pay(ex[i])
    if phases[st["phase"]] is fu and fu["mode"][0] == "every":
        every_review(np.datetime64(hi.tz_convert(None)))
    yrs = (hi - lo).days / 365.25
    ev.sort(key=lambda x: x[0])
    s = np.concatenate([[0.0], np.cumsum([a for _, a in ev])])
    dip = max(-float((s - np.maximum.accumulate(np.maximum(s, 0))).min()), 0.0)
    yr = s[-1] / yrs
    if events:
        return (yr * (1 - FX) if yr > 0 else yr), dip, buys, pays, ev
    return (yr * (1 - FX) if yr > 0 else yr), dip, buys, pays


TFW100 = dict(size=100_000, fee=1133.0, evals=[], funded=dict(
    daily=.03, dd=.06, trail=True, lock=-.03, split=.8, mode=("ondemand", 5, .005, .05), min_pay=.01,
    caps=[5000.0, 5000.0], float_cap=.01, after="keep"))
OFPPLUS = dict(size=100_000, fee=670.0, evals=[], funded=dict(
    daily=.03, dd=.05, trail=False, split=.8, mode=("every", 14), min_pay=.05, min_days=5, after="keep"))


def selftest() -> int:
    import scripts.cfddeep_20261217 as X
    X.C.init()
    b = X.C.base(X.rows("OD0945", 30, 3, 955))
    ok = True
    for rk in (.0075, .009):
        t = X.trades(b, 100_000, 10, rk, 30)
        for w, (lo, hi) in X.WIN.items():
            a = X.T.sim(t, 100_000, 1133.0, lo, hi, "lock", "pessimistic", 1.0)
            g = firm_sim(t, TFW100, lo, hi)
            print("TFW", rk, w, [round(x) for x in a], [round(x) for x in g])
            ok &= np.allclose(a, g)
    b = X.C.base(X.rows("OD1000", 20, 6, 955))
    t = X.trades(b, 100_000, 20, .02, 20)
    for w, (lo, hi) in X.WIN.items():
        a = X.G.indep(t, 670.0, .05, .03, None, 5, 5000.0, lo, hi)
        g = firm_sim(t, OFPPLUS, lo, hi)
        print("OFP+", w, [round(x) for x in a], [round(x) for x in g])
        ok &= np.allclose(a, g)
    print("SELFTEST", "OK" if ok else "MISMATCH")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(selftest() if sys.argv[1:] == ["selftest"] else 0)
