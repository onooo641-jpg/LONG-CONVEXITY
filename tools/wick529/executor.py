"""#529 executor: places, exits and cancels the daily wick bids (rules: docs/PREREG_BATCH_WK2_20261128.md; design and replay:
docs/PREREG_529_EXECUTOR_20261201.md). DRY RUN by default: it reads Hyperliquid's public data and journals what it would do.

One cycle per UTC day, run just after 00:00 UTC (a missed day is caught up by the next run):
  1. cancel every bid of ours still resting (no more fills can arrive for the day that just closed);
  2. turn yesterday's fills of our bids into lots, each with its exit day:
        #389 fill -> exits at the close of its fill day (this cycle);
        #522 fill -> exits at the next day's close (next cycle);
        every lot keeps its own rule's exit, also when both bids of a coin filled (v2 addendum);
  3. close every lot whose exit is due (reduce-only IOC sell), at most the position actually held;
  4. kill switch: no new bids once equity is more than --kill-usd ($7,500) below the starting equity (exits continue);
  5. plan the day with the planner's own rule code, round to Hyperliquid's tick and size rules, drop orders under $10;
  6. place the bids: post-only (ALO), or a plain limit (GTC) if the bid is at or above the best ask already;
  7. journal every step (JSON lines) and save the state (lots, starting equity, our order ids).

Capacity, as the engine counts it (v2 addendum): at most one pot of NEW fills a day and two pots open in all. With --watch the
program stays up after the cycle and, every --poll-s seconds, cancels the day's remaining bids once the filled notional plus the
largest remaining bid would break either limit (`must_stop`). Hard backstop: run the account at 2x leverage on the pot's equity.

Order ids are deterministic (day, coin, rule), so a second run on the same day places nothing twice.

LIVE (--live) is for Jx's own machine only, after the forward test (N10, 2027-01-26) and Jx's decision. It needs the
hyperliquid-python-sdk package and HL_SECRET_KEY (an API wallet key) and HL_ACCOUNT in the environment, plus the file named by
--approval containing the word APPROVED. Keys are never written anywhere by this program; never commit them.

    uv run python tools/wick529/executor.py                      # dry run for today, state in data/wick529/
    uv run python tools/wick529/executor.py --day 2026-12-05     # dry run for a given day
"""
from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import math
import os
import sys
import time
from pathlib import Path
from typing import Any, Protocol

sys.path.insert(0, str(Path(__file__).resolve().parent))
import planner as P  # noqa: E402

DAY_MS = 86_400_000
KILL_USD = 7500.0          # worst start-to-trough loss, Binance 2020-26 stress (PREREG_529_START_RISK: -$7,423); v2 addendum
EXIT_SLIPPAGE = 0.05       # IOC exit limit at mid x (1 - 5%): a marketable sell that still refuses a broken book
EXIT_TRIES = 3


def day_str(day_ms: int) -> str:
    return time.strftime("%Y-%m-%d", time.gmtime(day_ms / 1000))


def day_ms_of(s: str) -> int:
    return int(time.mktime(time.strptime(s, "%Y-%m-%d")) - time.timezone) * 1000


def cloid(day: str, coin: str, rule: str) -> str:
    """Hyperliquid client order id: 0x + 32 hex digits, deterministic per (day, coin, rule)."""
    return "0x" + hashlib.sha256(f"529|{day}|{coin}|{rule}".encode()).hexdigest()[:32]


def round_px(px: float, sz_decimals: int | None, *, down: bool = True) -> float:
    """Hyperliquid perp prices: at most 5 significant figures and at most (6 - szDecimals) decimals; integers always allowed.
    Bids round DOWN (a slightly deeper bid, never a shallower one)."""
    if px <= 0:
        return 0.0
    if px >= 1e5:
        return float(math.floor(px) if down else math.ceil(px))
    sig = 5 - int(math.floor(math.log10(px))) - 1
    dec = sig if sz_decimals is None else min(sig, 6 - sz_decimals)
    dec = max(dec, 0)
    f = 10 ** dec
    v = math.floor(px * f + 1e-9) / f if down else math.ceil(px * f - 1e-9) / f
    return round(v, dec)


def round_sz(sz: float, sz_decimals: int | None) -> float:
    if sz_decimals is None:
        return sz
    f = 10 ** sz_decimals
    return math.floor(sz * f + 1e-9) / f


