"""#529 executor replay (docs/PREREG_529_EXECUTOR_20261201.md): run tools/wick529/executor.cycle day by day on Hyperliquid daily
candles with a paper exchange, and compare with the engine's book (R12/R13 $15,118/yr).

    uv run python -m scripts.replay_529_executor_20261201 | tee docs/jx_runs/replay_529_executor_20261201_v2.txt
    uv run python -m scripts.replay_529_executor_20261201 --v3 | tee docs/jx_runs/replay_529_executor_20261201_v3.txt

v1 output (planner's deep-day rule, $15K total cap, trailing $3,150 kill): docs/jx_runs/replay_529_executor_20261201.txt.
This file runs the v2 executor (addendum v2): own exit per lot, one pot of new fills a day and two pots open (watcher), $7,500
kill below the starting equity.
"""
from __future__ import annotations

import bisect
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_r13_20261129 as R13
import scripts.batch_r9_20261129 as R9
import scripts.batch_wk_20261128 as WK

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "wick529"))
import executor as E  # noqa: E402

THR, CM = 0.02, 3.0
COST = CM * sum(R9.HL_COST)
POT = 15_000.0
LO, HI = R9.LO, R9.HI


class Paper:
    """Paper Hyperliquid on daily bars. Modes switch each live deviation on (live) or off (engine-like)."""

    def __init__(self, cd: pd.DataFrame, *, sizing="prev", margin="live", both="live", seed=1):
        self.sizing, self.margin, self.both = sizing, margin, both
        self.rng = np.random.default_rng(seed)
        self.bars = {}
        for coin, g in cd.groupby("coin"):
            g = g.sort_values("t")
            self.bars[coin] = (g["t"].to_numpy(np.int64), g[["o", "h", "l", "c", "v"]].to_numpy(float))
        self.first = {c: int(b[0][0]) for c, b in self.bars.items()}
        self.cur = 0
        self.orders, self.fills, self.pos, self.cost_paid = {}, [], {}, 0.0
        self.realized, self.next_oid, self.delisted_exits = 0.0, 1, 0
        self.last_bid_day = int(HI.value // 10**6)
        self.capacity_days = 0

    # --- helpers
    def bar(self, coin, t):
        ts, a = self.bars[coin]
        i = bisect.bisect_left(ts, t)
        return a[i] if i < len(ts) and ts[i] == t else None

    def has_bar(self, coin, t):
        return self.bar(coin, t) is not None

    # --- Exchange surface
    def universe(self):
        if self.cur > self.last_bid_day:
            return []
        y = self.cur - E.DAY_MS
        return [{"name": c, "szDecimals": None} for c in self.bars if self.has_bar(c, y) and self.has_bar(c, self.cur)]

    def daily_bars(self, coin, day_ms):
        ts, a = self.bars[coin]
        i = bisect.bisect_left(ts, day_ms)
        lo = max(0, i - 46)
        return [(int(ts[k]), *a[k]) for k in range(lo, i)]

    def open_orders(self):
        return [{"coin": o["coin"], "oid": k, "cloid": o["cloid"]} for k, o in self.orders.items()]

    def cancel(self, coin, oid):
        self.orders.pop(oid, None)

    def fills_since(self, start_ms):
        return [f for f in self.fills if f["time"] >= start_ms]

    def position(self, coin):
        return self.pos.get(coin, [0.0, 0.0])[0]

    def mid(self, coin):
        b = self.bar(coin, self.cur - E.DAY_MS)   # cycle at 00:00 of cur: the close of the day that just ended
        if b is None:   # delisted: its last close
            ts, a = self.bars[coin]
            i = bisect.bisect_left(ts, self.cur) - 1
            return float(a[i][3]) if i >= 0 else None
        return float(b[3])

    def best_ask(self, coin):
        return self.mid(coin)

    def equity(self):
        unreal = sum(sz * (self.mid(c) or px) - sz * px for c, (sz, px) in self.pos.items() if sz > 0)
        return POT + self.realized + unreal

    def place_bid(self, coin, sz, px, tif, cid):
        if self.sizing == "fill":
            b = self.bar(coin, self.cur)
            usd = min(E.P.CAP_USD, 0.01 * b[4] * b[3]) if b is not None else 0.0
            sz = usd / px
        rule = "389" if cid == E.cloid(E.day_str(self.cur), coin, "389") else "522"
        self.orders[self.next_oid] = {"coin": coin, "sz": sz, "px": px, "cloid": cid, "rule": rule}
        self.next_oid += 1
        return {"status": "resting"}

    def sell_ioc(self, coin, sz, px):
        held, avg = self.pos.get(coin, [0.0, 0.0])
        sz = min(sz, held)
        exit_px = self.mid(coin)
        if not self.has_bar(coin, self.cur - E.DAY_MS):
            self.delisted_exits += 1
        self.realized += sz * (exit_px - avg)
        self.pos[coin] = [held - sz, avg]
        return sz

    # --- the day's trading
    def trade_day(self):
        """Fill resting bids against the bar of day `cur` (harsh terms), applying the margin and both-fill modes."""
        hits = []
        for oid, o in list(self.orders.items()):
            b = self.bar(o["coin"], self.cur)
            if b is not None and b[2] <= o["px"] * (1 - THR):
                hits.append((oid, o, min(o["px"], b[0])))
        if self.both == "engine":   # the engine counts a coin-day where both fill as #522 only
            deep = {o["coin"] for _, o, _ in hits if o["rule"] == "522"}
            hits = [h for h in hits if not (h[1]["rule"] == "389" and h[1]["coin"] in deep)]
        if self.margin == "engine":  # pro rata on the day's fills, carried lots ignored
            tot = sum(o["sz"] * o["px"] for _, o, _ in hits)
            scale = min(1.0, POT / tot) if tot > 0 else 1.0
            # engine semantics: the bid-sized dollar amount is invested at the fill price
            take = [(oid, o, fp, o["sz"] * o["px"] / fp * scale) for oid, o, fp in hits]
        else:                        # v2 watcher: first come first served (random order) until must_stop cancels the rest
            s = E.Settings(pot=POT)
            open_ = sum(sz * px for sz, px in self.pos.values() if sz > 0)
            filled, take = 0.0, []
            largest = max((o["sz"] * o["px"] for o in self.orders.values()), default=0.0)
            stop = E.must_stop(filled, open_, largest, s)
            for k in self.rng.permutation(len(hits)):
                if stop:
                    break
                oid, o, fp = hits[k]
                n = o["sz"] * fp
                filled += n
                open_ += n
                take.append((oid, o, fp, o["sz"]))
                self.orders.pop(oid, None)
                largest = max((x["sz"] * x["px"] for x in self.orders.values()), default=0.0)
                stop = E.must_stop(filled, open_, largest, s)
            if stop:
                self.orders.clear()
                self.capacity_days += 1
        for oid, o, fp, sz in take:
            self.orders.pop(oid, None)
            fee = sz * (fp if self.margin == "engine" else o["px"]) * COST   # costs x 3 on the dollar amount bid
            self.realized -= fee
            self.cost_paid += fee
            held, avg = self.pos.get(o["coin"], [0.0, 0.0])
            self.pos[o["coin"]] = [held + sz, (held * avg + sz * fp) / (held + sz)]
            self.fills.append({"coin": o["coin"], "px": fp, "sz": sz, "side": "B", "cloid": o["cloid"],
                               "time": self.cur + 3_600_000, "rule": o["rule"]})


def replay(cd, *, sizing="prev", margin="live", both="live", rounding=True, min_usd=E.P.MIN_ORDER_USD, kill=E.KILL_USD,
           drop_delisted=False, rules=("389", "522")):
    ex = Paper(cd, sizing=sizing, margin=margin, both=both)
    if drop_delisted:   # reproduction mode only: the engine drops #522 fills with no next bar (look-ahead allowed here)
        orig = ex.trade_day

        def trade_day():
            orig()
            nxt = ex.cur + E.DAY_MS
            for f in [f for f in ex.fills if f["time"] == ex.cur + 3_600_000 and f["rule"] == "522"]:
                if not ex.has_bar(f["coin"], nxt):
                    ex.fills.remove(f)
                    held, avg = ex.pos[f["coin"]]
                    ex.pos[f["coin"]] = [held - f["sz"], avg]
                    fee = f["sz"] * f["px"] * COST
                    ex.realized += fee
        ex.trade_day = trade_day
    st, s = E.State(), E.Settings(pot=POT, kill_usd=kill, round_prices=rounding, min_order_usd=min_usd, rules=rules)
    j = E.Journal(None)
    daily = []
    day = int(LO.value // 10**6)
    end = int((HI + pd.Timedelta(days=3)).value // 10**6)
    while day <= end:
        ex.cur = day
        st = E.cycle(ex, st, day, s, j)
        ex.trade_day()
        daily.append((day, ex.equity()))
        day += E.DAY_MS
    fills = [f for f in ex.fills if LO.value // 10**6 <= f["time"] <= HI.value // 10**6 + E.DAY_MS]
    eq = pd.Series([e for _, e in daily], index=pd.to_datetime([d for d, _ in daily], unit="ms"))
    killed = next((r for r in j.rows if r["event"] == "killed"), None)
    return {"usd": ex.realized / R13.YRS, "fills": len(fills), "fill_keys": {(f["coin"], f["time"] // E.DAY_MS) for f in fills},
            "capacity_days": ex.capacity_days, "eq": eq, "killed": killed, "delisted_exits": ex.delisted_exits,
            "incomplete": sum(r["event"] == "exit_incomplete" for r in j.rows),
            "bids": sum(r["event"] == "bid" for r in j.rows)}


def main_v3(hl, cd):
    """Addendum v3: the #522-only program against the #522-alone engine book."""
    b = R13.fills(hl, "522", R9.HL_COST)
    b = b[(b["day"] >= LO) & (b["day"] <= HI) & ~b["delisted"]]
    eng = R13.usd(b)
    print(f"#522 alone, engine (harsh, $15K pot, {LO.date()}..{HI.date()}): fills {len(b)}, ${eng:,.0f}/yr")
    r0 = replay(cd, sizing="fill", margin="engine", both="engine", rounding=False, min_usd=0.0, kill=1e18, drop_delisted=True,
                rules=("522",))
    print(f"Executor --rules 522, every deviation OFF (reproduction): fills {r0['fills']}, ${r0['usd']:,.0f}/yr ({r0['usd'] / eng:.1%})")
    r = replay(cd, rules=("522",))
    eq = r["eq"]
    mon = eq.resample("ME").last().diff().dropna()
    yr = eq.resample("YE").last().diff()
    yr.iloc[0] = eq.resample("YE").last().iloc[0] - POT
    print(f"Executor --rules 522, live program (all deviations on, kill switch ${E.KILL_USD:,.0f}): fills {r['fills']}, "
          f"${r['usd']:,.0f}/yr ({r['usd'] / eng:.1%} of engine); capacity reached on {r['capacity_days']} days; worst month "
          f"${mon.min():,.0f}; largest drawdown ${(eq - eq.cummax()).min():,.0f}; killed: "
          f"{r['killed']['equity'] if r['killed'] else 'never'}")
    print("   by calendar year (equity change): " + ", ".join(f"{d.year} ${v:,.0f}" for d, v in yr.items()))
    print(f"VERDICT {'FAITHFUL' if r['usd'] >= 0.8 * eng else 'NOT FAITHFUL'} (bar >= 80% of the #522-alone engine book)")


def main():
    hl = WK.load_hl("uncharted_385_candles", "coin")
    cd = hl[["coin", "t", "o", "h", "l", "c", "v"]]
    if "--v3" in sys.argv:
        return main_v3(hl, cd)
    f = R13.book(hl, R9.HL_COST)
    base = f[~f["delisted"]]
    eng = R13.usd(base)
    print(f"Engine (R13 book, harsh, $15K pot, {LO.date()}..{HI.date()}): fills {len(base)}, ${eng:,.0f}/yr")
    eng_mode = dict(sizing="fill", margin="engine", both="engine", rounding=False, min_usd=0.0, kill=1e18, drop_delisted=True)
    r0 = replay(cd, **eng_mode)
    print(f"\nExecutor, every deviation OFF (reproduction): fills {r0['fills']}, ${r0['usd']:,.0f}/yr "
          f"({r0['usd'] / eng:.1%} of engine); bids placed {r0['bids']:,}")
    first = hl.groupby("coin")["day"].min()
    miss = [(c, d) for c, d in zip(base["coin"], base["day"]) if (c, d.value // 10**9 // 86400) not in r0["fill_keys"]]
    age = pd.Series([(d - first[c]).days for c, d in miss])
    print(f"   engine fills the executor does not take: {len(miss)}; of them listed < 32 days before the fill: "
          f"{int((age < 32).sum())}; other {int((age >= 32).sum())}")
    print("\nEach live deviation alone (others off):")
    for label, kw in (("previous-day sizing", dict(sizing="prev")), ("both bids fill on deep days (each lot its own exit)", dict(both="live")),
                      ("capacity: watcher, 1 pot new a day + 2 pots open, first come first served", dict(margin="live")),
                      ("price rounding (5 significant figures, down)", dict(rounding=True)),
                      ("$10 minimum order", dict(min_usd=E.P.MIN_ORDER_USD)),
                      ("delisted #522 holds kept (exit at last close)", dict(drop_delisted=False))):
        r = replay(cd, **{**eng_mode, **kw})
        print(f"   {label}: fills {r['fills']}, ${r['usd']:,.0f}/yr ({r['usd'] / eng:.1%}; change ${r['usd'] - r0['usd']:+,.0f})")
    print("\nLive program (all deviations on):")
    for kill, label in ((1e18, "kill switch off"), (E.KILL_USD, f"kill switch ${E.KILL_USD:,.0f}")):
        r = replay(cd, kill=kill)
        eq = r["eq"]
        dd = (eq - eq.cummax()).min()
        mon = eq.resample("ME").last().diff().dropna()
        print(f"   {label}: fills {r['fills']}, ${r['usd']:,.0f}/yr ({r['usd'] / eng:.1%} of engine); capacity reached on "
              f"{r['capacity_days']} days; worst month "
              f"${mon.min():,.0f}; largest drawdown ${dd:,.0f}; exits at a delisted coin's last close {r['delisted_exits']}; "
              f"incomplete exits {r['incomplete']}; killed: {r['killed']['equity'] if r['killed'] else 'never'}")
        if kill != 1e18:
            live = r
    ok = live["usd"] >= 0.8 * eng and live["usd"] >= 10_000
    print(f"\nVERDICT {'PASS' if ok else 'FAIL'} (live program with kill switch: ${live['usd']:,.0f}/yr = "
          f"{live['usd'] / eng:.1%} of engine; bar >= 80% and >= $10,000)")


if __name__ == "__main__":
    main()
