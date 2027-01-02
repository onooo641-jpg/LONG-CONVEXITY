"""TOKYO (docs/PREREG_TOKYO_20270102.md, amendment 1): one-minute BID bars of the Japanese index for the days in data/public/cfdopen2_trades.csv.
Order: winners and losers of the unfiltered trade in turn, each in random order (the price server answers only a few files a minute).
Raw prices stay in data/cache (not committed). Run: uv run python -m scripts.fetch_tokyo_20270102 CONNECTIONS"""
import os
import random
import subprocess
import sys
import time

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


def lists(k):
    """k lists for k lasting connections (the server is slow to open new ones, so each connection fetches many days); a busy answer (503) makes that connection wait 3 seconds"""
    todo = [d for d in order() if not os.path.exists(f"{OUT}/{d:%Y%m%d}.bi5")]
    for j in range(k):
        with open(f"{OUT}/list{j}.cfg", "w") as f:
            f.writelines(f'url = "{URL.format(d.year, d.month - 1, d.day)}"\noutput = "{OUT}/{d:%Y%m%d}.bi5"\n' for d in todo[j::k])
    return len(todo)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    k = int(sys.argv[1])
    for rnd in range(12):
        n = lists(k)
        print(f"{time.strftime('%H:%M:%S')} round {rnd}: {n} days missing", flush=True)
        if not n:
            break
        P = [subprocess.Popen(["curl", "-s", "--fail", "--remove-on-error", "-A", "Mozilla/5.0", "--max-time", "60", "--retry", "10", "--retry-delay", "3", "-w", "%{http_code} %{time_total} %{num_connects}\n", "-K", f"{OUT}/list{j}.cfg"],
                              stdout=open(f"{OUT}/log{j}.txt", "a")) for j in range(k)]
        for p in P:
            p.wait()
        time.sleep(20)
    print("DONE", flush=True)
