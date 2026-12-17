"""CFDFIRMS3 (docs/PREREG_CFDFIRMS3_20261217.md): every CFDDEEP4 CFD program on the current engine.

Day-by-day setups (cfdbest family_setups: each uses only bars closed at its decision time), per-program steady choice on
NQ 2016-23 from the 650-setting CFDBEST grid, accounts walked trade by trade by the CFDDEEP generic simulator firm_sim.

    VMODE=run   uv run python -u -m scripts.cfdfirms3_20261217 | tee docs/jx_runs/cfdfirms3_20261217.txt
    VMODE=rerun ...   # re-run of the saved choice for the PASS programs (must match)
"""
from __future__ import annotations

import multiprocessing as mp
import os
import re

import numpy as np
import pandas as pd

import scripts.cfdbest_20261217 as B
import scripts.cfddeep3_20261217 as N
import scripts.cfddeep4f_20261217 as F4
import scripts.cfddeep4g_20261217 as G4
import scripts.cfddeep_firms_20261217 as FF
import scripts.cfdscale_20261217 as SC
import scripts.cfdverify_replay_20261217 as R
from scripts.cfddeep_firm_20261217 import firm_sim

OUT = {"TFW Rapid PRO 100K": "EA pre-approval + copy-trading clause", "Goat HERO Instant 100K": "fails on official rules",
       "WSFunded Instant Pro 100K": "EAs banned on instants", "FundingPips Zero 100K": "instant rules incomplete",
       "Leveraged Instant 100K [flag]": "instant rules incomplete"}
CURRENT = {"FundingPips 1-Step Flex 100K": "FundingPips 1-Step Flex", "Funded Squad 1-Step Lite 100K": "Funded Squad 1-Step Lite",
           "Goat Premium 2-Step 100K": "Goat Premium 2-Step", "Finotive 2-Phase Pro 100K": "Finotive 2-Phase Pro"}
RULES_READ = ("FTMO", "FundingPips", "Funded Squad", "Goat", "Finotive", "WSFunded", "E8", "BrightFunded", "FunderPro",
              "Ment", "CTI", "Monevis", "Atmos", "Hola Prime", "Tradeify", "FXIFY", "The5ers", "FT+", "PipFarm")
YRS = {str(y): (f"{y}-01-01", f"{y + 1}-01-01") for y in range(2016, 2024)}
CHOICE_FILE = "docs/jx_runs/cfdfirms3_choice.txt"


def programs():
    allp = {}
    for d in (FF.FIRMS, N.NEW, F4.NEWF, G4.NEWG):
        allp.update(d)
    txt = open("docs/jx_runs/cfddeep4l_20261217.txt").read().split("== 2.")[0]
    names = [n for n in allp if re.search(r"^\s+" + re.escape(n) + r"\s", txt, re.M) and n not in OUT]
    out = {}
    for n in names:
        rules, lev, cap, note = allp[n]
        rules = dict(rules, evals=[dict(e) for e in rules["evals"]], funded=dict(rules["funded"]))
        if n.startswith("FundingPips"):
            lev = 5
        if n.startswith("Goat"):
            lev = 8
        if n.startswith("Goat Premium"):
            rules["evals"] = [dict(e, min_days=3) for e in rules["evals"]]
            rules["funded"]["day_cap"] = .04
        if n.startswith("Goat 1-Step"):
            rules["funded"]["day_cap"] = .03
        if n.startswith("Funded Squad"):
            rules["funded"]["float_cap"] = .015
        fc = rules["funded"].get("float_cap")
        risk = .0075 if (fc is not None and fc <= .01) or cap is not None else .01
        out[n] = (rules, lev, risk, note)
    return out


P = programs()


def arrays(walked):
    t = [x[0] for x in walked]
    S = np.array([x[1] for x in walked])
    ent = pd.to_datetime(np.array([x["ent"] for x in t])).tz_localize("UTC")
    ex = np.array([x["ex"] for x in t])
    nh = np.array([SC._news_hit(e) for e in ex], bool)
    return dict(ent=ent, ex=pd.to_datetime(ex).tz_localize("UTC"), px=np.array([x["px"] for x in t]),
                pts=np.array([x["pts"] for x in t]), mae=np.array([x["mae"] for x in t]),
                mfe=np.array([x["mfe"] for x in t]), S=S, nh=nh)