@dataclasses.dataclass
class Lot:
    coin: str
    size: float          # coin units, long
    entry_px: float
    rule: str            # "389" or "522"
    fill_day: str
    exit_day: str


class Exchange(Protocol):
    def universe(self) -> list[dict[str, Any]]: ...                 # [{"name", "szDecimals"}], live perps only
    def daily_bars(self, coin: str, day_ms: int) -> list[tuple]: ...  # completed (t,o,h,l,c,v_base) before day_ms, oldest first
    def open_orders(self) -> list[dict[str, Any]]: ...              # [{"coin","oid","cloid"}]
    def cancel(self, coin: str, oid: Any) -> None: ...
    def fills_since(self, start_ms: int) -> list[dict[str, Any]]: ...  # [{"coin","px","sz","side":"B"|"A","cloid","time"}]
    def position(self, coin: str) -> float: ...                     # signed size held
    def equity(self) -> float: ...
    def best_ask(self, coin: str) -> float | None: ...
    def mid(self, coin: str) -> float | None: ...
    def place_bid(self, coin: str, sz: float, px: float, tif: str, cid: str) -> dict[str, Any]: ...  # {"status": resting|filled|error}
    def sell_ioc(self, coin: str, sz: float, px: float) -> float: ...  # reduce-only; returns size filled


class Journal:
    def __init__(self, path: Path | None):
        self.path, self.rows = path, []

    def write(self, event: str, **kw) -> None:
        row = {"event": event, **kw}
        self.rows.append(row)
        if self.path is not None:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.path, "a") as f:
                f.write(json.dumps(row, default=str) + "\n")


@dataclasses.dataclass
class State:
    lots: list[Lot] = dataclasses.field(default_factory=list)
    start_equity: float = 0.0
    killed: bool = False
    last_day: str | None = None
    placed: dict[str, dict[str, str]] = dataclasses.field(default_factory=dict)  # cloid -> {coin, rule, day}
    recorded_until: int = 0  # fills before this time (ms) are already in lots

    @classmethod
    def load(cls, path: Path | None) -> State:
        if path is None or not path.exists():
            return cls()
        d = json.loads(path.read_text())
        return cls(lots=[Lot(**x) for x in d.get("lots", [])], start_equity=d.get("start_equity", 0.0), killed=d.get("killed", False),
                   last_day=d.get("last_day"), placed=d.get("placed", {}), recorded_until=d.get("recorded_until", 0))

    def save(self, path: Path | None) -> None:
        if path is None:
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps({**dataclasses.asdict(self), "lots": [dataclasses.asdict(x) for x in self.lots]}, indent=1))
        tmp.replace(path)


@dataclasses.dataclass
class Settings:
    pot: float = 15_000.0
    cap: float | None = None       # per-bid cap; default pot / 10 (= $1,500 on $15K, the registered cap)
    kill_usd: float = KILL_USD
    min_order_usd: float = P.MIN_ORDER_USD
    round_prices: bool = True
    min_age_days: int = 30
    rules: tuple[str, ...] = ("389", "522")   # ("522",) = the #522-only program (addendum v3)


def plan_day(ex: Exchange, day_ms: int, s: Settings) -> list[dict[str, Any]]:
    """The day's bids: the planner's rule code, then Hyperliquid's rounding and the $10 minimum."""
    P.CAP_USD = s.cap if s.cap else s.pot / 10
    out = []
    for u in ex.universe():
        coin, szd = u["name"], u.get("szDecimals")
        bars = ex.daily_bars(coin, day_ms)
        if not bars or bars[0][0] > day_ms - s.min_age_days * DAY_MS:
            continue  # first bar fewer than 30 days before the day (the engine's age rule)
        for r in P.plan_for(coin, bars):
            if r["rule"] not in s.rules:
                continue
            px = round_px(r["limit_px"], szd) if s.round_prices else r["limit_px"]
            if px <= 0:
                continue
            sz = round_sz(r["size_usd"] / px, szd)
            if sz * px < s.min_order_usd:
                continue
            out.append({"coin": coin, "rule": r["rule"], "px": px, "sz": sz, "usd": sz * px, "szDecimals": szd,
                        "prev_close": r["prev_close"]})
    return out


