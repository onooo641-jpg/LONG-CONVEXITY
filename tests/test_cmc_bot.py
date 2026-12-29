"""CMCBOT test B: the CMC bot when things go wrong (docs/PREREG_CMCBOT_20261227.md)."""
import json
import random
import sys
from pathlib import Path

try:
    import pytest
except ImportError:                                    # cmc_http.py uses the prices only
    class pytest:  # noqa: N801
        class mark:
            parametrize = staticmethod(lambda *a, **k: lambda f: f)

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "00_JX_START_HERE" / "cmc_pc"), str(ROOT / "tests")]
sys.dont_write_bytecode = True
import bot as B  # noqa: E402
import cmc_fake as FK  # noqa: E402

DAY = "2026-12-14"                                     # a Monday
P = 25_000.0


def days_before(n=30):
    from datetime import datetime, timedelta
    d, out = datetime.strptime(DAY, "%Y-%m-%d"), []
    while len(out) < n:
        d -= timedelta(days=1)
        if d.weekday() < 5:
            out.append(d.strftime("%Y-%m-%d"))
    return out[::-1]


def make(path="up", clean=True):
    """20 quiet days with a 400-point range (stop = 50), then DAY: +60 points in the first six minutes, then path"""
    bars = []
    for k in days_before():
        for m in range(560, 960):
            hi, lo = (P + 200, P - 200) if m == 700 else (P + 5, P - 5)
            bars.append((B.at(k, m), P, hi, lo, P))
    for m in range(560, 1000):
        if m < 570:
            o = c = P
        elif m <= 575:
            o, c = P + 10 * (m - 570), P + 10 * (m - 569)
        else:
            o = bars[-1][4]
            c = {"up": o + 4, "down": o - 3, "flat": P + 60 + (m % 2)}[path]
        w = 120 if m == 572 and not clean else 1
        bars.append((B.at(DAY, m), o, max(o, c) + 1, min(o, c) - w, c))
    return bars


UP, DOWN, FLAT_, MESSY = make(), make("down"), make("flat"), make("up", False)


def start(tmp, bars=FLAT_, m=552, stage="challenge", size=10_000, fake=None, **kw):
    clock = FK.SimClock(B.at(DAY, m))
    f = fake or FK.Fake(clock, bars, balance=kw.pop("balance", float(size)), **kw)
    f.clock = clock
    f.seen = clock.t
    (tmp / "cmc_config.json").write_text(json.dumps(dict(stage=stage, size=size, quiet=True)))
    return f, B.Bot(str(tmp), send=f, clock=clock, early={}, journals=[])


def closed_by(f):
    return B.minute(f.done[-1]["closeTime"] / 1000)


def test_normal_day(tmp_path):
    f, b = start(tmp_path)
    assert "trade closed" in b.tonight()
    (t, o, x), = f.log
    assert B.minute(t) == 576 and t % 60 < 10 and o["side"] == "BUY" and o["volume"] == 4.0        # 2% of 10,000 / 50 points
    assert o["slPrice"] == P + 60 - 50 and o["tpPrice"] < P + 60 + 400                               # the target is cut to the pass
    assert not f.open and closed_by(f) == 956 and f.over == 0
    assert b.run(any_hour=True) == "tonight is already decided" and len(f.log) == 1


def test_stop_target_and_messy(tmp_path):
    f, b = start(tmp_path, DOWN)
    b.tonight()
    assert f.done[-1]["closeReason"] == "STOP_LOSS" and -215 < f.balance - 10_000 < -200
    for stage, bars, risk in (("funded", MESSY, .75), ("paid", MESSY, 0), ("paid", UP, 2.4), ("challenge", MESSY, 0)):
        d = tmp_path / (stage + str(risk))
        d.mkdir()
        f, b = start(d, bars, stage=stage)
        b.tonight()
        assert [round(o["volume"] * 50 / 100, 2) for _, o, _ in f.log] == ([risk] if risk else [])
        if risk == 2.4:
            assert f.done[-1]["closeReason"] == "TAKE_PROFIT"