def frame(a, rules, lev, risk):
    size = rules["size"]
    n = np.minimum(risk * size / (a["S"] * 2.0), lev * size / (a["px"] * 2.0))
    cost = n * 2.0 * SC.COST_FRAC * a["px"]
    net = n * 2.0 * a["pts"] - cost
    net = np.where(a["nh"] & (net > 0), 0.0, net)
    return pd.DataFrame(dict(entry_ts=a["ent"], exit_ts=a["ex"], mae_usd=n * 2.0 * a["mae"], mfe_usd=n * 2.0 * a["mfe"],
                             gross_pnl=net + cost, net_pnl=net))


_G = {}


def _cell(job):
    fam, f, k = job
    w = B.walk(_G["st"].get(fam, []), _G["arrs"], _G["M"], f, k)
    if not w:
        return job, {}
    a = arrays(w)
    out = {}
    for n, (rules, lev, risk, _) in P.items():
        t = frame(a, rules, lev, risk)
        out[n] = [firm_sim(t, rules, lo, hi)[0] for lo, hi in YRS.values()]
    return job, out


def frames_for(c, choice, dirs=None):
    out = {}
    for n, (fk, f, k) in choice.items():
        w = B.walk(c["st"].get(fk, []), c["arrs"], c["M"], f, k, dirs)
        rules, lev, risk, _ = P[n]
        out[n] = frame(arrays(w), rules, lev, risk)
    return out


