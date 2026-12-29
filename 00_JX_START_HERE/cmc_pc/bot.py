"""Opening-drive bot for CMC Funded (Match-Trader Trader API). One US 100 trade a day; the same rule as mt5/OpeningDriveScaled.mq5.

    python bot.py check          looks at the account and the prices, never trades
    python bot.py setup STAGE [direct|classic] [1|2] [nodays]    saves the stage (challenge, funded or paid; paid = CMC has paid you once), the programme and Classic's phase; the key is read from CMC_TOKEN
    python bot.py run            tonight's trade: started by Windows before the New York open
    python bot.py guard          every 10 minutes: takes over if the bot was closed or the PC restarted; otherwise does nothing

docs/PREREG_CMCBOT_20261227.md, docs/PREREG_SAMEFIRM_20261229.md (sizes after the first payout, Classic). Standard library only. The key stays on this PC (cmc_key.txt) and goes only to the platform's own address.
"""
import csv
import glob
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

BASE = "https://trader-api.match-trader.com"
F, K, DAYS = 0.125, 8.0, 20                     # stop = F x median range of 20 days, target = K x stop
OPEN, SIGNAL, LAST, FLAT = 570, 575, 955, 956   # New York minutes: 09:30, the 09:35 candle, the 15:55 candle, 15:56
LATE = 3                                        # minutes after 09:36 in which an entry is still allowed
MAX_SPREAD, MAX_LEV = 6.0, 20.0                 # index points; position value / account size
COMMISSION = 0.00005                            # $25 per $1 million each way
MIN_DAYS = 3                                    # trading days a phase; none on an account bought with the "No Minimum Trading Days" extra
GOAL = {"direct": (0.10,), "classic": (0.08, 0.05)}      # profit target of each phase, from the balance the phase starts with
LOSS = {"direct": 0.06, "classic": 0.10}
PHASE_WAIT = 2                                  # evenings without a trade after Classic's first phase: CMC confirms a pass within two business days
MIN_REQUEST = 62.5                              # profit for the smallest payout ($50 of an 80% share)
RISK = {                                        # % of the account lost at the stop: clean and messy mornings in four balance bands
    10_000: {"challenge": ((2.0, 2.0, 2.0, 2.0), (0.0, 0.0, 0.0, 1.5)), "funded": 0.75, "paid": 2.4,      # paid: 1.25 until 29 Dec
             "classic": {"challenge": ((2.4,) * 4, (2.4,) * 4), "funded": 1.0, "paid": 2.4}},
    100_000: {"challenge": ((1.3,) * 4, (1.3,) * 4), "funded": 0.75, "paid": 1.25},
}
NAMES = ("NDAQ100", "USNDAQ100", "US100", "NAS100", "USTEC", "USTECH100", "NASDAQ100", "NDX100")
PER_MINUTE = {"account": 10, "account-summary": 20, "symbols": 10, "quotes": 60, "candles": 20, "positions": 20, "closed-positions": 20, "ledgers": 20, "platform-details": 10}   # CMC forbids going over
TAG = "OD "                                     # start of the comment on our positions


class Stop(Exception):
    """no trade tonight, for a reason a person should read"""


class ApiError(Exception):
    def __init__(self, status, kind, detail=""):
        super().__init__(f"{status} {kind} {detail}".strip())
        self.status, self.kind = status, kind


# ---------------------------------------------------------------- New York time (no time zone database needed)
def _sunday(year, month, n):
    d = datetime(year, month, 1)
    return d + timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1))


def ny_offset(t):
    """hours New York is behind UTC at epoch second t"""
    u = datetime.fromtimestamp(t, timezone.utc).replace(tzinfo=None)
    return 4 if _sunday(u.year, 3, 2) + timedelta(hours=7) <= u < _sunday(u.year, 11, 1) + timedelta(hours=6) else 5


def ny(t):
    return datetime.fromtimestamp(t - 3600 * ny_offset(t), timezone.utc).replace(tzinfo=None)


def minute(t):
    x = ny(t)
    return x.hour * 60 + x.minute


def at(day, minutes):
    """epoch second of a New York date (YYYY-MM-DD) and minute"""
    x = datetime.strptime(day, "%Y-%m-%d") + timedelta(minutes=minutes)
    e = (x - datetime(1970, 1, 1)).total_seconds()
    return int(e + 3600 * ny_offset(e + 5 * 3600))