def test_risk_table():
    r = lambda p, c, s=10_000, st="challenge": B.risk_pct(s, st, p, c)  # noqa: E731
    assert [r(p, .5) for p in (-.03, -.01, 0, .06)] == [2] * 4
    assert [r(p, .49) for p in (-.03, -.01, 0, .049, .05)] == [0, 0, 0, 0, 1.5]
    assert r(-.03, .1, 100_000) == r(.06, .9, 100_000) == 1.3
    from scripts import firms_rules_20261225 as R
    src = Path(R.__file__).read_text()
    assert "CMC" in src


@pytest.mark.parametrize("fault", ["lost", 500, 503, 429, "down"])
def test_order_answer_fails_once_or_often(tmp_path, fault):
    for times in (1, 3, 99):
        d = tmp_path / f"n{times}"
        d.mkdir()
        f, b = start(d)
        n = [0]

        def hit(method, path, fk):
            if method == "POST" and path.endswith("/positions") and n[0] < times:
                n[0] += 1
                return fault
        f.fault = hit
        b.tonight()
        assert len(f.log) <= 1 and not f.open
        if times <= 3 or fault == "lost":
            assert len(f.log) == 1 and f.done[-1]["slPrice"] is not None


def test_restart_at_any_minute(tmp_path):
    class Off(Exception):
        pass
    for cut in (553, 575, 576.02, 576.05, 576.1, 577, 600, 700, 955, 957):
        for back in (.2, 5, 400):
            d = tmp_path / f"{cut}_{back}"
            d.mkdir()
            f, b = start(d)

            def off(method, path, fk, end=B.at(DAY, 0) + cut * 60):
                if fk.clock.now() >= end:
                    raise Off
            f.fault = off
            try:
                b.tonight()
            except Off:
                pass
            f.fault = None
            again = B.Bot(str(d), send=f, clock=FK.SimClock(f.clock.t + back * 60), early={}, journals=[])
            f.clock = again.clock
            again.run(any_hour=True)
            assert len(f.log) <= 1 and not f.open, (cut, back)
            if cut < 957 and back < 5 and cut != 576.02 and cut != 576.05:
                assert len(f.log) == 1, (cut, back)


def test_stop_missing_is_repaired(tmp_path):
    f, b = start(tmp_path)
    f.drop_stop = True
    seen = []

    def look(method, path, fk):
        if method == "PATCH":
            seen.append(fk.clock.now() - fk.log[0][0])
    f.fault = look
    b.tonight()
    assert len(seen) == 1 and seen[0] < 5 and f.done[-1]["slPrice"] == P + 10


def test_stop_refused_closes(tmp_path):
    f, b = start(tmp_path)
    f.drop_stop = True
    f.fault = lambda m, p, fk: 400 if m == "PATCH" else None
    b.tonight()
    assert len(f.done) == 1 and f.done[0]["closeTime"] / 1000 - f.log[0][0] < 10


def test_wrong_contract_size_closes_and_halts(tmp_path):
    f, b = start(tmp_path, UP, true_point=3.0)
    b.tonight()
    assert f.done[0]["closeTime"] / 1000 - f.log[0][0] < 125 and "3.00 times" in b.state["halt"]


def test_prices_and_market(tmp_path):
    for name, kw, m, words in (("spread", dict(spread=7.0), 552, "spread"), ("late", {}, 581, "not the right hour"), ("late2", {}, 578.2, "trade closed"),
                               ("lot", dict(vmin=50.0, step=1.0), 552, "smallest lot")):
        d = tmp_path / name
        d.mkdir()
        f, b = start(d, **kw)
        f.clock.t = B.at(DAY, 0) + m * 60
        assert words in b.tonight(), name
        assert len(f.log) == (name == "late2")
    holiday = [x for x in FLAT_ if B.ny(x[0]).strftime("%Y-%m-%d") != DAY]
    d = tmp_path / "holiday"
    d.mkdir()
    f, b = start(d, holiday)
    assert "no 09:30 candle" in b.tonight() and not f.log


