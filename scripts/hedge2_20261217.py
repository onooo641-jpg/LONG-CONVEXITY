# ruff: noqa: I001  (compare_892 imports P879 first: it sets the model flags)
"""HEDGE2 (docs/PREREG_HEDGE2_20261217.md): Z at Lucid + CFD book, CFD side first, positions never opposite.

    uv run python -m scripts.hedge2_20261217 | tee docs/jx_runs/hedge2_20261217.txt
"""
from __future__ import annotations

import collections
import os

import numpy as np
import pandas as pd

import scripts.compare_892_20261208 as C
import scripts.cfdbest_20261217 as B
import scripts.cfdverify_replay_20261217 as R

WINS = {"16-20": ("SEARCH", R.WIN["16-20"]), "21-23": ("VALIDATE", R.WIN["21-23"]), "24-26": ("HOLDOUT", R.WIN["24-26"])}
CURRENT = {  # CFDSCALE book in CFDBEST terms (context)
    "FundingPips 1-Step Flex": (("OD", 590), .125, 6), "Funded Squad 1-Step Lite": (("OD", 590), .125, 6),
    "Goat Premium 2-Step": (("OD", 585), .1875, 6), "Finotive 2-Phase Pro": (("OD", 590), .125, 6),
    "TFW Rapid PRO": (("OD", 575), .125, 4)}
BOOK = "$15K book"


def steady_choice():
    out = {}
    for line in open("docs/jx_runs/cfdbest_steady_choice.txt"):
        n, fam, T, f, k = line.strip().split("|")
        out[n] = ((fam, int(T)), float(f), int(k))
    return out


def cfd_candidates(c, choice):
    """-> {program: [(ent, ex, dir, t, S)]} for the programs in the $15K book."""
    out = {}
    for n in R.BOOKS[BOOK]:
        fk, f, k = choice[n]
        rows = []
        for s in c["st"].get(fk, []):
            m = c["M"].get(pd.Timestamp(s["day"]), np.nan)
            if not np.isfinite(m) or m <= 0:
                continue
            S = f * m
            t = R.one_trade(s, c["arrs"], s["drive"], S, k)
            rows.append((t["ent"], t["ex"], s["drive"], t, S))
        out[n] = rows
    return out


def z_rows(z):
    return [dict(i=i, vf=np.datetime64(r.valid_from.tz_convert(None), "ns"), en=np.datetime64(r.entry_ts.tz_convert(None), "ns"),
                 ex=np.datetime64(r.exit_ts.tz_convert(None), "ns"), d=int(r.direction), alive=True)
            for i, r in enumerate(z.itertuples())]


def apply_rule(cands, zr, internal_block):
    """Chronological rule C. Returns kept CFD per program, kept Z row indices, counters."""
    by_day = collections.defaultdict(list)
    for r in zr:
        by_day[pd.Timestamp(r["en"]).date()].append(r)
    ev = sorted(((ent, ex, d, n, j) for n, rows in cands.items() for j, (ent, ex, d, _, _) in enumerate(rows)),
                key=lambda x: (x[0], x[3]))
    kept = collections.defaultdict(list)
    open_cfd = []     # (ent, ex, d)
    cnt = collections.Counter()
    for ent, ex, d, n, j in ev:
        day = pd.Timestamp(ent).date()
        zs = by_day.get(day, [])
        if any(r["alive"] and r["d"] != d and r["en"] <= ent < r["ex"] for r in zs):
            cnt["cfd skipped: Z opposite position open"] += 1
            continue
        conflict_int = any(o[2] != d and o[0] <= ent < o[1] for o in open_cfd)
        if conflict_int:
            cnt["cfd internal opposite"] += 1
            if internal_block:
                continue
        kept[n].append(j)
        open_cfd.append((ent, ex, d))
        for r in zs:
            if r["alive"] and r["d"] != d and r["en"] >= ent and r["vf"] < ex:
                r["alive"] = False
                cnt["Z orders cancelled"] += 1
    return kept, [r["i"] for r in zr if r["alive"]], cnt


