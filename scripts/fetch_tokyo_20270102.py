"""TOKYO (docs/PREREG_TOKYO_20270102.md, amendment 1): one-minute BID bars of the Japanese index for the days in data/public/cfdopen2_trades.csv.
Order: winners and losers of the unfiltered trade in turn, each in random order (the price server answers only a few files a minute).
Raw prices stay in data/cache (not committed). Run: uv run python -m scripts.fetch_tokyo_20270102 WORKERS [SECONDS]"""
import os
import random
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

OUT = "data/cache/tokyo"
URL = "https://datafeed.dukascopy.com/datafeed/JPNIDXJPY/{}/{:02d}/{:02d}/BID_candles_min_1.bi5"


def order():
    t = pd.read_csv("data/public/cfdopen2_trades.csv", parse_dates=["day"])
    t = t[t["index"] == "NIKKEI"].sort_values("day")
    w, l = (t[m].day.tolist() for m in (t.pts > 0, t.pts <= 0))
    r = random.Random(1)
    r.shuffle(w)
    r.shuffle(l)
    out = [d for p in zip(w, l) for d in p]
    return out + l[len(w):]


def get(d):
    """-> code and seconds of one request; a file is kept only when it came complete (code 200)"""
    f = f"{OUT}/{d:%Y%m%d}.bi5"
    if os.path.exists(f):
        return "have", 0.
    if time.time() > END:
        return "stop", 0.
    r = subprocess.run(["curl", "-s", "-A", "Mozilla/5.0", "--max-time", "60", "-o", f + ".part", "-w", "%{http_code} %{time_total}", URL.format(d.year, d.month - 1, d.day)], capture_output=True, text=True)
    code, sec = (r.stdout.split() + ["000", "0"])[:2]
    if r.returncode == 0 and code == "200":
        os.replace(f + ".part", f)
    else:
        time.sleep(2)                                                      # the server is busy: wait a little before the next day
    return code if r.returncode == 0 else f"cut{r.returncode}", float(sec)


if __name__ == "__main__":
    END = time.time() + (float(sys.argv[2]) if len(sys.argv) > 2 else 1e9)
    os.makedirs(OUT, exist_ok=True)
    days, t0, log = order(), time.time(), {}
    for rnd in range(6):
        todo = [d for d in days if not os.path.exists(f"{OUT}/{d:%Y%m%d}.bi5")]
        if not todo or time.time() > END:
            break
        with ThreadPoolExecutor(int(sys.argv[1])) as ex:
            for k, (c, s) in enumerate(ex.map(get, todo), 1):
                if c == "stop":
                    continue
                log.setdefault(c, []).append(s)
                if k % 20 == 0 or END < 1e12 and k % 5 == 0:
                    print(f"{time.time() - t0:5.0f}s round {rnd} {k}/{len(todo)} " + "  ".join(f"{a}: {len(b)} ({sum(b) / len(b):.1f}s)" for a, b in sorted(log.items())), flush=True)
    print("DONE", {a: len(b) for a, b in log.items()}, flush=True)