# ---------------------------------------------------------------- the connection
class Http:
    def __init__(self, token, base=BASE):
        self.token, self.base = token, base.rstrip("/")

    def __call__(self, method, path, body, headers):
        h = {"Authorization": "Bearer " + self.token, "Accept": "application/json", "User-Agent": "opening-drive-bot/1.0", **headers}
        data = None if body is None else json.dumps(body).encode()
        if data is not None:
            h["Content-Type"] = "application/json"
        req = urllib.request.Request(self.base + path, data=data, method=method, headers=h)
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, dict(r.headers), r.read()
        except urllib.error.HTTPError as e:
            return e.code, dict(e.headers), e.read()


class Clock:
    """PC time, corrected by the platform's own clock if they differ"""
    def __init__(self):
        self.shift = 0.0

    def now(self):
        return time.time() + self.shift

    def sleep(self, s):
        time.sleep(max(0.0, s))

    def learn(self, date_header):
        try:
            d = parsedate_to_datetime(date_header).timestamp() + 0.5 - time.time()
        except (TypeError, ValueError):
            return
        if abs(d - self.shift) > 2.0:           # the header has whole seconds only
            self.shift = d


class Api:
    def __init__(self, send, clock):
        self.send, self.clock, self.used = send, clock, {}

    def pace(self, method, path):
        """never more requests in a minute than the platform allows (one spare)"""
        name = path.split("?")[0].split("/")[2]
        key, limit = (name, PER_MINUTE[name] - 1) if method == "GET" else (method + ("close" if path.endswith("/close") else ""), 50)
        u = self.used.setdefault(key, [])
        while True:
            now = time.monotonic() if isinstance(self.clock, Clock) else self.clock.now()
            u[:] = [x for x in u if now - x < 61]
            if len(u) < limit:
                u.append(now)
                return
            self.clock.sleep(61 - (now - u[0]))

    def call(self, method, path, query=None, body=None, once=False, patience=60):
        """retries what is safe to retry; an order (once=True) keeps its key, so it can never be placed twice"""
        if query:
            path += "?" + urllib.parse.urlencode(query, doseq=True)
        head = {"Idempotency-Key": str(uuid.uuid4())} if once else {}
        end, wait = self.clock.now() + patience, 1.0
        while True:
            self.pace(method, path)
            try:
                status, headers, raw = self.send(method, path, body, head)
            except (OSError, urllib.error.URLError) as e:          # no answer
                status, headers, raw = 0, {}, str(e).encode()
            low = {k.lower(): v for k, v in headers.items()}
            if "date" in low:
                self.clock.learn(low["date"])
            if 200 <= status < 300:
                return json.loads(raw) if raw and raw.strip() else {}
            try:
                e = json.loads(raw)
                kind, detail = str(e.get("type", "")).rsplit("trader-api/", 1)[-1], str(e.get("detail", ""))
            except (ValueError, AttributeError):
                kind, detail = "no-answer" if status == 0 else "unknown", raw[:200].decode("utf-8", "replace")
            again = status in (0, 429, 500, 502, 503, 504) or kind == "idempotency-request-in-progress"
            if status == 429:
                try:
                    wait = max(wait, float(low.get("retry-after", 1)))
                except ValueError:
                    pass
            if not again or self.clock.now() + wait > end:
                raise ApiError(status, kind, detail)
            if once and kind == "idempotency-unavailable":
                head["Idempotency-Key"] = str(uuid.uuid4())          # not executed: a new key is allowed
            self.clock.sleep(wait)
            wait = min(wait * 2, 10.0)

    def positions(self):
        return self.call("GET", "/v1/positions").get("positions") or []

    def quote(self, symbol, patience=20):
        for q in self.call("GET", "/v1/quotes", {"symbol": symbol}, patience=patience).get("quotes") or []:
            if q.get("symbol") == symbol and q.get("bid") and q.get("ask"):
                if q.get("timestamp") and self.clock.now() - q["timestamp"] / 1000 > 60:
                    raise ApiError(200, "old-quote")
                return float(q["bid"]), float(q["ask"])
        raise ApiError(200, "no-quote")

    def candles(self, symbol, t0, t1, interval="M1"):
        r = self.call("GET", "/v1/candles", {"symbol": symbol, "interval": interval, "from": int(t0 * 1000), "to": int(t1 * 1000), "limit": 750})
        return [(int(c["timestamp"]) // 1000, float(c["open"]), float(c["high"]), float(c["low"]), float(c["close"])) for c in r.get("candles") or []]


# ---------------------------------------------------------------- the rule
def median(v):
    v = sorted(v)
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def floor_to(x, step):
    n = int(x / step + 1e-9)
    return round(n * step, 8)


def band(profit, prog="direct", phase=1):
    """0 below -1/3 of the loss limit, 1 below the start, 2 up to half the target, 3 above (share of the account)"""
    return 0 if profit <= -LOSS[prog] / 3 else 1 if profit < -1e-9 else 2 if profit < GOAL[prog][phase - 1] / 2 - 1e-9 else 3


def risk_pct(size, stage, profit, clean, prog="direct", phase=1):
    r = (RISK[size]["classic"] if prog == "classic" else RISK[size])[stage]
    if stage == "challenge":
        return r[0 if clean >= 0.5 else 1][band(profit, prog, phase)]
    return r if stage == "funded" or clean >= 0.5 else 0.0


class Bot:
    def __init__(self, folder, send=None, clock=None, early=None, journals=None):
        self.dir = folder
        self.clock = clock or Clock()
        self.cfg = self.read("cmc_config.json", {})
        if send is None:
            try:
                token = open(os.path.join(folder, "cmc_key.txt"), encoding="ascii").read().strip()
            except OSError:
                raise Stop("No key saved yet. Double-click START.")
            test = os.environ.get("CMC_TEST_BASE", "")
            send = Http(token, test if test.startswith("http://127.0.0.1:") else BASE)       # the test runs against a stand-in on the same PC
        self.api = Api(send, self.clock)
        self.state = self.read("cmc_state.json", {})
        self.early = self.load_early() if early is None else early
        self.journals = journals

    # ------------------------------------------------ files
    def read(self, name, default):
        try:
            with open(os.path.join(self.dir, name), encoding="utf-8") as f:
                return json.load(f)
        except (OSError, ValueError):
            return default

    def save(self, name, obj):
        p = os.path.join(self.dir, name)
        with open(p + ".tmp", "w", encoding="utf-8") as f:
            json.dump(obj, f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(p + ".tmp", p)

    def keep(self, **kw):
        self.state.update(kw)
        self.save("cmc_state.json", self.state)

    def log(self, what, *more):
        t = self.clock.now()
        row = [datetime.fromtimestamp(t, timezone.utc).strftime("%Y.%m.%d %H:%M:%S"), ny(t).strftime("%Y.%m.%d %H:%M:%S"), "CMC Classic" if self.prog() == "classic" else "CMC Direct", what, *map(str, more)]
        try:
            with open(os.path.join(self.dir, "cmc_journal.csv"), "a", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(row)
        except OSError:
            pass
        if not self.cfg.get("quiet"):
            print("  ".join([row[1][11:], what, *map(str, more)]), flush=True)

    def load_early(self):
        out = {}
        try:
            for line in open(os.path.join(self.dir, "early_close_2026_27.csv"), encoding="ascii"):
                if len(line) >= 16:
                    out[line[:10].replace(".", "-")] = int(line[11:13]) * 60 + int(line[14:16])
        except OSError:
            pass
        return out

    # ------------------------------------------------ the account and the market
    def account(self):
        a = self.api.call("GET", "/v1/account")
        if a.get("currency") not in (None, "USD"):
            raise Stop(f"The account is in {a.get('currency')}, the bot needs USD.")
        if a.get("accessRight") in ("CLOSE_ONLY", "TRADING_DISABLED", "ACCESS_DISABLED"):
            raise Stop(f"CMC has paused trading on this account ({a['accessRight']}). Normal while a payout is being checked.")
        return a

    def balance(self):
        s = self.api.call("GET", "/v1/account-summary")
        return float(s["balance"]), float(s.get("equity") or s["balance"]), float(s.get("freeFunds") or 0)

    def symbol(self):
        found, dated = [], ("EXPIRATION", "ROLLOVER")                # futures end on a date; the cash index does not
        for s in self.api.call("GET", "/v1/symbols").get("symbols") or []:
            for name in (s.get("symbol"), s.get("alias"), s.get("description")):
                n = "".join(c for c in str(name or "").upper().split(".")[0] if c.isalnum())
                if n in NAMES:
                    found.append(s)
                    break
        if len(found) > 1:
            found = [s for s in found if s.get("terminationType") not in dated] or found
        if len(found) != 1:
            raise Stop(f"US 100 not found for sure ({[s.get('symbol') for s in found]}). Send this to Claude.")
        s = found[0]
        if s.get("quoteCurrency") not in (None, "", "USD"):
            raise Stop(f"{s['symbol']} is priced in {s.get('quoteCurrency')}. Send this to Claude.")
        point = float(s["contractSize"])
        if s.get("type") in ("CFD", "FOREXCFD", None):
            point *= float(s.get("multiplier") or 1) / float(s.get("divider") or 1)
        return dict(name=s["symbol"], point=point, step=float(s["volumeStep"]), min=float(s["volumeMin"]), max=float(s["volumeMax"]),
                    digits=int(s["pricePrecision"]), lev=float(s.get("leverage") or 0))

    def history(self, sym, today):
        """median 09:30-15:55 range of the 20 trading days before today"""
        have = self.read("cmc_days.json", {})
        if have.get("symbol") != sym["name"]:
            have = {"symbol": sym["name"], "days": {}}
        days, got, d = have["days"], [], datetime.strptime(today, "%Y-%m-%d")
        for _ in range(50):
            d -= timedelta(days=1)
            if d.weekday() > 4:
                continue
            k = d.strftime("%Y-%m-%d")
            if k not in days:
                bars = [b for b in self.api.candles(sym["name"], at(k, OPEN), at(k, LAST) + 59) if ny(b[0]).strftime("%Y-%m-%d") == k and OPEN <= minute(b[0]) <= LAST]
                if not bars:                                         # no 1-minute history that far back: 5-minute candles
                    bars = [b for b in self.api.candles(sym["name"], at(k, OPEN), at(k, LAST) - 1, "M5") if ny(b[0]).strftime("%Y-%m-%d") == k and OPEN <= minute(b[0]) < LAST]
                if not bars:                                         # holiday, or prices missing right now: not remembered, asked again next time
                    continue
                days[k] = round(max(b[2] for b in bars) - min(b[3] for b in bars), 5)
                self.save("cmc_days.json", have)
            got.append(days[k])
            if len(got) == DAYS:
                return median(got)
        raise Stop(f"Only {len(got)} of {DAYS} past days have prices.")

    def mine(self, sym=None):
        return [p for p in self.api.positions() if self.ours(p) and (sym is None or p.get("symbol") == sym)]

    def ours(self, p):
        return str(p.get("comment") or "").startswith(TAG) or str(p.get("id")) in self.state.get("ids", [])

    def ledger(self, account, kind):
        t0 = int(account.get("createTime") or (self.clock.now() - 700 * 86400) * 1000)
        return self.api.call("GET", "/v1/ledgers", {"from": t0, "to": int((self.clock.now() + 60) * 1000), "type": kind, "limit": 500}).get("ledgers") or []

    def closed(self, t0):
        r = self.api.call("GET", "/v1/closed-positions", {"from": int(t0 * 1000), "to": int((self.clock.now() + 60) * 1000), "limit": 500})
        return [p for p in r.get("closedPositions") or [] if self.ours(p)]

    def least(self):
        return 0 if self.cfg.get("nodays") else MIN_DAYS

    def prog(self):
        return "classic" if self.cfg.get("programme") == "classic" else "direct"

    def phase(self, account, bal, size, today):
        """(phase, balance it started with, start in epoch seconds, reason not to trade tonight). Classic: 8%, then two evenings' pause, then 5% from the balance of that evening"""
        made = int(account.get("createTime") or 0) // 1000
        x = self.state.get("phase") or {}
        short = bal < size * (1 + GOAL["classic"][0]) - 0.005
        if self.prog() == "direct" or x.get("n", 1) == 1 and not x.get("waited") and (short or self.days(made) < self.least()):
            return 1, size, made, None
        if x.get("n", 1) == 1 and short:                             # passed before, and now the balance is lower without a trade: CMC started phase 2 from a fresh balance
            x = {"n": 2}
        if x.get("n", 1) == 1:
            seen = sorted({*x.get("waited", []), today})
            if len(seen) <= PHASE_WAIT:
                self.keep(phase=dict(n=1, waited=seen))
                return 1, size, made, "PHASE 1 PASSED. The bot waits two evenings while CMC opens phase 2, then goes on by itself"
            x = {"n": 2}
        if "start" not in x:                                         # the first evening of phase 2
            x = dict(n=2, start=bal, since=int(self.clock.now()))
            self.keep(phase=x)
            self.log("phase 2", f"starts with {bal:.2f}")
        return 2, x["start"], x["since"], None

    def days(self, t0):
        """trading days since t0 (CMC's day starts at 00:00 UTC, before our evening)"""
        return len({datetime.fromtimestamp(int(p["openTime"]) // 1000, timezone.utc).date() for p in self.closed(t0)})

    def stage(self, account):
        """the first payout is seen in the account's own bookings"""
        s = self.cfg.get("stage")
        if s == "funded" and self.ledger(account, "WITHDRAWAL"):
            self.cfg["stage"] = s = "paid"
            self.save("cmc_config.json", self.cfg)
            self.log("stage", "first payout seen: settings for after the first payout")
        return s

    def other_bot(self, today):
        """side of the trade another of our bots took on this PC today (its journal), 0 = none"""
        files = self.journals if self.journals is not None else glob.glob(os.path.join(os.environ.get("APPDATA", "?"), "MetaQuotes", "Terminal", "*", "MQL5", "Files", "opening_drive_journal.csv"))
        side = 0
        for f in files:
            try:
                rows = [r for r in csv.reader(open(f, encoding="latin-1")) if len(r) > 8 and r[1][:10] == today.replace("-", ".")]
            except OSError:
                continue
            sig = [r for r in rows if r[3] == "signal"]
            if sig and any(r[3] == "entry" and r[4] == "ok" for r in rows):
                side = int(sig[-1][7])
        return side

    # ------------------------------------------------ tonight
    def tonight(self):
        """run(), again after a lost connection for as long as it still helps"""
        while True:
            try:
                return self.run()
            except ApiError as e:
                x = ny(self.clock.now())
                m, sent = x.hour * 60 + x.minute, self.state.get("day") == x.strftime("%Y-%m-%d") != self.state.get("done")
                if e.status not in (0, 429, 500, 502, 503, 504) or not (540 <= m <= SIGNAL + 1 + LATE or (sent and m <= 1000)):
                    raise
                self.log("warning", f"no contact, trying again: {e}")
                self.clock.sleep(10)

    def needed(self):
        """guard: is there still something to do tonight?"""
        x = ny(self.clock.now())
        return x.weekday() < 5 and 555 <= x.hour * 60 + x.minute <= 1000 and self.state.get("done") != x.strftime("%Y-%m-%d")

    def run(self, any_hour=False):
        open_now = self.mine()                                       # also corrects a wrong PC clock, so the time is read after it
        t = self.clock.now()
        if open_now:
            r = self.manage(open_now)
            if ny(self.clock.now()).strftime("%Y-%m-%d") == self.state.get("day") or minute(self.clock.now()) > SIGNAL:
                return r                                             # else: yesterday's trade, closed only now; tonight still to do
            t = self.clock.now()
        today, m = ny(t).strftime("%Y-%m-%d"), minute(t)
        if ny(t).weekday() > 4 or (not any_hour and not 540 <= m <= SIGNAL + 1 + LATE):
            return "not the right hour"
        if self.state.get("day") == today:
            return "tonight is already decided"
        return self.night(today)

    def night(self, today):
        a = self.account()
        stage, size = self.stage(a), int(self.cfg.get("size") or 0)
        if size not in RISK or stage not in ("challenge", "funded", "paid"):
            raise Stop("Not set up yet. Double-click START.")
        sym = self.symbol()
        self.keep(symbol=sym["name"])
        med = self.history(sym, today)
        self.log("ready", sym["name"], f"stage {stage}", f"median range {med:.2f}")
        self.clock.sleep(at(today, SIGNAL + 1) - self.clock.now())
        now = self.clock.now()
        if now > at(today, SIGNAL + 1 + LATE) + 59:
            return self.skip(today, "too late for tonight's entry")
        bars = self.morning(sym, today)
        if not bars or minute(bars[0][0]) != OPEN:
            return self.skip(today, "no 09:30 candle: market closed?")
        sig = [b for b in bars if minute(b[0]) >= SIGNAL]
        if not sig:
            return self.skip(today, "no 09:35 candle")
        o, c = bars[0][1], sig[0][4]
        used = [b for b in bars if b[0] <= sig[0][0]]
        hi, lo = max(b[2] for b in used), min(b[3] for b in used)
        side = (c > o) - (c < o)
        S = F * med
        if side == 0 or hi <= lo or S <= 0:
            return self.skip(today, "no opening move")
        clean = abs(c - o) / (hi - lo)
        bal, equity, free = self.balance()
        phase, base, since, wait = self.phase(a, bal, size, today) if stage == "challenge" else (1, size, 0, None)
        if wait:
            return self.skip(today, wait)
        goal, profit = GOAL[self.prog()][phase - 1], (bal - base) / size
        pct = risk_pct(size, stage, profit, clean, self.prog(), phase)
        self.log("signal", "buy" if side > 0 else "sell", f"open {o}", f"close {c}", f"stop distance {S:.2f}", f"clean {clean:.2f}", f"risk {pct}%", f"balance {bal:.2f}")
        need, tiny = None, False
        if stage == "challenge":
            days = self.days(since)
            need = base + size * (goal + (0.0005 if days >= self.least() - 1 else 0.003)) - bal      # days missing: spare money for the small trades that fill them
            if bal >= base + size * goal - 0.005:
                if days >= self.least():
                    return self.skip(today, "PASSED: the target is reached. When CMC gives you the funded account, double-click START")
                tiny, need, pct = True, None, 1.0                    # only a trading day is missing: smallest size
        if pct <= 0:
            return self.skip(today, "messy opening move")
        if self.other_bot(today) == -side:
            return self.skip(today, "the other bot is on the opposite side")
        return self.enter(today, sym, side, S, pct, size, need, tiny, equity, free)

    def morning(self, sym, today):
        """candles from 09:30, once the 09:35 candle is final: a later one exists, or 4 seconds have passed"""
        end = at(today, SIGNAL + 1)
        for _ in range(18):
            bars = [b for b in self.api.candles(sym["name"], at(today, OPEN), end + 59) if b[0] >= at(today, OPEN)]
            now = self.clock.now()
            done = [b for b in bars if b[0] < end]
            if len(bars) > len(done) or (now >= end + 4 and done and done[-1][0] >= end - 60) or now >= end + 25:
                return done
            self.clock.sleep(1.5)
        return []

    def volume(self, sym, pct, size, S, price, equity, free, tiny):
        if tiny:
            return sym["min"]
        v = pct / 100 * size / S / sym["point"]
        v = min(v, MAX_LEV * size / price / sym["point"])
        if sym["lev"] > 0:
            v = min(v, 0.48 * equity * sym["lev"] / price / sym["point"], 0.95 * free * sym["lev"] / price / sym["point"])   # CMC: at most 50% of equity x leverage in one market
        return floor_to(v, sym["step"])

    def enter(self, today, sym, side, S, pct, size, need, tiny, equity, free):
        last = at(today, SIGNAL + 1 + LATE) + 59
        for attempt in range(4):
            while True:
                if self.clock.now() > last:
                    return self.skip(today, "too late for tonight's entry")
                try:
                    bid, ask = self.api.quote(sym["name"])
                    break
                except ApiError as e:                                # no price or an old one: nothing sent yet, keep asking
                    self.log("warning", str(e))
                    self.clock.sleep(3)
            if ask - bid > MAX_SPREAD:
                return self.skip(today, f"spread {ask - bid:.1f} points")
            price, trigger = (ask, bid) if side > 0 else (bid, ask)
            v = self.volume(sym, pct, size, S, price, equity, free, tiny)
            if v < sym["min"]:
                return self.skip(today, "size below the smallest lot")
            sl, tp = trigger - side * S, trigger + side * K * S
            if need is not None:                                     # the trade ends when it passes the challenge
                p = price + side * (need + COMMISSION * price * v * sym["point"]) / (v * sym["point"])
                tp = min(tp, p) if side > 0 else max(tp, p)
            sl, tp = round(sl, sym["digits"]), round(tp, sym["digits"])
            left, sent, bad = v, 0, None
            self.keep(day=today, plan=dict(side=side, sl=sl, tp=tp, S=S, point=sym["point"], symbol=sym["name"], digits=sym["digits"], day=today))      # one decision a day: from here on no second try after a restart
            while left >= sym["min"] - 1e-9:                         # above the largest order: several
                q = floor_to(min(left, sym["max"]), sym["step"])
                try:
                    r = self.api.call("POST", "/v1/positions", body={"symbol": sym["name"], "side": "BUY" if side > 0 else "SELL", "volume": q, "slPrice": sl, "tpPrice": tp,
                                                                 "comment": TAG + today}, once=True, patience=45)
                    sent += 1
                    if r.get("positionId"):
                        self.keep(ids=(self.state.get("ids", []) + [str(r["positionId"])])[-500:])
                except ApiError as e:
                    bad = e
                    break
                left = round(left - q, 8)
            self.clock.sleep(1)
            pos = self.mine(sym["name"])
            self.log("entry", "ok" if pos else "FAILED", f"{sent} order(s)", f"size {v}", f"stop {sl}", f"target {tp}", bad or "")
            if pos:
                return self.manage(pos)
            if sent:                                                 # opened and already closed again
                return self.finish(today)
            if bad.status not in (400, 409, 500, 503) or bad.kind in ("trading/session-closed", "trading/not-allowed-to-trade", "trading/not-enough-margin"):
                break
            self.clock.sleep(2)                                      # refused, nothing open: new quote, new order
        return self.skip(today, f"order refused: {bad}")

    # ------------------------------------------------ the open trade
    def close(self, p, why):
        for _ in range(3):
            try:
                self.api.call("POST", f"/v1/positions/{urllib.parse.quote(str(p['id']))}/close", once=True, patience=20)
                self.log("flat", why, "ok")
                return True
            except ApiError as e:
                if e.status == 404:
                    return True
                self.log("flat", why, f"FAILED {e}")
                self.clock.sleep(3)
        return False

    def manage(self, pos):
        plan = self.state.get("plan") or {}
        day = ny(int(pos[0]["openTime"]) / 1000).strftime("%Y-%m-%d")
        flat = at(day, min(self.early.get(day, FLAT), FLAT))
        checked, warned, begin = False, False, self.clock.now()
        while pos:
            now = self.clock.now()
            for p in pos:
                if now >= flat:
                    self.close(p, "end of the session")
                    continue
                if plan.get("day") == day and p.get("slPrice") is None:            # never without a stop
                    try:
                        self.api.call("PATCH", f"/v1/positions/{urllib.parse.quote(str(p['id']))}", body={"slPrice": plan["sl"], "tpPrice": plan["tp"]}, patience=15)
                        self.log("stop", "was missing, placed")
                    except ApiError as e:
                        self.log("stop", f"missing and refused: {e}")
                        self.close(p, "no stop possible")
                        continue
                if not checked and plan.get("point") and p.get("profit") is not None:  # is a point worth what the platform said?
                    move = (float(p["currentPrice"]) - float(p["openPrice"])) * plan["side"]
                    if abs(move) >= 3:
                        checked = True
                        r = float(p["profit"]) / (move * plan["point"] * float(p["volume"]))
                        if not 0.8 < r < 1.25:
                            self.keep(halt=f"one point is worth {r:.2f} times what the platform's data says")
                            self.log("halt", self.state["halt"])
                            self.close(p, "wrong contract size")
            now = self.clock.now()
            self.clock.sleep(5 if now >= flat else min(4 if now < begin + 120 else 20, flat - now))      # closer watch at first, until a point's worth is checked
            try:
                pos = self.mine()
            except ApiError as e:
                if not warned:
                    self.log("warning", f"no contact: {e}. Stop and target stay with CMC")
                    warned = True
                self.clock.sleep(20)
        return self.finish(day)

    def finish(self, day):
        rows = []
        for _ in range(5):                                           # the closed trade can appear a little later
            try:
                rows = self.closed(at(day, OPEN))
            except ApiError:
                pass
            if rows:
                break
            self.clock.sleep(5)
        total = sum(float(p.get("netProfit") or 0) for p in rows)
        why = ", ".join(sorted({str(p.get("closeReason")) for p in rows})) or "not in the history yet"
        self.log("exit", why, f"result {total:+.2f}")
        self.keep(done=day, trades=self.state.get("trades", 0) + 1, last=f"{day}: {total:+.2f}")
        return f"trade closed, result {total:+.2f}"

    def skip(self, today, why):
        self.keep(day=today, done=today)
        self.log("skip", why)
        return why

    # ------------------------------------------------ one plain file on the desktop
    def status(self, news):
        lines = ["CMC BOT", "", news]
        try:
            bal = self.balance()[0]
            size, stage = self.cfg.get("size"), self.cfg.get("stage")
            two = f", phase {(self.state.get('phase') or {}).get('n', 1)} of 2" if self.prog() == "classic" and stage == "challenge" else ""
            lines += [f"Balance: {bal:.2f}", f"Stage: {({'challenge': 'challenge', 'funded': 'funded, before the first payout', 'paid': 'funded, after the first payout'}).get(stage, stage)}{two}"]
            if stage in ("funded", "paid") and size and bal - size >= MIN_REQUEST and not self.mine():
                lines[2:2] = [f"DO THIS: ask CMC for a payout now ({bal - size:.2f} profit, your share about {0.8 * (bal - size):.2f}).", ""]
        except (ApiError, KeyError, ValueError):
            lines.append("No contact with CMC right now.")
        lines += [f"Trades so far: {self.state.get('trades', 0)}", f"Last trade: {self.state.get('last', 'none')}", f"Updated: {datetime.now():%Y-%m-%d %H:%M}"]
        for d in (self.cfg.get("desktop"), self.dir):
            if d and os.path.isdir(d):
                try:
                    with open(os.path.join(d, "CMC BOT STATUS.txt"), "w", encoding="utf-8") as f:
                        f.write("\n".join(lines) + "\n")
                    return
                except OSError:
                    continue

    def check(self):
        """what START shows; reads only"""
        a = self.account()
        sym = self.symbol()
        bal, _, _ = self.balance()
        bid, ask = self.api.quote(sym["name"])
        out = dict(platform=self.api.call("GET", "/v1/platform-details").get("brokerName"), balance=bal, symbol=sym["name"], dollars_per_point_per_lot=sym["point"], smallest_lot=sym["min"], lot_step=sym["step"],
                   largest_order=sym["max"], leverage_account=a.get("leverage"), leverage_symbol=sym["lev"], spread=round(ask - bid, 2), price=bid, account_type=a.get("accountType"),
                   clock_shift=round(self.clock.shift, 1))
        out["median_range"] = round(self.history(sym, ny(self.clock.now()).strftime("%Y-%m-%d")), 2)
        S = F * out["median_range"]
        size = next((s for s in RISK if 0.85 < bal / s < 1.6), None)      # one winning trade can add 19%
        out["account_size"] = size
        if size:
            v = self.volume(sym, 1.0, size, S, ask, bal, bal, False)
            out["example_lots_at_1%"] = v
            if v < sym["min"]:
                raise Stop("The smallest lot is too big for this account.")
            if sym["lev"] and 0.48 * sym["lev"] < MAX_LEV:
                out["note"] = f"leverage 1:{sym['lev']:.0f} on this market limits the size; 1:50 or more is better"
        return out


# ---------------------------------------------------------------- start
class Lock:
    """one bot at a time"""
    def __init__(self, folder):
        self.f = open(os.path.join(folder, "cmc_lock"), "a+")

    def take(self):
        try:
            if os.name == "nt":
                import msvcrt
                self.f.seek(0)
                msvcrt.locking(self.f.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(self.f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return True
        except OSError:
            return False


def awake(on):
    if os.name == "nt":
        import ctypes
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000001 if on else 0x80000000)


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    cmd = argv[0] if argv else "check"
    if cmd == "setup":
        token = (os.environ.get("CMC_TOKEN") or "").strip()
        if token:
            with open(os.path.join(here, "cmc_key.txt"), "w", encoding="ascii") as f:
                f.write(token)
    lock = Lock(here)
    if not lock.take():
        print("The bot is already running.")
        return 3 if cmd not in ("run", "guard") else 0
    bot = None
    try:
        bot = Bot(here)
        if cmd in ("check", "setup"):
            r = bot.check()
            for k, v in r.items():
                print(f"{k}: {v}")
            if cmd == "setup":
                if not r["account_size"]:
                    raise Stop("The bot is tested for $10K and $100K accounts only.")
                prog = "classic" if "classic" in argv[2:3] else "direct"
                if prog == "classic" and "classic" not in RISK[r["account_size"]]:
                    raise Stop("Classic is tested for $10K accounts only.")
                made = bot.account().get("createTime")
                same = made and made == bot.cfg.get("made") and argv[1] == bot.cfg.get("stage") and prog == bot.prog()      # START again on the same account: go on where it was
                bot.cfg.update(stage=argv[1], programme=prog, made=made, size=r["account_size"], nodays="nodays" in argv[2:], desktop=os.environ.get("CMC_DESKTOP") or "")
                bot.save("cmc_config.json", bot.cfg)
                keep = {k: bot.state[k] for k in ("trades", "last") if k in bot.state} if same or argv[1] != "challenge" else {}
                old = bot.state.get("phase") if same else None
                if prog == "classic" and argv[1] == "challenge":
                    if "2" in argv[3:4]:
                        keep["phase"] = old if old and old.get("n") == 2 else {"n": 2}
                    elif old and "1" not in argv[3:4]:
                        keep["phase"] = old
                bot.state = dict(keep, symbol=r["symbol"])
                bot.save("cmc_state.json", bot.state)
                bot.status("Set up. Nothing to do.")
            return 0
        if cmd == "guard" and not (bot.cfg.get("stage") and bot.needed()):
            return 0
        if cmd in ("run", "guard"):
            awake(True)
            if bot.state.get("halt"):
                raise Stop("The bot stopped itself: " + bot.state["halt"] + ". Send cmc_journal.csv to Claude.")
            r = bot.tonight()
            print(r)
            if r not in ("not the right hour", "tonight is already decided"):
                bot.status(r)
            return 0
        print(__doc__)
        return 2
    except (Stop, ApiError) as e:
        if cmd == "guard" and bot is None:
            return 0
        text = str(e)
        if isinstance(e, ApiError):
            text = {401: "CMC does not accept the key. Make a new one and double-click START.", 403: "The key has no right to trade. Make a new one with full access and double-click START."}.get(e.status, "CMC's platform refused or did not answer: " + text)
        print("PROBLEM: " + text)
        if bot is not None:
            bot.log("problem", text)
            bot.status("PROBLEM: " + text)
        return 1
    except Exception as e:                                           # a mistake in the bot: say so; the guard starts it again within 10 minutes
        if bot is not None:
            bot.log("problem", f"{type(e).__name__}: {e}")
            bot.status(f"PROBLEM: {type(e).__name__}: {e}. Send cmc_journal.csv to Claude.")
        raise
    finally:
        awake(False)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