def cycle(ex: Exchange, st: State, day_ms: int, s: Settings, j: Journal) -> State:
    day = day_str(day_ms)
    j.write("cycle_start", day=day, lots=len(st.lots), killed=st.killed)

    # 1. cancel our resting bids (anything with one of our ids)
    ours = set(st.placed)
    oid_map = {str(v.get("oid")): k for k, v in st.placed.items() if v.get("oid") is not None}
    for o in ex.open_orders():
        if o.get("cloid") not in ours and str(o.get("oid")) in oid_map:
            o = {**o, "cloid": oid_map[str(o.get("oid"))]}
        if o.get("cloid") in ours:
            info = st.placed.get(o["cloid"], {})
            if info.get("day") == day:
                continue  # placed earlier in this same cycle day (re-run): keep
            try:
                ex.cancel(o["coin"], o["oid"])
                j.write("cancelled", coin=o["coin"], cloid=o["cloid"], placed_day=info.get("day"))
            except Exception as exc:  # noqa: BLE001
                j.write("cancel_failed", coin=o["coin"], cloid=o["cloid"], error=str(exc))

    # 2. fills of our bids since the last record -> lots
    start = st.recorded_until or (day_ms - 2 * DAY_MS)
    agg: dict[str, list[float]] = {}
    by_oid = {str(v.get("oid")): k for k, v in st.placed.items() if v.get("oid") is not None}
    for f in ex.fills_since(start):
        cid = f.get("cloid") if f.get("cloid") in st.placed else by_oid.get(str(f.get("oid")))
        if f.get("side") != "B" or cid is None or int(f["time"]) >= day_ms:
            continue
        a = agg.setdefault(cid, [0.0, 0.0])
        a[0] += float(f["sz"])
        a[1] += float(f["sz"]) * float(f["px"])
    new: list[Lot] = []
    for cid, (sz, notional) in agg.items():
        info = st.placed[cid]
        nxt = day_str(day_ms_of(info["day"]) + DAY_MS)
        exit_day = nxt if info["rule"] == "389" else day_str(day_ms_of(info["day"]) + 2 * DAY_MS)
        new.append(Lot(info["coin"], sz, notional / sz, info["rule"], info["day"], exit_day))
    for x in new:
        j.write("filled", coin=x.coin, rule=x.rule, size=x.size, px=x.entry_px, fill_day=x.fill_day, exit_day=x.exit_day)
    st.lots += new
    st.recorded_until = day_ms

    # 3. exits due
    due: dict[str, float] = {}
    for x in st.lots:
        if x.exit_day <= day:
            due[x.coin] = due.get(x.coin, 0.0) + x.size
    for coin, want in due.items():
        held = max(ex.position(coin), 0.0)
        target = min(want, held)
        done = 0.0
        for _ in range(EXIT_TRIES):
            if target - done <= 1e-12:
                break
            m = ex.mid(coin)
            if not m:
                break
            done += ex.sell_ioc(coin, target - done, m * (1 - EXIT_SLIPPAGE))
        left = target - done
        if left > 1e-9 * max(target, 1):
            j.write("exit_incomplete", coin=coin, wanted=want, held=held, sold=done,
                    why="IOC did not fill fully; retried next cycle -- CHECK THE ACCOUNT")
        else:
            j.write("exited", coin=coin, size=done, wanted=want, held=held)
        if want - held > 1e-9 * max(want, 1):
            j.write("exit_mismatch", coin=coin, lots=want, held=held, why="lots exceed the position held")
        # remove the sold amount from the due lots, oldest first; unsold remainder stays due
        sold = done + max(want - held, 0.0)
        keep = []
        for x in sorted(st.lots, key=lambda z: (z.coin != coin, z.fill_day)):
            if x.coin == coin and x.exit_day <= day and sold > 1e-12:
                take = min(x.size, sold)
                sold -= take
                if x.size - take > 1e-12:
                    keep.append(dataclasses.replace(x, size=x.size - take))
            else:
                keep.append(x)
        st.lots = keep

    # 4. kill switch
    eq = ex.equity()
    if st.start_equity <= 0 and eq > 0:
        st.start_equity = eq
    if not st.killed and st.start_equity > 0 and st.start_equity - eq > s.kill_usd:
        st.killed = True
        j.write("killed", equity=eq, start_equity=st.start_equity, threshold=s.kill_usd,
                why="loss beyond the worst historical start: no new bids until reset by hand (--reset-kill)")
    if st.killed:
        j.write("no_new_bids", why="kill switch on", equity=eq, start_equity=st.start_equity)
    else:
        # 5-6. plan and place
        st.placed = {k: v for k, v in st.placed.items() if v["day"] >= day_str(day_ms - 3 * DAY_MS)}
        open_ids = {o.get("cloid") for o in ex.open_orders()}
        n = 0
        for b in plan_day(ex, day_ms, s):
            cid = cloid(day, b["coin"], b["rule"])
            if cid in open_ids or cid in st.placed:
                continue
            ask = ex.best_ask(b["coin"])
            tif = "Gtc" if ask is not None and b["px"] >= ask else "Alo"
            res = ex.place_bid(b["coin"], b["sz"], b["px"], tif, cid)
            if res.get("status") == "error" and tif == "Alo" and "post only" in str(res.get("error", "")).lower():
                res = ex.place_bid(b["coin"], b["sz"], b["px"], "Gtc", cid)
                tif = "Gtc"
            if res.get("status") in ("resting", "filled"):
                st.placed[cid] = {"coin": b["coin"], "rule": b["rule"], "day": day, "usd": round(b["usd"], 2),
                                  "oid": res.get("oid")}
                n += 1
            j.write("bid", coin=b["coin"], rule=b["rule"], px=b["px"], sz=b["sz"], usd=round(b["usd"], 2), tif=tif,
                    status=res.get("status"), error=res.get("error"))
        j.write("bids_placed", day=day, n=n)
    st.last_day = day
    j.write("cycle_done", day=day, lots=len(st.lots), equity=eq, start_equity=st.start_equity)
    return st