def test_close_refused_and_offline(tmp_path):
    n = [0]
    f, b = start(tmp_path)

    def no(method, path, fk):
        if path.endswith("/close") and n[0] < 5:
            n[0] += 1
            return 409
    f.fault = no
    b.tonight()
    assert not f.open and closed_by(f) == 956
    d = tmp_path / "off"
    d.mkdir()
    f, b = start(d)
    f.fault = lambda m, p, fk: "down" if 560 <= B.minute(fk.clock.now()) < 570 or 600 <= B.minute(fk.clock.now()) < 800 else None
    b.tonight()
    assert len(f.log) == 1 and not f.open and closed_by(f) == 956


def test_offline_at_start_and_bad_key(tmp_path):
    f, b = start(tmp_path)
    f.fault = lambda m, p, fk: "down" if B.minute(fk.clock.now()) < 577 else None
    b.tonight()
    assert len(f.log) == 1 and B.minute(f.log[0][0]) <= 579
    d = tmp_path / "key"
    d.mkdir()
    f, b = start(d)
    f.fault = lambda m, p, fk: 401
    with pytest.raises(B.ApiError):
        b.tonight()


def test_forming_and_late_candles(tmp_path):
    for delay in (0, 2.0, 10.0):
        d = tmp_path / str(delay)
        d.mkdir()
        f, b = start(d)
        f.candle_delay = delay
        b.tonight()
        assert f.log[0][1]["slPrice"] == P + 10 and f.log[0][1]["volume"] == 4.0


def test_comment_removed_by_platform(tmp_path):
    f, b = start(tmp_path)
    f.strip_comment = True
    assert "trade closed" in b.tonight() and not f.open and closed_by(f) == 956


def test_left_open_overnight_is_closed_first(tmp_path):
    f, b = start(tmp_path)
    b.run()
    p = dict(f.done[0], id="old", openTime=int(B.at(days_before()[-1], 576) * 1000))
    d = tmp_path / "x"
    d.mkdir()
    f, b = start(d)
    f.open.append({k: p[k] for k in ("id", "symbol", "side", "volume", "openTime", "openPrice", "slPrice", "tpPrice", "comment")} | dict(slPrice=1.0, tpPrice=99_999.0))
    b.tonight()
    assert not f.open and len(f.log) == 1 and len(f.done) == 2


def test_pass_days_and_payout_stage(tmp_path):
    f, b = start(tmp_path, balance=11_030.0)
    b.tonight()
    assert f.log[0][1]["volume"] == .01                                                              # target reached, days missing: smallest size
    f.done += [dict(f.done[0], id=str(i), openTime=f.done[0]["openTime"] - i * 86_400_000, closeTime=f.done[0]["closeTime"] - i * 86_400_000) for i in (1, 2, 3)][:3]
    f.created -= 10 * 86400
    b.state = {}
    f.clock.t = B.at(DAY, 552)
    assert "PASSED" in b.run() and len(f.log) == 1
    d = tmp_path / "paid"
    d.mkdir()
    f, b = start(d, UP, stage="funded")
    f.book.append(dict(id="w", type="WITHDRAWAL", amount=-400, timestamp=int(f.clock.t * 1000) - 5, comment=""))
    b.tonight()
    assert f.log[0][1]["volume"] == 4.8 and json.loads((d / "cmc_config.json").read_text())["stage"] == "paid"