def checker(cands, kept, zr, zkeep):
    keep = set(zkeep)
    zd = collections.defaultdict(list)
    for r in zr:
        if r["i"] in keep:
            zd[pd.Timestamp(r["en"]).date()].append(r)
    cd = collections.defaultdict(list)
    for n in kept:
        for j in kept[n]:
            a = cands[n][j]
            cd[pd.Timestamp(a[0]).date()].append((a[0], a[1], a[2]))
    zc = ic = 0
    for day, cf in cd.items():
        zc += sum(1 for a in cf for r in zd.get(day, []) if a[2] != r["d"] and a[0] < r["ex"] and r["en"] < a[1])
        ic += sum(1 for x in range(len(cf)) for y in range(x + 1, len(cf))
                  if cf[x][2] != cf[y][2] and cf[x][0] < cf[y][1] and cf[y][0] < cf[x][1])
    return zc, ic


def cfd_value(cands, kept):
    trs = {}
    for n in R.PROGRAMS:
        if n not in cands:
            continue
        walked = [(cands[n][j][3], cands[n][j][4]) for j in kept[n]]
        trs[n] = B.size(walked)[n]
    R.WINS_NOW = {w: v for w, (_, v) in WINS.items()}
    res = {n: {w: R.run_program(trs[n], R.PROGRAMS[n][0], lo, hi) for w, (_, (lo, hi)) in WINS.items()} for n in trs}
    return {w: R.book_line(res, BOOK, w) for w in WINS}


def z_value(z):
    C._B["z"] = [z] * 5
    return {w: C.lucid(("z", key))[1] for w, (key, _) in WINS.items()}


def main():
    B.setup_rules()
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    zs = {late: C.friend_book(({}, "after", late)) for late in (False, True)}
    print("HEDGE2: CFD first, positions never opposite. $/yr 16-20 / 21-23 / 24-26 after split/FX/CrossTrade.\n")
    for late, z in zs.items():
        v = z_value(z)
        print(f"Z unfiltered, 5 LucidFlex ({'1 min late' if late else 'on time'}): " + " / ".join(f"{v[w][0]:,.0f}" for w in WINS)
              + f"   (reproduction target on time 2024-26: 31,321)")
    for bname, choice in (("STEADY (primary)", steady_choice()), ("CURRENT CFDSCALE (context)", CURRENT)):
        cands = cfd_candidates(c, choice)
        allk = {n: list(range(len(cands[n]))) for n in cands}
        base = cfd_value(cands, allk)
        print(f"\n== {bname} book, unfiltered: " + " / ".join(f"{base[w][0]:,.0f}" for w in WINS))
        for internal_block in (True, False):
            tot = {}
            for late, z in zs.items():
                kept, zkeep, cnt = apply_rule(cands, z_rows(z), internal_block)
                zc, ic = checker(cands, kept, z_rows(z), zkeep)
                cv = cfd_value(cands, kept)
                zv = z_value(z.iloc[zkeep].reset_index(drop=True))
                tot[late] = {w: cv[w][0] + zv[w][0] for w in WINS}
                yrs = 10.83
                print(f"  internal {'blocked' if internal_block else 'allowed'}, Z {'late' if late else 'on time'}: "
                      f"CFD " + " / ".join(f"{cv[w][0]:,.0f}" for w in WINS)
                      + "  Z " + " / ".join(f"{zv[w][0]:,.0f}" for w in WINS)
                      + "  TOTAL " + " / ".join(f"{tot[late][w]:,.0f}" for w in WINS)
                      + f"  | cash CFD {cv['24-26'][1]:,.0f} Z {zv['24-26'][1]:,.0f}"
                      + f"  | per yr: " + ", ".join(f"{k} {v / yrs:.0f}" for k, v in cnt.items())
                      + f"  | checker Z-CFD opposite {zc}, CFD-CFD opposite {ic}")
            worse = {w: min(tot[False][w], tot[True][w]) for w in WINS}
            print(f"  -> internal {'blocked' if internal_block else 'allowed'}: TOTAL worse of on time/late "
                  + " / ".join(f"{worse[w]:,.0f}" for w in WINS))
            if bname.startswith("STEADY") and internal_block:
                ok = worse["24-26"] >= 150_000 and worse["16-20"] > 0 and worse["21-23"] > 0
                print(f"  JUDGE (primary): 2024-26 {worse['24-26']:,.0f} >= 150,000 and earlier windows > 0 and checker 0 -> "
                      f"{'PASS (if checker 0 above)' if ok else 'FAIL'}")


if __name__ == "__main__":
    main()