def must_stop(filled_today: float, open_notional: float, largest_resting: float, s: Settings) -> bool:
    """True when one more fill of the largest resting bid could break a capacity limit: one pot of new fills a day, two pots
    open in all (carried #522 lots included). The engine's limits (v2 addendum)."""
    if largest_resting <= 0:
        return False
    return filled_today + largest_resting > s.pot + 1e-9 or open_notional + largest_resting > 2 * s.pot + 1e-9


def watch_once(ex: Exchange, st: State, day_ms: int, s: Settings, j: Journal) -> bool:
    """One intraday check. Cancels every remaining bid of today when must_stop says so. Returns True once cancelled."""
    day = day_str(day_ms)
    today = {c for c, v in st.placed.items() if v["day"] == day}
    oid_today = {str(st.placed[c].get("oid")) for c in today if st.placed[c].get("oid") is not None}
    filled = sum(float(f["sz"]) * float(f["px"]) for f in ex.fills_since(day_ms)
                 if f.get("side") == "B" and (f.get("cloid") in today or str(f.get("oid")) in oid_today))
    held = sum(x.size * x.entry_px for x in st.lots)
    open_now = held + filled
    today_oids = {str(st.placed[c].get("oid")): c for c in today if st.placed[c].get("oid") is not None}
    resting = []
    for o in ex.open_orders():
        c = o.get("cloid") if o.get("cloid") in today else today_oids.get(str(o.get("oid")))
        if c is not None:
            resting.append({**o, "cloid": c})
    largest = max((float(st.placed[o["cloid"]].get("usd", 0.0)) for o in resting), default=0.0)
    if not must_stop(filled, open_now, largest, s):
        return False
    for o in resting:
        try:
            ex.cancel(o["coin"], o["oid"])
        except Exception as exc:  # noqa: BLE001
            j.write("cancel_failed", coin=o["coin"], cloid=o["cloid"], error=str(exc))
    j.write("capacity_cancel", day=day, filled_today=round(filled, 2), open_notional=round(open_now, 2),
            largest_resting=round(largest, 2), cancelled=len(resting))
    return True