def test_classic_two_phases(tmp_path):
    """SAMEFIRM: 8%, two evenings without a trade, then 5% from the balance of that evening; 2.4% on every morning, also messy ones"""
    f, b = start(tmp_path, MESSY)
    b.cfg["programme"] = "classic"
    b.tonight()
    assert f.log[0][1]["volume"] == 4.8 and f.log[0][1]["tpPrice"] < P + 60 + 400                       # 2.4% of 10,000 / 50 points; the target is cut to 8% (and 0.3% spare)
    a = dict(createTime=int((f.clock.t - 10 * 86400) * 1000))
    assert b.phase(a, 10_900.0, 10_000, "2026-12-15")[3] is None                                        # target reached, only one trading day: goes on (smallest size)
    one = f.done[0]
    f.done += [dict(one, id=str(i), openTime=one["openTime"] - i * 86_400_000, closeTime=one["closeTime"] - i * 86_400_000) for i in (1, 2)]
    for day in ("2026-12-15", "2026-12-15", "2026-12-16"):                                              # asked twice on one evening counts once
        n, base, _, why = b.phase(a, 10_900.0, 10_000, day)
        assert (n, base) == (1, 10_000) and "PHASE 1 PASSED" in why
    f.clock.t += 86400                                                                                  # the third evening
    n, base, since, why = b.phase(a, 10_900.0, 10_000, "2026-12-17")
    assert (n, base, why) == (2, 10_900.0, None) and since == int(f.clock.t)
    assert b.phase(a, 10_700.0, 10_000, "2026-12-18")[:3] == (2, 10_900.0, since) and b.days(since) == 0      # days of phase 1 don't count again
    b.state = dict(phase=dict(n=1, waited=["2026-12-15"]))                                              # CMC starts phase 2 from a fresh balance: no longer a wait, no second 8%
    assert b.phase(a, 10_000.0, 10_000, "2026-12-16")[:2] == (2, 10_000.0)
    assert B.band(.03, "classic", 2) == 3 and B.band(.03, "classic", 1) == 2 and B.risk_pct(10_000, "funded", 0, .2, "classic") == 1.0
    d = tmp_path / "two"
    d.mkdir()
    f, b = start(d, balance=11_300.0)                                                                   # phase 2 from 10,900: 11,400 is needed plus 0.3% spare
    b.cfg["programme"], b.state["phase"] = "classic", dict(n=2, start=10_900.0, since=int(f.clock.t) - 86400)
    b.tonight()
    o = f.log[0][1]
    assert o["volume"] == 4.8 and 130 < (o["tpPrice"] - f.done[0]["openPrice"]) * o["volume"] < 145
    f, b = start(d, balance=11_430.0)
    b.cfg["programme"], b.state = "classic", dict(phase=dict(n=2, start=10_900.0, since=int(f.clock.t) - 86400))
    b.tonight()
    assert f.log[0][1]["volume"] == .01                                                                 # target reached, days missing
    f.done += [dict(f.done[0], id=str(i), openTime=f.done[0]["openTime"] - i * 86_400_000, closeTime=f.done[0]["closeTime"] - i * 86_400_000) for i in (1, 2, 3)]
    b.state = dict(phase=dict(n=2, start=10_900.0, since=int(f.clock.t) - 9 * 86400))
    f.clock.t = B.at(DAY, 552)
    assert "PASSED" in b.run() and len(f.log) == 1


def test_no_minimum_days(tmp_path):
    """EXTRAS (29 Dec): an account bought with "No Minimum Trading Days" is passed at the target, without the small trades that fill missing days"""
    f, b = start(tmp_path, balance=10_830.0)
    b.cfg.update(programme="classic", nodays=True)
    a = dict(createTime=int((f.clock.t - 86400) * 1000))
    assert "PHASE 1 PASSED" in b.phase(a, 10_830.0, 10_000, "2026-12-15")[3]                            # no trading day yet needed
    b.state = {}
    assert "PHASE 1 PASSED" in b.tonight() and not f.log
    d = tmp_path / "goal"
    d.mkdir()
    f, b = start(d, balance=10_700.0)
    b.cfg.update(programme="classic", nodays=True)
    b.tonight()
    o = f.log[0][1]
    assert o["volume"] == 4.8 and 105 < (o["tpPrice"] - f.done[0]["openPrice"]) * o["volume"] < 115      # $100, 0.05% and costs; with days missing it would be about $136
    d = tmp_path / "two"
    d.mkdir()
    f, b = start(d, balance=11_430.0)
    b.cfg.update(programme="classic", nodays=True)
    b.state = dict(phase=dict(n=2, start=10_900.0, since=int(f.clock.t) - 86400))
    assert "PASSED" in b.tonight() and not f.log


