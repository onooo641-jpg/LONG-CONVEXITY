"""The CMC stand-in over HTTP on this PC, with its own clock (09:32:30 New York on a made-up day): python cmc_http.py PORT TOKEN"""
import sys
import time
from email.utils import formatdate
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_cmc_bot as T  # noqa: E402

SHIFT = T.B.at(T.DAY, 572) + 30 - time.time()


class Real:
    def now(self):
        return time.time() + SHIFT

    def sleep(self, s):
        pass


bars = [b if b[0] < T.B.at(T.DAY, 576) else (b[0], T.P + 60, T.P + 61, T.P - 200, T.P - 150) for b in T.make("flat")]      # falls through the stop in the first minute
fake, lock, token = T.FK.Fake(Real(), bars, latency=0), Lock(), sys.argv[2]


class H(BaseHTTPRequestHandler):
    def date_time_string(self, timestamp=None):
        return formatdate(time.time() + SHIFT, usegmt=True)

    def go(self):
        n = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(n)
        if self.headers.get("Authorization") != "Bearer " + token:
            status, h, body = 401, {}, b'{"type":"error://trader-api/unauthorized","status":401}'
        else:
            import json
            with lock:
                status, h, body = fake(self.command, self.path, json.loads(raw) if raw else None, self.headers)
        self.send_response(status)
        for k, v in h.items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
        if status not in (200, 201):
            print(self.command, self.path, status, flush=True)

    do_GET = do_POST = do_PATCH = go

    def log_message(self, *a):
        pass


ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
