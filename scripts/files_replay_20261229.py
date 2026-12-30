"""Do the bot's settings files trade like the simulator behind the tables? The simulator runs twice on the same histories: once with its own settings, once with every
decision (trade, wait, smallest trade, size, size limit) taken from the .set files the way mt5/OpeningDriveScaled.mq5 reads them. The money must be identical.
COSTLIM=1 uv run python -m scripts.files_replay_20261229 [histories] [names]"""
import multiprocessing as mp
import sys
from dataclasses import replace
from functools import lru_cache
from pathlib import Path

ARGS = sys.argv[1:]
sys.argv = ["x"]

import numpy as np

import scripts.extras_20261229 as E
import scripts.samefirm_20261229 as M

N, R, DIR = M.N, M.R, Path(__file__).resolve().parents[1] / "00_JX_START_HERE/presets"
KEY = {"Finotive 1-Phase 10K": "finotive10k", "Blueberry Prime 10K": "blueberry_prime10k", "Blueberry Flex 10K": "blueberry_flex10k", "WSFunded Ultra 10K": "wsfunded10k", "BrightFunded 10K": "brightfunded10k",
       "FXIFY Pay Later 200K 10K": "fxify10k", "FTMO Swing 10K": "ftmo10k", "AIFO 2-Step 10K": "aifo10k", "Audacity 2-Step": "audacity2step10k", "FundingPips 10K": "fundingpips10k"}
SECOND = {"FTMO Standard 10K": ("ftmo_standard10k", E.FT, "2.4% x1 / 2.40%"), "Finotive 1-Phase 10K at 20x": ("finotive20x10k", E.FI, "2.4% x1 / 1.65%")}      # EXTRAS (29 Dec): the stronger versions
KEY.update({k: v[0] for k, v in SECOND.items()})


PICK = dict(c0=.024, m0=1., q0=1., f0=.018, k0=1, c1=.024, m1=1., f1=.024, g=())      # Audacity 2-Step, SAMEFIRM stage 3


@lru_cache(None)
def read(name):
    return dict(x.split("=", 1) for x in (DIR / f"{name}.set").read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))


@lru_cache(None)
def ahead(key):
    """fees-ahead file of this account: (name, dollars) or None"""
    f = [x.stem for x in DIR.glob(f"{key}_funded_once_*_ahead.set")]
    return (f[0], 308. if key == "fundingpips10k" else float(f[0].split("_")[-2])) if f else None      # setup.ps1 switches at $308


def file(key, ph, funded, ever, money):
    """the file loaded at this moment, as the pages tell Jx"""
    has = lambda n: (DIR / f"{key}_{n}.set").exists()
    if not funded and key == "fundingpips10k":                              # plan C (29 Dec): clean mornings only until the first payout, then every morning
        return read(f"{key}_challenge_budget154" if ever else f"{key}_challenge_until_first_payout")
    if not funded:
        return read(f"{key}_challenge_phase2" if ph and has("challenge_phase2") else f"{key}_challenge")
    if not ever and has("funded_until_first_payout"):                       # SPAREDAYS (29 Dec): FTMO, closes at +3% until the first payout
        return read(f"{key}_funded_until_first_payout")
    x = ahead(key)
    if ever and x and money >= x[1]:
        return read(x[0])
    return read(f"{key}_funded_after_first_payout" if ever and has("funded_after_first_payout") else f"{key}_funded")


def decide(f, funded, b, clean, first):
    """OpeningDriveScaled.mq5, SendSignal: b = closed profit in % of the account; first = no trade yet since the last payout -> (what, risk, size limit)"""
    g = lambda k: float(f[k])
    if funded and f["InpIsFunded"] == "false":                              # the funded account run in challenge mode until the first payout
        assert g("InpPassPct") > 0 and g("InpAccountSize") == 1e4 and g("InpK") == 8
        if b >= g("InpPassPct") - 5e-5:
            return "pause", 0., 0.
        what, risk, lev = decide(f, False, b, clean, False)
        return ("tiny", .001, g("InpMaxLev")) if what == "none" and first else (what, risk, lev)      # the page: the first messy morning's smallest trade is placed by hand
    k = 50 if f["InpProgram"].startswith("Blueberry Flex 1-Step 10K") and not funded else 8                 # RUNNER (30 Dec): 50 = no target before the pass price (tests/test_runner_files.py)
    assert (f["InpIsFunded"] == "true") == funded and g("InpK") == k and g("InpAccountSize") == 1e4, f["InpProgram"]
    risk = g("InpRiskPct") if funded or g("InpEvalRiskPct") <= 0 else g("InpEvalRiskPct")
    if not funded and f["InpChalClean"]:
        v = [float(x) for x in (f["InpChalClean"] if clean >= .5 else f["InpChalMessy"]).split("/")]
        k = 0 if b <= -g("InpChalLossPct") / 3 else 1 if b < -1e-7 else 2 if b < g("InpPassPct") / 2 - 1e-7 else 3
        risk = v[k]
        if not risk:
            return "none", 0., 0.
    if funded and g("InpPausePct") > 0 and b >= g("InpPausePct") - 5e-5:
        return "pause", 0., 0.
    if funded and g("InpMinClean") > 0 and clean < g("InpMinClean"):
        return ("tiny", .001, g("InpMaxLev")) if first and g("InpClockLots") > 0 else ("none", 0., 0.)
    return "trade", risk / 100, g("InpMaxLev")