# ---- exchanges -----------------------------------------------------------------------------------------------------
class PublicHL:
    """Read-only Hyperliquid (public info API, no key). Orders are recorded, never sent: the dry run."""

    def __init__(self):
        self.sent: list[dict[str, Any]] = []
        self._meta = None
        self._mids = None

    def universe(self):
        if self._meta is None:
            self._meta = P._post({"type": "meta"}) or {}
        return [u for u in self._meta.get("universe", []) if not u.get("isDelisted")]

    def daily_bars(self, coin, day_ms):
        k = P._post({"type": "candleSnapshot", "req": {"coin": coin, "interval": "1d", "startTime": day_ms - 46 * DAY_MS,
                                                        "endTime": day_ms - 1}}) or []
        time.sleep(0.2)
        return [(int(b["t"]), float(b["o"]), float(b["h"]), float(b["l"]), float(b["c"]), float(b["v"])) for b in k
                if int(b["t"]) < day_ms]

    def open_orders(self):
        return []

    def cancel(self, coin, oid):
        self.sent.append({"cancel": coin, "oid": oid})

    def fills_since(self, start_ms):
        return []

    def position(self, coin):
        return 0.0

    def equity(self):
        return 0.0

    def _all_mids(self):
        if self._mids is None:
            self._mids = {k: float(v) for k, v in (P._post({"type": "allMids"}) or {}).items()}
        return self._mids

    def mid(self, coin):
        return self._all_mids().get(coin)

    def best_ask(self, coin):
        return self.mid(coin)

    def place_bid(self, coin, sz, px, tif, cid):
        self.sent.append({"coin": coin, "sz": sz, "px": px, "tif": tif, "cloid": cid})
        return {"status": "resting", "dry_run": True}

    def sell_ioc(self, coin, sz, px):
        self.sent.append({"sell_ioc": coin, "sz": sz, "px": px})
        return sz


def parse_order_response(r: Any) -> dict[str, Any]:
    """Hyperliquid's order answer: {"status": "ok", "response": {"data": {"statuses": [{"resting": {"oid"}} | {"filled":
    {"totalSz", "avgPx", "oid"}} | {"error": "..."}]}}} or {"status": "err", "response": "..."}."""
    if not isinstance(r, dict) or r.get("status") != "ok":
        return {"status": "error", "error": str(r)}
    try:
        st = r["response"]["data"]["statuses"][0]
    except (KeyError, IndexError, TypeError):
        return {"status": "error", "error": str(r)}
    if "error" in st:
        return {"status": "error", "error": st["error"]}
    if "filled" in st:
        f = st["filled"]
        return {"status": "filled", "oid": f.get("oid"), "filled_sz": float(f.get("totalSz", 0.0))}
    if "resting" in st:
        return {"status": "resting", "oid": st["resting"].get("oid")}
    return {"status": "error", "error": str(st)}


