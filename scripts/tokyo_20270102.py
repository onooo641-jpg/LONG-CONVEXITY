"""TOKYO (docs/PREREG_TOKYO_20270102.md): the bot's opening trade on the Japanese index, clean mornings only.
uv run python -m scripts.tokyo_20270102 check | pilot | s1"""
import lzma
import os
import struct
import sys

import numpy as np
import pandas as pd

RAW = "data/cache/tokyo"


def bars(d):
    """minute -> open, high, low, close (bid) of one UTC day; only minutes with ticks"""
    f = f"{RAW}/{d:%Y%m%d}.bi5"
    if not os.path.exists(f):
        return None
    b = open(f, "rb").read()
    b = lzma.decompress(b) if b else b
    a = np.array([struct.unpack(">IIIIIf", b[i:i + 24]) for i in range(0, len(b) - 23, 24)], float).reshape(-1, 6)
    a = a[a[:, 5] > 0]
    return {int(r[0] // 60): (r[1] / 1000, r[4] / 1000, r[3] / 1000, r[2] / 1000) for r in a}


def score(m):
    """side and clean score at 09:06 Tokyo (00:06 UTC) from the closed bars 09:00-09:05"""
    k = [x for x in range(6) if x in m]
    if 0 not in k or 5 not in k:
        return np.nan, np.nan
    mv = m[5][3] - m[0][0]
    r = max(m[x][1] for x in k) - min(m[x][2] for x in k)
    return np.sign(mv), abs(mv) / r if r > 0 else 0.


def table():
    t = pd.read_csv("data/public/cfdopen2_trades.csv", parse_dates=["day", "ent", "ex"])
    t = t[t["index"] == "NIKKEI"].sort_values("day").reset_index(drop=True)
    side, eff, op = [], [], []
    for d in t.day:
        m = bars(d)
        a, b = score(m) if m else (np.nan, np.nan)
        side.append(a)
        eff.append(b)
        op.append(m[6][0] if m and 6 in m else np.nan)
    t["side"], t["eff"], t["op"], t["have"] = side, eff, op, [os.path.exists(f"{RAW}/{d:%Y%m%d}.bi5") for d in t.day]
    t["y"], t["win"] = t.day.dt.year, t.pts > 0
    return t


def weights(t):
    """1 / share of the winners (losers) that are downloaded: the sample stands for all days"""
    w = np.zeros(len(t))
    ok = t.have & t.eff.notna()
    for g in (True, False):
        m = t.win == g
        w[m & ok] = m.sum() / max((m & ok).sum(), 1)
    return w


def mean(r, w):
    return float((r * w).sum() / w.sum()) if w.sum() else np.nan


def boot(t, r, pick, n=2000):
    """t value of the weighted average: days redrawn inside winners and losers"""
    g, out = np.random.default_rng(1), []
    ok = np.flatnonzero((t.have & t.eff.notna()).to_numpy())
    win, r, pick = t.win.to_numpy(), r.to_numpy(), pick.to_numpy()
    W, L = ok[win[ok]], ok[~win[ok]]
    a, b = win.sum() / len(W), (~win).sum() / len(L)
    for _ in range(n):
        # the number of winners itself is random too
        k = g.binomial(len(win), win.mean())
        i, j = g.choice(W, len(W)), g.choice(L, len(L))
        wi, wj = a * k / win.sum() * pick[i], b * (len(win) - k) / (~win).sum() * pick[j]
        out.append((((r[i] * wi).sum() + (r[j] * wj).sum()) / (wi.sum() + wj.sum())))
    return mean(r[ok] * 1., np.where(win[ok], a, b) * pick[ok]) / np.std(out), float(np.std(out))


def cost(t, how):
    return t.cost if how == "real" else t.px * how * 1e-4


def check(t):
    h = t[t.have]
    print(f"days downloaded {len(h)} of {len(t)}; without the 09:00 or 09:05 bar {h.eff.isna().sum()}")
    o = h[h.op.notna()]
    print(f"entry price equals the saved trade's: {(abs(o.op - o.px) < .6).sum()} of {len(o)}; side equal: {(o.side == o.d).sum()} of {o.side.notna().sum()}")
    bad = o[(abs(o.op - o.px) >= .6) | (o.side != o.d)]
    print(bad[["day", "px", "op", "d", "side", "eff"]].head(10).to_string() if len(bad) else "no difference")


def show(t):
    w = pd.Series(weights(t), t.index)
    g = t.pts / t.S
    ok = t.have & t.eff.notna()
    print(f"{ok.sum()} days: {(ok & t.win).sum()} of {t.win.sum()} winners, {(ok & ~t.win).sum()} of {(~t.win).sum()} losers; share of clean mornings {mean(t.eff[ok] >= .5, w[ok]):.0%}")
    for nm, m in (("clean", t.eff >= .5), ("messy", t.eff < .5), ("all", t.eff >= 0)):
        line = f"{nm:6s}"
        for how in (1.5, "real", 1., 2., 3.):
            r = (t.pts - cost(t, how)) / t.S
            v, se = boot(t, r, m)
            line += f" | {how if how == 'real' else f'{how:g} bp'} {mean(r[ok], (w * m)[ok]):+.3f} (t {v:+.1f})"
        print(line + f" | before costs {mean(g[ok], (w * m)[ok]):+.3f} | win {mean((t.pts > 0)[ok] * 1., (w * m)[ok]):.0%} | 8-stop hits {mean((g >= 7.9)[ok] * 1., (w * m)[ok]):.1%} | days {int((ok & m).sum())}")
    return w


if __name__ == "__main__":
    t = table()
    a = sys.argv[1]
    check(t)
    if a == "pilot":
        show(t)
    if a == "s1":
        w = show(t)
        ok, c = t.have & t.eff.notna(), t.eff >= .5
        r = (t.pts - cost(t, 1.5)) / t.S
        for nm, m in [("2018-21", t.y <= 2021), ("2022-26", t.y >= 2022), ("2018-23", t.y <= 2023), ("2024-26", t.y >= 2024)] + [(str(y), t.y == y) for y in range(2018, 2027)]:
            print(f"  {nm}: clean {mean(r[ok], (w * (m & c))[ok]):+.3f} ({int((ok & m & c).sum())} days)  messy {mean(r[ok], (w * (m & ~c))[ok]):+.3f}  (1.5 bp)")