def test_setup_again_keeps_the_phase(tmp_path, monkeypatch, capsys):
    """START a second time on the same account goes on where it was; a new account starts at phase 1; a 19% winner doesn't confuse the size"""
    f, b = start(tmp_path, balance=11_900.0)
    f.clock.shift = 0.0
    monkeypatch.setattr(B, "__file__", str(tmp_path / "bot.py"))
    monkeypatch.setattr(B, "Http", lambda token, base: f)
    monkeypatch.setattr(B, "Clock", type("Clock", (), {"__new__": lambda c: f.clock}))
    (tmp_path / "cmc_key.txt").write_text("x" * 40)
    state = lambda: json.loads((tmp_path / "cmc_state.json").read_text())  # noqa: E731
    cfg = lambda: json.loads((tmp_path / "cmc_config.json").read_text())  # noqa: E731

    def go(*a):
        f.clock.t += 120                                                                                # CMC counts requests per minute
        return B.main(["setup", *a])

    assert go("challenge", "classic") == 0
    assert (cfg()["programme"], cfg()["size"], state().get("phase")) == ("classic", 10_000, None)
    (tmp_path / "cmc_state.json").write_text(json.dumps(dict(state(), phase=dict(n=2, start=10_900.0, since=5), trades=7)))
    assert go("challenge", "classic") == 0 and state()["phase"]["start"] == 10_900.0 and state()["trades"] == 7
    assert go("challenge", "classic", "2") == 0 and state()["phase"]["start"] == 10_900.0
    f.created -= 86400                                                                                  # another account
    assert go("challenge", "classic", "2") == 0 and state()["phase"] == {"n": 2} and "trades" not in state()
    assert go("challenge", "classic") == 0 and state()["phase"] == {"n": 2}
    assert go("challenge", "classic", "1") == 0 and "phase" not in state()               # the answer to START's question counts
    assert go("challenge", "classic", "1", "nodays") == 0 and cfg()["nodays"] is True
    assert go("challenge", "classic", "1", "") == 0 and cfg()["nodays"] is False
    assert go("challenge") == 0 and cfg()["programme"] == "direct"
    f.balance = 100_000.0
    assert go("challenge", "classic") == 1 and "Classic is tested" in capsys.readouterr().out


def test_paused_other_bot_and_symbols(tmp_path):
    f, b = start(tmp_path)
    f.right = "CLOSE_ONLY"
    with pytest.raises(B.Stop):
        b.tonight()
    d = tmp_path / "j"
    d.mkdir()
    f, b = start(d)
    j = d / "opening_drive_journal.csv"
    k = DAY.replace("-", ".")
    j.write_text(f"x,{k} 09:36:00,FundingPips,signal,a,b,c,-1,z\nx,{k} 09:36:01,FundingPips,entry,ok,1,2,3,4\n")
    b.journals = [str(j)]
    assert "opposite" in b.tonight() and not f.log
    d = tmp_path / "s"
    d.mkdir()
    f, b = start(d)
    f.extra = [dict(symbol="NDAQ100.fut", alias="US NDAQ 100 Mar", terminationType="EXPIRATION")]
    assert b.symbol()["name"] == "NDAQ100.cmc"
    f.extra = [dict(symbol="NDAQ100.x")]
    with pytest.raises(B.Stop):
        b.symbol()


def test_big_account_splits_orders_and_leverage(tmp_path):
    f, b = start(tmp_path, size=100_000, vmax=10.0)
    b.tonight()
    assert [o["volume"] for _, o, _ in f.log] == [10.0, 10.0, 6.0] and not f.open and len(f.done) == 3   # 1.3% of 100,000 / 50
    d = tmp_path / "lev"
    d.mkdir()
    f, b = start(d, lev=10)
    b.tonight()
    assert 1.8 < f.log[0][1]["volume"] <= .48 * 10 * 10_000 / 25_061