class LiveHL(PublicHL):  # pragma: no cover - needs the owner's key and the SDK; exercised only on the owner's machine
    """Hyperliquid through the official hyperliquid-python-sdk (checked against 0.24.1), with the owner's API wallet.
    Install on the owner's machine only: `uv pip install hyperliquid-python-sdk`."""

    LEVERAGE = 2  # hard backstop: two pots of notional on one pot of equity (v2 addendum)

    def __init__(self, key: str, account: str, lev_file: Path = Path("data/wick529/leverage_set.json")):
        super().__init__()
        self.lev_file = lev_file
        self.lev_done = set(json.loads(lev_file.read_text())) if lev_file.exists() else set()
        from eth_account import Account
        from hyperliquid.exchange import Exchange as HLExchange
        from hyperliquid.info import Info
        from hyperliquid.utils import constants
        from hyperliquid.utils.types import Cloid
        self.Cloid = Cloid
        self.account = account
        self.info = Info(constants.MAINNET_API_URL, skip_ws=True)
        self.ex = HLExchange(Account.from_key(key), constants.MAINNET_API_URL, account_address=account)

    def open_orders(self):
        return [{"coin": o["coin"], "oid": o["oid"], "cloid": o.get("cloid")}
                for o in self.info.frontend_open_orders(self.account)]

    def cancel(self, coin, oid):
        r = self.ex.cancel(coin, oid)
        if r.get("status") != "ok":
            raise RuntimeError(str(r))

    def fills_since(self, start_ms):
        return [{"coin": f["coin"], "px": f["px"], "sz": f["sz"], "side": f["side"], "cloid": f.get("cloid"),
                 "oid": f.get("oid"), "time": f["time"]} for f in self.info.user_fills_by_time(self.account, start_ms)]

    def position(self, coin):
        st = self.info.user_state(self.account)
        for p in st.get("assetPositions", []):
            if p["position"]["coin"] == coin:
                return float(p["position"]["szi"])
        return 0.0

    def equity(self):
        return float(self.info.user_state(self.account)["marginSummary"]["accountValue"])

    def best_ask(self, coin):
        book = self.info.l2_snapshot(coin)
        asks = book.get("levels", [[], []])[1]
        return float(asks[0]["px"]) if asks else None

    def _leverage(self, coin):
        if coin in self.lev_done:
            return
        r = self.ex.update_leverage(self.LEVERAGE, coin, is_cross=True)
        if r.get("status") != "ok":
            raise RuntimeError(f"leverage not set for {coin}: {r}")
        self.lev_done.add(coin)
        self.lev_file.parent.mkdir(parents=True, exist_ok=True)
        self.lev_file.write_text(json.dumps(sorted(self.lev_done)))

    def place_bid(self, coin, sz, px, tif, cid):
        try:
            self._leverage(coin)
        except Exception as exc:  # noqa: BLE001 - no bid without the backstop
            return {"status": "error", "error": str(exc)}
        r = self.ex.order(coin, True, sz, px, {"limit": {"tif": tif}}, reduce_only=False, cloid=self.Cloid.from_str(cid))
        return parse_order_response(r)

    def sell_ioc(self, coin, sz, px):
        szd = next((u.get("szDecimals") for u in self.universe() if u["name"] == coin), None)
        r = self.ex.order(coin, False, round_sz(sz, szd), round_px(px, szd), {"limit": {"tif": "Ioc"}}, reduce_only=True)
        out = parse_order_response(r)
        return float(out.get("filled_sz", 0.0))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--day", help="UTC day to run (default: today)")
    ap.add_argument("--state", default="data/wick529/state.json")
    ap.add_argument("--journal", default="data/wick529/journal.jsonl")
    ap.add_argument("--pot", type=float, default=15_000.0)
    ap.add_argument("--kill-usd", type=float, default=KILL_USD)
    ap.add_argument("--reset-kill", action="store_true")
    ap.add_argument("--rules", default="389,522", help="389,522 (both) or 522 (the #522-only program)")
    ap.add_argument("--watch", action="store_true", help="stay up until the UTC day ends, enforcing the capacity limits")
    ap.add_argument("--poll-s", type=float, default=20.0)
    ap.add_argument("--live", action="store_true", help="owner's machine only; see the module docstring")
    ap.add_argument("--approval", default="data/wick529/APPROVAL.txt")
    a = ap.parse_args(argv)
    day_ms = day_ms_of(a.day) if a.day else int(time.time() // 86400 * 86400 * 1000)
    if a.live:
        if "APPROVED" not in (Path(a.approval).read_text() if Path(a.approval).exists() else ""):
            raise SystemExit(f"--live needs Jx's approval: write APPROVED into {a.approval} on this machine first")
        key, acct = os.environ.get("HL_SECRET_KEY"), os.environ.get("HL_ACCOUNT")
        if not key or not acct:
            raise SystemExit("--live needs HL_SECRET_KEY and HL_ACCOUNT in the environment")
        ex: Exchange = LiveHL(key, acct)
        state_path, journal_path = Path(a.state), Path(a.journal)
    else:
        ex = PublicHL()
        state_path = Path(a.state).with_name("dryrun_state.json")
        journal_path = Path(a.journal).with_name(f"dryrun_journal_{day_str(day_ms)[:7]}.jsonl")   # one file a month
    st = State.load(state_path)
    if a.reset_kill:
        st.killed, st.start_equity = False, 0.0
    if st.last_day == day_str(day_ms) and not a.live:
        print(f"{day_str(day_ms)} already run (dry run state {state_path}); nothing to do")
        return 0
    j = Journal(journal_path)
    rules = tuple(x.strip() for x in a.rules.split(",") if x.strip())
    st = cycle(ex, st, day_ms, Settings(pot=a.pot, kill_usd=a.kill_usd, rules=rules), j)
    st.save(state_path)
    if a.watch:
        end = day_ms + DAY_MS - 30_000
        while time.time() * 1000 < end:
            if watch_once(ex, st, day_ms, Settings(pot=a.pot, kill_usd=a.kill_usd), j):
                break
            time.sleep(a.poll_s)
        st.save(state_path)
    bids = [r for r in j.rows if r["event"] == "bid"]
    print(f"{day_str(day_ms)}: {len(bids)} bids, ${sum(r['usd'] for r in bids):,.0f} resting notional; "
          f"{sum(r['event'] == 'exited' for r in j.rows)} exits; journal {journal_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