def judge(choice, c, c13, grid=None):
    wins = dict(R.WIN)
    tr = frames_for(c, choice)
    t13 = frames_for(c13, choice)
    rows = {}
    print(f"\n{'program':58s} {'setting':>16s} | {'16-20':>8s} {'21-23':>8s} {'24-26':>8s} {'cash':>7s} {'ratio':>6s} "
          f"{'NQ13-15':>8s} {'2x cost':>8s} | verdict")
    for n, (fk, f, k) in choice.items():
        rules = P[n][0]
        r = {w: firm_sim(tr[n], rules, lo, hi) for w, (lo, hi) in wins.items()}
        r2 = firm_sim(tr[n], rules, *wins["24-26"], cm=2.0)
        r13 = firm_sim(t13[n], rules, "2013-01-01", "2016-01-01")
        y, cash = r["24-26"][0], r["24-26"][1]
        ratio = y / cash if cash > 0 else np.inf
        c1 = r["16-20"][0] >= 0 and r["21-23"][0] >= 0
        c2, c3, c4 = r13[0] >= 0, r2[0] > 0, y >= 10_000 and ratio >= 2
        ok = c1 and c2 and c3 and c4
        sim = ok and y >= 15_000 and ratio >= 4
        fails = [x for x, v in (("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4)) if not v]
        verdict = "SIMILAR" if sim else "PASS" if ok else "FAIL " + ",".join(fails)
        status = "rules read" if (n.startswith(RULES_READ) and "[flag" not in n and "assumed" not in n) else "flagged"
        rows[n] = dict(r=r, r2=r2, r13=r13, ratio=ratio, verdict=verdict, status=status, fee=rules["fee"])
        print(f"{n:58s} {fk[0]:>4s}{fk[1]} f{f:<5} k{k:<2d} | " + " ".join(f"{r[w][0]:>8,.0f}" for w in wins)
              + f" {cash:>7,.0f} {ratio:>6.1f} {r13[0]:>8,.0f} {r2[0]:>8,.0f} | {verdict} ({status})")
    return rows, tr


def context(rows, tr, choice, c, grid):
    wins = dict(R.WIN)
    keep = [n for n in rows if rows[n]["verdict"] in ("PASS", "SIMILAR")]
    print("\nContext (not gating): calendar years 2016-26 per PASS program (fresh account each year), $/yr")
    yrs = {str(y): (f"{y}-01-01", f"{y + 1}-01-01" if y < 2026 else "2026-10-29") for y in range(2016, 2027)}
    for n in keep:
        v = [firm_sim(tr[n], P[n][0], lo, hi)[0] for lo, hi in yrs.values()]
        print(f"  {n:58s} " + " ".join(f"{x / 1000:>5.1f}" for x in v) + f"   losing years {sum(x < 0 for x in v)}")
    if grid:
        print("\nContext: neighbour cells (adjacent f or k), worst-3 calendar-year mean 2016-23")
        for n in keep:
            fk, f, k = choice[n]
            i, j = B.FS.index(f), B.KS.index(k)
            vals = []
            for x, y in ((i, j), (i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if 0 <= x < len(B.FS) and 0 <= y < len(B.KS) and n in grid.get((fk, B.FS[x], B.KS[y]), {}):
                    vals.append(f"f{B.FS[x]} k{B.KS[y]} {np.mean(sorted(grid[(fk, B.FS[x], B.KS[y])][n])[:3]):,.0f}")
            print(f"  {n:58s} " + "; ".join(vals))
    sims = [n for n in keep if rows[n]["verdict"] == "SIMILAR"]
    if sims:
        print("\nContext: coin flip for SIMILAR programs (200 runs, seed 1, one coin per day), 2024-26 $/yr")
        for n in sims:
            fk, f, k = choice[n]
            st = c["st"].get(fk, [])
            up = {s["day"]: x for s in st for x in B.walk([dict(s, drive=1)], c["arrs"], c["M"], f, k)}
            dn = {s["day"]: x for s in st for x in B.walk([dict(s, drive=-1)], c["arrs"], c["M"], f, k)}
            keys = [d for d in sorted(up) if d in dn]
            rng = np.random.default_rng(1)
            rules, lev, risk, _ = P[n]
            au, ad = arrays([up[d] for d in keys]), arrays([dn[d] for d in keys])
            fu_, fd_ = frame(au, rules, lev, risk), frame(ad, rules, lev, risk)
            vals = []
            for _ in range(200):
                m = rng.random(len(keys)) < .5
                t = pd.concat([fu_[m], fd_[~m]]).sort_values("entry_ts").reset_index(drop=True)
                vals.append(firm_sim(t, rules, *wins["24-26"])[0])
            real = rows[n]["r"]["24-26"][0]
            print(f"  {n:58s} real {real:>8,.0f}  flip median {np.median(vals):>8,.0f}  real pctile {np.mean(np.array(vals) < real):.0%}")


def summary(rows):
    print("\nSUMMARY per account (2024-26 $/yr, cash, ratio, fee); verdict; rule status")
    order = sorted(rows, key=lambda n: -rows[n]["r"]["24-26"][0])
    for n in order:
        r = rows[n]
        if r["verdict"] in ("PASS", "SIMILAR"):
            print(f"  {r['verdict']:7s} {n:58s} {r['r']['24-26'][0]:>8,.0f} cash {r['r']['24-26'][1]:>6,.0f} ratio "
                  f"{r['ratio']:>5.1f} fee {r['fee']:>5,.0f}  {r['status']}" + ("  [current]" if n in CURRENT else ""))
    nf = [n for n in order if rows[n]["verdict"].startswith("FAIL")]
    print(f"  FAIL ({len(nf)}): " + "; ".join(f"{n} {rows[n]['verdict'][5:]}" for n in nf))
    print(f"\nCounts: SIMILAR {sum(r['verdict'] == 'SIMILAR' for r in rows.values())}, PASS "
          f"{sum(r['verdict'] == 'PASS' for r in rows.values())}, FAIL {len(nf)} of {len(rows)}")


def control(rows):
    import scripts.cfdbest_20261217 as Bb
    ref = {}
    for line in open("docs/jx_runs/cfdbest_steady_choice.txt"):
        n, fam, T, f, k = line.strip().split("|")
        ref[n] = f"{fam}{T} f{f} k{k}"
    print("\nControl: current four on this code vs replay engine (cfdmix4, 2024-26 $/yr): FP 20,997, Funded Squad 30,726, "
          "Goat 4,661, Finotive 36,271 (replay engine has no Funded Squad float cap)")
    for n, rn in CURRENT.items():
        if n in rows:
            print(f"  {n:34s} here {rows[n]['r']['24-26'][0]:>8,.0f}  (replay-engine setting {ref.get(rn, '?')})")


def setup():
    B.setup_rules()          # news calendar on, as the replay engine
    SC.NEWS = True


def run():
    setup()
    nq = B.bars("NQ", "2015-01-01", "2026-10-29")
    c = B.mcache(nq)
    _G.update(st=c["st"], arrs=c["arrs"], M=c["M"])
    jobs = [(fam, f, k) for fam in B.FAMS for f in B.FS for k in B.KS]
    print(f"CFDFIRMS3: {len(P)} programs x {len(jobs)} settings; choice = best mean of 3 worst calendar years 2016-23.")
    print("Programs: " + "; ".join(f"{n} (lev {v[1]}, risk {v[2]:.2%})" for n, v in P.items()))
    print("OUT before pricing: " + "; ".join(f"{n}: {w}" for n, w in OUT.items()))
    with mp.get_context("fork").Pool(int(os.environ.get("NPROC", os.cpu_count() or 4))) as p:
        res = p.map(_cell, jobs, chunksize=2)
    grid = {job: out for job, out in res}
    choice = {}
    for n in P:
        sc = {job: (np.mean(sorted(v[n])[:3]), np.mean(v[n])) for job, v in grid.items() if n in v}
        choice[n] = max(sc, key=lambda x: sc[x])
    with open(CHOICE_FILE, "w") as fh:
        for n, (fk, f, k) in choice.items():
            fh.write(f"{n}|{fk[0]}|{fk[1]}|{f}|{k}\n")
    c13 = B.mcache(B.bars("NQ", "2012-11-01", "2016-01-01"))
    rows, tr = judge(choice, c, c13)
    control(rows)
    context(rows, tr, choice, c, grid)
    summary(rows)


def rerun():
    setup()
    choice = {}
    for line in open(CHOICE_FILE):
        n, fam, T, f, k = line.strip().split("|")
        choice[n] = ((fam, int(T)), float(f), int(k))
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    c13 = B.mcache(B.bars("NQ", "2012-11-01", "2016-01-01"))
    print("RE-RUN of the saved CFDFIRMS3 choice")
    rows, _ = judge(choice, c, c13)
    summary(rows)



def levctx():
    """Addendum A: SIMILAR/PASS programs at index leverage min(modelled, 10) and min(modelled, 5), saved choice."""
    setup()
    choice = {}
    for line in open(CHOICE_FILE):
        n, fam, T, f, k = line.strip().split("|")
        choice[n] = ((fam, int(T)), float(f), int(k))
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    c13 = B.mcache(B.bars("NQ", "2012-11-01", "2016-01-01"))
    base, _ = judge(choice, c, c13)
    keep = {n: choice[n] for n in base if base[n]["verdict"] in ("PASS", "SIMILAR")}
    orig = dict(P)
    print("\nAddendum A: leverage sensitivity, 2024-26 $/yr / cash / ratio -> verdict")
    out = {}
    for cap in (10, 5):
        for n in keep:
            r, lev, risk, note = orig[n]
            P[n] = (r, min(lev, cap), risk, note)
        print(f"\n-- index leverage capped at 1:{cap}")
        out[cap], _ = judge(keep, c, c13)
    P.update(orig)
    print("\nSUMMARY leverage: program | modelled lev: 24-26 $/yr cash verdict | 1:10 | 1:5")
    for n in keep:
        cells = [base[n]] + [out[cap][n] for cap in (10, 5)]
        print(f"  {n:58s} lev {orig[n][1]:>2d}: " + " | ".join(
            f"{x['r']['24-26'][0]:>8,.0f} {x['r']['24-26'][1]:>6,.0f} {x['verdict'][:7]:7s}" for x in cells))


if __name__ == "__main__":
    {"run": run, "rerun": rerun, "lev": levctx}[os.environ.get("VMODE", "run")]()
