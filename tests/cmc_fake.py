"""Stand-in for the Match-Trader Trader API (docs/PREREG_CMCBOT_20261227.md): checks every request like the real one and plays 1-minute bars.

Bars: sorted list of (epoch second, open, high, low, close) = BID prices. The price during a minute is the close of the minute before
(so an order in the first seconds fills where the reference program enters), and a minute's high and low hit the stop (first) or the target when it ends.
"""
import bisect
import json
import uuid
from urllib.parse import parse_qs, urlsplit

LIMIT = {"account": 10, "account-summary": 20, "symbols": 10, "quotes": 60, "candles": 20, "positions": 20, "closed-positions": 20, "ledgers": 20, "platform-details": 10}


class SimClock:
    def __init__(self, t):
        self.t = float(t)

    def now(self):
        return self.t

    def sleep(self, s):
        self.t += max(0.0, s)

    def learn(self, _):
        pass


class Err(Exception):
    def __init__(self, status, kind):
        self.status, self.kind = status, kind


class Fake:
    def __init__(self, clock, bars, balance=10_000.0, spread=1.6, point=1.0, true_point=None, lev=100, step=0.01, vmin=0.01, vmax=1000.0, latency=0.15):
        self.clock, self.bars, self.t = clock, bars, [b[0] for b in bars]
        self.balance, self.spread, self.point, self.true, self.lev = balance, spread, point, true_point or point, lev
        self.step, self.vmin, self.vmax, self.latency = step, vmin, vmax, latency
        self.open, self.done, self.book, self.keys, self.hits = [], [], [], {}, {}
        self.created, self.n, self.seen = clock.now() - 86400, 0, clock.now()
        self.right, self.fault, self.drop_stop, self.lowest, self.log = "FULL", None, False, balance, []
        self.name, self.extra, self.strip_comment, self.m1_from, self.over = "NDAQ100.cmc", [], False, 0, 0
        self.candle_delay = 0.0

    # ---- market
    def bid(self, t=None):
        i = bisect.bisect_left(self.t, (t or self.clock.now()) // 60 * 60) - 1
        return self.bars[i][4]

    def fill(self, p, bid, why, t):
        x = bid if p["side"] == "BUY" else bid + self.spread
        s = 1 if p["side"] == "BUY" else -1
        gross = (x - p["openPrice"]) * s * p["volume"] * self.true
        com = 0.000025 * self.true * p["volume"] * (x + p["openPrice"])
        self.balance += gross - com
        self.open.remove(p)
        self.done.append(dict(p, closePrice=x, closeReason=why, closeTime=int(t * 1000), profit=gross, netProfit=gross - com, uid=str(uuid.uuid4())))
        self.book.append(dict(id=str(uuid.uuid4()), type="CLOSE_POSITION", amount=gross - com, timestamp=int(t * 1000), comment=""))

    def advance(self):
        now = self.clock.now()
        if self.open:
            i = bisect.bisect_left(self.t, self.seen // 60 * 60)
            while i < len(self.t) and self.t[i] + 60 <= now and self.open:
                t, _, h, lo, _ = self.bars[i]
                worst = 0.0
                for p in list(self.open):
                    s = 1 if p["side"] == "BUY" else -1
                    if t < p["openTime"] // 60000 * 60:
                        continue
                    off = 0 if s > 0 else self.spread
                    lo_, hi_ = lo + off, h + off
                    sl, tp = p["slPrice"], p["tpPrice"]
                    if sl is not None and (lo_ <= sl if s > 0 else hi_ >= sl):
                        self.fill(p, sl - off, "STOP_LOSS", t + 59)
                    elif tp is not None and (hi_ >= tp if s > 0 else lo_ <= tp):
                        self.fill(p, tp - off, "TAKE_PROFIT", t + 59)
                    else:
                        worst += ((lo_ if s > 0 else hi_) - p["openPrice"]) * s * p["volume"] * self.true
                self.lowest = min(self.lowest, self.balance + worst)
                i += 1
        self.seen = max(self.seen, now)

    # ---- the API
    def __call__(self, method, path, body, headers):
        self.clock.sleep(self.latency)
        self.advance()
        now, u = self.clock.now(), urlsplit(path)
        parts, q = u.path.strip("/").split("/"), parse_qs(u.query)
        assert parts[0] == "v1", path
        try:
            f = self.fault(method, u.path, self) if self.fault else None
            if isinstance(f, int):
                raise Err(f, {429: "too-many-requests", 401: "unauthorized", 403: "forbidden", 503: "upstream-unavailable"}.get(f, "internal"))
            if f == "down":
                raise OSError("no connection")
            name = parts[1]
            key = (method, name, parts[-1] == "close")
            h = self.hits.setdefault(key, [])
            h[:] = [x for x in h if now - x < 60]
            if len(h) >= (LIMIT[name] if method == "GET" else 60):
                self.over += 1
                raise Err(429, "too-many-requests")
            h.append(now)
            if method == "GET":
                out = 200, self.get(name, q, now)
            else:
                out = self.write(method, parts, body, headers, now)
            if f == "lost":
                raise OSError("answer lost")
            status, obj = out
            return status, {}, json.dumps(obj).encode() if obj is not None else b""
        except Err as e:
            return e.status, {"Retry-After": "3"} if e.status == 429 else {}, json.dumps({"type": "error://trader-api/" + e.kind, "status": e.status, "detail": ""}).encode()

    def value(self, p):
        x = self.bid() + (0 if p["side"] == "BUY" else self.spread)
        return x, (x - p["openPrice"]) * (1 if p["side"] == "BUY" else -1) * p["volume"] * self.true

    def get(self, name, q, now):
        if name == "account":
            return dict(login="1", accountType="DEMO", currency="USD", leverage=self.lev, accessRight=self.right, createTime=int(self.created * 1000))
        if name == "account-summary":
            pnl = sum(self.value(p)[1] for p in self.open)
            m = sum(p["volume"] * self.true * p["openPrice"] / self.lev for p in self.open)
            return dict(balance=round(self.balance, 2), credit=0, equity=round(self.balance + pnl, 2), margin=m, freeFunds=self.balance + pnl - m, profit=pnl)
        if name == "platform-details":
            return dict(brokerName="CMC stand-in", platformUrl="https://example.invalid")
        if name == "symbols":
            base = dict(alias="US NDAQ 100", description="US NDAQ 100 (Nasdaq 100)", type="CFD", baseCurrency="USD", quoteCurrency="USD", pricePrecision=2, volumePrecision=2, volumeMin=self.vmin, volumeMax=self.vmax,
                        volumeStep=self.step, contractSize=self.point, multiplier=1, divider=1, leverage=self.lev, sizeOfOnePoint=0.01, commissionMin=0, terminationType="UNDEFINED", sessionOpen=True)
            return dict(symbols=[dict(base, symbol="US30.cmc", alias="US 30", description="US 30 (Dow Jones)"), dict(base, symbol=self.name)] + [dict(base, **e) for e in self.extra])
        if name == "quotes":
            assert q["symbol"] == [self.name]
            b = self.bid()
            return dict(quotes=[dict(symbol=self.name, alias="US NDAQ 100", bid=round(b, 2), ask=round(b + self.spread, 2), timestamp=int(now * 1000))])
        if name == "candles":
            iv = {"M1": 60, "M5": 300}[q["interval"][0]]
            limit, a, z = int(q.get("limit", ["100"])[0]), int(q["from"][0]) / 1000, int(q["to"][0]) / 1000
            if q["symbol"] != [self.name] or not 1 <= limit <= 750 or a > z:
                raise Err(400, "bad-request")
            i, k = bisect.bisect_left(self.t, a), bisect.bisect_right(self.t, min(z, now - self.candle_delay))
            rows = [b for b in self.bars[i:k] if iv > 60 or b[0] >= self.m1_from]
            if iv > 60:
                g = {}
                for t, o, h, lo, c in rows:
                    x = g.setdefault(t // iv * iv, [o, h, lo, c])
                    x[1], x[2], x[3] = max(x[1], h), min(x[2], lo), c
                rows = [(t, *x) for t, x in sorted(g.items())]
            out = []
            for t, o, h, lo, c in rows[-limit:]:
                if t + iv > now - self.candle_delay:                 # still forming: a wrong, unfinished candle
                    h = lo = c = o + 777.0
                out.append(dict(timestamp=t * 1000, open=o, high=h, low=lo, close=c, tickCount=9))
            return dict(symbol=self.name, interval=q["interval"][0], candles=out)
        if name == "positions":
            out = []
            for p in self.open:
                x, v = self.value(p)
                out.append(dict(p, currentPrice=x, profit=v, netProfit=v, commission=0, swap=0, margin=1, comment="" if self.strip_comment else p["comment"]))
            return dict(positions=out)
        a, z, limit = int(q["from"][0]), int(q["to"][0]), int(q.get("limit", ["100"])[0])
        assert limit <= 500
        if name == "closed-positions":
            return dict(closedPositions=[dict(p, comment="" if self.strip_comment else p["comment"]) for p in self.done if a <= p["closeTime"] <= z][::-1][:limit])
        if name == "ledgers":
            return dict(ledgers=[x for x in self.book if a <= x["timestamp"] <= z and ("type" not in q or x["type"] in q["type"])][::-1][:limit])
        raise Err(404, "not-found")

    def write(self, method, parts, body, headers, now):
        if method == "PATCH":
            p = next((p for p in self.open if p["id"] == parts[2]), None)
            if p is None:
                raise Err(404, "position-not-found")
            self.check_levels(p["side"], body.get("slPrice"), body.get("tpPrice"))
            p.update({k: body[k] for k in ("slPrice", "tpPrice") if k in body})
            return 204, None
        key = str(uuid.UUID(headers["Idempotency-Key"]))             # the bot must always send one
        same = json.dumps([parts, body])
        if key in self.keys:
            old, r, t = self.keys[key]
            assert old == same and now - t < 300
            if isinstance(r, Err):
                raise r
            return r
        try:
            r = self.act(parts, body, now)
        except Err as e:
            r = e
        self.keys[key] = same, r, now
        if isinstance(r, Err):
            raise r
        return r

    def check_levels(self, side, sl, tp):
        b, s = self.bid(), 1 if side == "BUY" else -1
        x = b if s > 0 else b + self.spread
        for lv, d in ((sl, -1), (tp, 1)):
            if lv is not None and ((lv - x) * s * d <= 0 or abs(round(lv, 2) - lv) > 1e-9):
                raise Err(400, "trading-validation-failed")

    def act(self, parts, body, now):
        if parts[-1] == "close":
            p = next((p for p in self.open if p["id"] == parts[2]), None)
            if p is None:
                raise Err(404, "position-not-found")
            self.fill(p, self.bid(), "MARKET", now)
            return 204, None
        if self.right != "FULL":
            raise Err(409, "trading/not-allowed-to-trade")
        v = body["volume"]
        if body["symbol"] != self.name or not self.vmin - 1e-9 <= v <= self.vmax + 1e-9 or abs(v / self.step - round(v / self.step)) > 1e-6:
            raise Err(400, "trading-validation-failed")
        self.check_levels(body["side"], body.get("slPrice"), body.get("tpPrice"))
        x = self.bid() + (self.spread if body["side"] == "BUY" else 0)
        if v * self.true * x / self.lev > self.get("account-summary", {}, now)["freeFunds"]:
            raise Err(409, "trading/not-enough-margin")
        self.n += 1
        pid = f"p{self.n}"
        self.open.append(dict(id=pid, symbol=self.name, alias="US NDAQ 100", side=body["side"], volume=v, openTime=int(now * 1000), openPrice=x, slPrice=None if self.drop_stop else body.get("slPrice"),
                              tpPrice=None if self.drop_stop else body.get("tpPrice"), comment=body.get("comment", "")))
        self.log.append((now, dict(body), x))
        return 201, dict(positionId=pid)
