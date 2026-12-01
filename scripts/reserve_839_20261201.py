"""#839: a reserve evaluation per Lucid account (docs/PREREG_839_LUCID_RESERVE_EVALS_20261201.md).

Built from exact recycle() pieces: an evaluation phase (first pass, money spent) and a funded phase (instant_funded, no fees;
payouts until the first funded_bust / xfa_complete). Validation: chaining the pieces with no reserve must reproduce plain
recycle() within 1%.

    uv run python -m scripts.reserve_839_20261201 | tee docs/jx_runs/reserve_839_20261201.txt
"""
from __future__ import annotations

import sys

import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.p5_through_829_20261201 as T  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from backtest.recycle import Policy, recycle  # noqa: E402

RULES, DLL = M.PRODUCTS["Lucid"]
FUNDED = M.R(RULES, instant_funded=True, one_time_price=0.0, reset=0.0, activation=0.0, monthly=0.0, api_monthly=0.0)


def _after(t, ts):
    return t[t["entry_ts"] > ts].reset_index(drop=True) if ts is not None else t


def _rows(out):
    tl = pd.DataFrame(out["timeline"])
    if tl.empty:
        return pd.DataFrame(columns=["ts", "event", "cash", "delta"])
    tl = tl.sort_values("ts", kind="mergesort").reset_index(drop=True)
    tl["net"] = tl["cash"] - tl["cost"]                 # #839b: cash is payouts only; fees are in cost
    tl["delta"] = tl["net"].diff().fillna(tl["net"])
    return tl


def eval_phase(t, start):
    """-> (pass_ts or None, [(ts, delta)...] up to and including the pass)."""
    sub = _after(t, start)
    if sub.empty:
        return None, []
    tl = _rows(recycle(sub, RULES, policy=Policy.LOCK_FIRST))
    hit = tl.index[tl["event"] == "passed"]
    if len(hit) == 0:
        return None, list(zip(tl["ts"], tl["delta"]))
    k = hit[0]
    return tl.loc[k, "ts"], list(zip(tl.loc[:k, "ts"], tl.loc[:k, "delta"]))


def funded_phase(t, start):
    """-> (end_ts or None, [(ts, delta)...] up to and including the end)."""
    sub = _after(t, start)
    if sub.empty:
        return None, []
    tl = _rows(recycle(sub, FUNDED, policy=Policy.LOCK_FIRST))
    hit = tl.index[tl["event"].isin(["funded_bust", "xfa_complete"])]
    if len(hit) == 0:
        return None, list(zip(tl["ts"], tl["delta"]))
    k = hit[0]
    return tl.loc[k, "ts"], list(zip(tl.loc[:k, "ts"], tl.loc[:k, "delta"]))


def slot(t, reserve):
    ev = []
    p, d = eval_phase(t, None)
    ev += d
    a = p
    while a is not None:
        e, d = funded_phase(t, a)
        ev += d
        if not reserve:
            if e is None:
                break
            p, d = eval_phase(t, e)
            ev += d
            a = p
            continue
        r, d = eval_phase(t, a)                 # reserve bought when this funded account starts
        if r is not None and e is not None and r <= e:
            ev += [x for x in d]                # it passed while the funded account was alive: waits, stops trading
            a = e
        else:
            ev += d
            if e is None:
                break
            a = r                               # still evaluating when the funded account ended (or never passes)
    return ev


def series(ev, w):
    lo, hi = M.WIN[w]
    s = pd.Series([x[1] for x in ev], index=pd.DatetimeIndex([x[0] for x in ev])).sort_index()
    days = pd.date_range(lo, hi, freq="D", tz="UTC")
    return s.groupby(s.index.floor("D")).sum().reindex(days, fill_value=0.0).cumsum()


def run(book, label):
    out = {}
    for w in ("JUDGED", "HOLDOUT"):
        accts = {a: M.capped(M.window(t, w), DLL) for a, t in book.items()}
        base = sum(M.series(book[a], RULES, DLL, w) for a in book)
        plain_net = sum(recycle(x, RULES, policy=Policy.LOCK_FIRST)["net"] for x in accts.values())
        chain0 = sum(series(slot(x, False), w) for x in accts.values())
        chain1 = sum(series(slot(x, True), w) for x in accts.values())
        out[w] = (M.pstats(base, w), plain_net, M.pstats(chain0, w), M.pstats(chain1, w))
        b, pn, c0, c1 = out[w]
        print(f"  {label:<7} {w:<8} plain recycle net ${pn:>9,.0f} | pieces, no reserve ${c0[0]:>9,.0f} | "
              f"no reserve ${c0[1]:>7,.0f}/yr (cash ${c0[2]:>6,.0f}) | WITH reserve ${c1[1]:>7,.0f}/yr (cash ${c1[2]:>6,.0f})", flush=True)
    return out


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    print("#839 Lucid reserve evaluations (5 streams of #829, LucidFlex 40% rule)\n")
    res = run(P.book(bars), "touch")
    run(T.book(bars, "through"), "through")
    j, h = res["JUDGED"], res["HOLDOUT"]
    valid = abs(j[2][0] / j[1] - 1) <= 0.01 if j[1] else False
    checks = {"validation within 1%": valid, ">= 1.2 x no-reserve": j[3][1] >= 1.2 * j[2][1],
              "holdout > no-reserve": h[3][1] > h[2][1], "cash <= $10K": j[3][2] <= 10_000}
    print("\nPASS checks: " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #839 {'PASS (needs Lucid to confirm the reserve mechanics, Q12)' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