s, a, b = M.s, "        if not eap:\n", "        q = min(rk * K / S[i], (lv0 if lv0 and not ever else a.lv or F.lev)[funded] * K / PX[i])\n"
assert s.count(a) == s.count(b) == 1
s = s[:s.index(a)] + """        tiny = funded and not F.qdays and tiny
        what, rk, lvx = decide(files(ph, funded, ever, sum(v for w, v in ev if w <= t0)), funded, bal / K * 100, float(p["eff"][i]), tiny)
        if funded and what != "trade" and not F.qdays and t0 >= due and ready() and (a.ask or what == "pause"):
            pay(t0)
            done = N.wd_add(day, proc)
            start = done + 1 if proc else -1
            due = None if cyc else (done + F.every) * DAY + t0 % DAY
            continue
        if what in ("none", "pause"):
            continue
        tiny = what == "tiny"
        q = min(rk * K / S[i], lvx * K / PX[i])
""" + s[s.index(b) + len(b):]
s = M.sub(s, "def run_s(path, F, a,", "def run_f(path, F, a, files, decide,")
exec(s, R.__dict__)
LATER = "struck, due, start, ever = False, None, -1, False", "struck, due, start, ever = False, None, -1, True"      # a second version is only bought after a payout
exec(M.sub(M.sub(s, "def run_f(", "def run_f2("), *LATER), R.__dict__)
exec(M.sub(M.sub(M.s, "def run_s(", "def run_s2("), *LATER), R.__dict__)


LK, PZ = "lk, rx, pz, rs1 = 0., 1., None, False", "(a.g2[2] if ahead else a.pause)"
UNTIL = {"ftmo10k": .03}                                                    # closes here until the first payout; the files side takes it from the .set file
_lk = (float(read("ftmo10k_funded_until_first_payout")["InpPassPct"]) + .05) / 100
_f = M.sub(M.sub(s, "def run_f(", "def run_f3("), LK, LK.replace("0.,", f"{_lk!r},", 1))
_f = M.sub(_f, 'funded and what != "trade" and', 'funded and (what != "trade" or not ever) and')      # by hand: the first payout is asked for before the day's trade
exec(M.sub(_f, '(a.ask or what == "pause")', '(a.ask or what == "pause" or not ever)'), R.__dict__)
_t = M.sub(M.sub(M.s, "def run_s(", "def run_s3("), LK, LK.replace("0.,", ".03,", 1))
assert _t.count(PZ) == 2
exec(_t.replace(PZ, "(a.g2[2] if ahead else min(a.pause, lk - .0005) if not ever else a.pause)"), R.__dict__)


def same(x, y):
    """same money: dates equal, amounts within a dollar (the files carry rounded risks and limits)"""
    return len(x[0]) == len(y[0]) and x[1] == y[1] and all(p[0] == q[0] and abs(float(p[1]) - float(q[1])) < 1.0 for p, q in zip(x[0], y[0]))


def job(j):
    n, q, z, h = j
    if n == M.T.C.FP:
        F, x = M.FPP["1-Step Flex"], M.T.V[n][1]
        rule = lambda ph, b, clean, ev: .014 if clean else 0.
        a = R.Arm(tab=((.014,) * 8,), rf=x.rf0 / F.risk[1], rf0=x.rf00 / x.rf0, cf=.5, cf2=.5, ask=True, st=1, nwait=True, pause=x.pause, g2=(x.n1, x.rf1 / x.rf0, x.pause))      # without the $111 account
    elif n in SECOND:
        (F, a, _), rule = E.L[SECOND[n][1]][SECOND[n][2]], None
        x = read(KEY[n] + "_funded")
        assert not F.fed or (x["InpNewsHold"], x["InpNewsFile"]) == ("true", "news_fed_2027.csv")      # no funded trade on Fed days: both simulators skip them, the bot by this file
    elif n in M.CAND:
        F, lv = M.CAND[n][1], max(M.CAND[n][2])
        a, rule = M.two_part(F, PICK, lv)
    else:
        (F, a), rule = M.NOW[n], None
    a = replace(a, end=1) if z else a
    bad = [0, 0., 0.]
    for p in N.paths(q, 2261, h):
        one, two = (R.run_s2, R.run_f2) if n in SECOND else (R.run_s3, R.run_f3) if KEY[n] in UNTIL else (R.run_s, R.run_f)
        x, y = one(p, F, a, rule=rule), two(p, F, a, lambda *k: file(KEY[n], *k), decide)
        bad[0] += not same(x, y)
        bad[1] += N.stats(x)[0]
        bad[2] += N.stats(y)[0]
    return j, bad


def run(h=40, names=()):
    E.W, E.L = E.setup()
    M.setup()
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.map(job, [(n, q, z, h) for n in KEY if (not names or n in names) and (DIR / f"{KEY[n]}_challenge.set").exists() for q in N.POOLS for z in (False, True)], chunksize=1))
    return {n: (sum(v[0] for k, v in r.items() if k[0] == n), 4 * h, sum(v[2] for k, v in r.items() if k[0] == n) / sum(v[1] for k, v in r.items() if k[0] == n) - 1) for n in {k[0]: 0 for k in r}}


if __name__ == "__main__":
    for n in KEY:
        if not (DIR / f"{KEY[n]}_challenge.set").exists():
            print(f"{n:26s} NO $10K SETTINGS FILES")
    for n, (d, h, g) in run(int(ARGS[0]) if ARGS else 40, ARGS[1:]).items():
        print(f"{n:26s} different in {d} of {h} histories | profit with the files {g:+.1%}")