def test_five_minute_history_and_too_little(tmp_path):
    f, b = start(tmp_path)
    f.m1_from = B.at(days_before()[-5], 0)
    b.tonight()
    assert f.log[0][1]["volume"] == 4.0
    d = tmp_path / "few"
    d.mkdir()
    f, b = start(d, [x for x in FLAT_ if x[0] > B.at(days_before()[-15], 0)])
    with pytest.raises(B.Stop):
        b.tonight()


def test_random_faults(tmp_path):
    rnd = random.Random(7)
    for i in range(60):
        d = tmp_path / str(i)
        d.mkdir()
        f, b = start(d, rnd.choice((UP, DOWN, FLAT_)))
        rate = rnd.choice((.05, .2, .4))
        f.fault = lambda m, p, fk: rnd.choice(("lost", "down", 500, 503, 429)) if rnd.random() < rate and B.minute(fk.clock.now()) < 1000 else None  # noqa: B023
        try:
            b.tonight()
        except B.ApiError:
            f.fault = None
            f.clock.t += 60
            B.Bot(str(d), send=f, clock=f.clock, early={}, journals=[]).run(any_hour=True)
        assert len(f.log) <= 1 and not f.open and f.over == 0, i
        assert all(p["slPrice"] is not None for p in f.done)
        assert not f.done or closed_by(f) <= 960


def test_wrong_pc_clock(tmp_path):
    for wrong in (-86_400 * 13, -3 * 3600, -40, 45, 7200):
        d = tmp_path / str(wrong)
        d.mkdir()
        f, b = start(d)

        class Pc(FK.SimClock):                                                                       # the PC's clock is wrong until the first answer
            shift = wrong

            def now(self):
                return f.clock.t + self.shift

            def sleep(self, s):
                f.clock.sleep(s)

            def learn(self, _):
                self.shift = 0
        b.clock = b.api.clock = Pc(0)

        def send(*a):
            s, h, raw = f(*a)
            return s, {**h, "Date": "x"}, raw
        b.api.send = send
        b.tonight()
        assert len(f.log) == 1 and B.minute(f.log[0][0]) == 576 and closed_by(f) == 956, wrong


def test_guard_takes_over(tmp_path):
    f, b = start(tmp_path, m=700)
    assert b.needed()                                                                                # nothing decided today: looks once
    assert b.run() == "not the right hour"
    f, b = start(tmp_path)

    def off(m, p, fk):
        if fk.clock.now() > B.at(DAY, 600):
            raise KeyError("PC switched off")
    f.fault = off
    with pytest.raises(KeyError):
        b.tonight()
    f.fault = None
    g = B.Bot(str(tmp_path), send=f, clock=f.clock, early={}, journals=[])
    assert g.needed() and "trade closed" in g.tonight() and len(f.log) == 1 and closed_by(f) == 956 and not g.needed()


def test_new_york_time():
    from zoneinfo import ZoneInfo
    from datetime import datetime
    for t in range(1_704_067_200, 1_893_456_000, 7 * 3600 + 1800):
        x = datetime.fromtimestamp(t, ZoneInfo("America/New_York"))
        assert B.ny(t) == x.replace(tzinfo=None)
        if x.hour > 3:
            assert B.at(x.strftime("%Y-%m-%d"), x.hour * 60 + x.minute) == t // 60 * 60


def test_key_never_written(tmp_path, monkeypatch, capsys):
    (tmp_path / "cmc_key.txt").write_text("SECRET-TOKEN")
    b = B.Bot(str(tmp_path), clock=FK.SimClock(B.at(DAY, 552)), early={}, journals=[])
    assert b.api.send.base == "https://trader-api.match-trader.com"
    b.log("x")
    b.keep(a=1)
    assert "SECRET" not in capsys.readouterr().out + "".join(p.read_text() for p in tmp_path.iterdir() if p.name != "cmc_key.txt" and p.is_file())
