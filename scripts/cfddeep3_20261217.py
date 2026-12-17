"""CFDDEEP2 Addendum B (docs/PREREG_CFDDEEP2_20261217.md): the same 6,804-config search on 9 programs found after run 2
(Tradeify FX, Atmos Funded, Hola Prime). Same grid, selection, gates, shared config and combinations (among these 9).

    uv run python -m scripts.cfddeep3_20261217 | tee docs/jx_runs/cfddeep3_20261217.txt
"""
from __future__ import annotations

import sys

import scripts.cfddeep2_20261217 as D2
import scripts.cfddeep_firms_20261217 as FF
from scripts.cfddeep_firms_20261217 import K, ev, fu


def evc(target, dd, cons=None, daily=1.0, **kw):
    e = ev(target, daily, dd, **kw)
    if cons:
        e["cons"] = cons
    return e


CAPS3 = [3000.0] * 500
# Tradeify FX Live Program (official help 16976062): after 5 payouts the account moves to Live: 5% static floor that
# moves to the start at the 1st Live payout, 3% daily, 1% buffer, 90%, daily payouts; no purchases while Live;
# a Live breach starts a 3-month cooldown before the next purchase.
TLIVE = dict(after=5, cooldown=91, funded=fu(.03, .05, ("ondemand", 0, 0, .011), split=.9, buffer=.01, floor_after_pay=0.0))

NEW = {
    "Tradeify FX 2-Step Lite 100K": (dict(size=K, fee=332.0, evals=[evc(.08, .04, .5), evc(.05, .04, .5)],
                                          funded=fu(1.0, .04, ("ondemand", 0, 0, .04), buffer=.03, caps=CAPS3, cap_keep=True),
                                          live=TLIVE), 30, None,
                                     "official: no daily limit, 4% static, 50% best day in evals; daily payouts, 3% buffer, max 3%/payout, +1% new profit"),
    "Tradeify FX 1-Step Daily 100K": (dict(size=K, fee=429.0, evals=[evc(.10, .04, .5)],
                                           funded=fu(1.0, .04, ("ondemand", 0, 0, .05), buffer=.04, caps=CAPS3, cap_keep=True),
                                           live=TLIVE), 30, None, "official: no daily, 4% static; 4% buffer, max 3%/payout"),
    "Tradeify FX Classic 100K": (dict(size=K, fee=915.0, evals=[evc(.05, .10, daily=.03), evc(.10, .10, daily=.03)],
                                      funded=fu(.03, .10, ("every", 14)), live=TLIVE), 30, None,
                                 "official: 3% daily, 10% static; targets 5%/10% as listed by PropFirmMatch; biweekly modelled"),
    "Atmos Standard 2-Step 100K": (dict(size=K, fee=549.0, evals=[ev(.10, .05, .10, min_days=3), ev(.05, .05, .10, min_days=3)],
                                        funded=fu(.05, .10, ("every", 14), min_days=3)), 8, None,
                                   "PFM table; leverage 1:10 indices, 85% margin cap -> 8x; 3 days of 0.5% approximated by 3 days"),
    "Atmos Instant 100K": (dict(size=K, fee=649.0, evals=[], funded=fu(.03, .05, ("every", 14), trail=True, lock=0.0, cons=.2)), 8,
                           None, "PFM: 3% daily, 5% trailing equity locking at start, 20% consistency, bi-weekly"),
    "Atmos Nova 1-Step 100K (fee assumed $549)": (dict(size=K, fee=549.0, evals=[ev(.05, .04, .08, trail=True, lock=0.0)],
                                                       funded=fu(.04, .08, ("ondemand", 7, .005, .03), trail=True, lock=0.0,
                                                                 buffer=.02, floor_after_pay=0.02)), 8, .01,
                                                  "PFM lists $5 (promo; real fee unknown, priced at Standard list); 1% per-symbol daily risk cap; payout locks floor"),
    "Hola Prime 1-Step Prime 100K (+EA add-on assumed 20%)": (dict(size=K, fee=549.0 * 1.2, evals=[ev(.10, .03, .06)],
                                                                   funded=fu(.03, .06, ("every", 14), min_days=3)), 20, None,
                                                              "EA add-on price unknown (assumed +20%); 2% max risk per idea"),
    "Hola Prime 2-Step Prime 100K (+EA add-on assumed 20%)": (dict(size=K, fee=519.0 * 1.2, evals=[ev(.08, .05, .10), ev(.05, .05, .10)],
                                                                   funded=fu(.05, .10, ("every", 14), min_days=3)), 20, None, "as above"),
    "Hola Prime 2-Step Lite 100K (+EA add-on assumed 20%)": (dict(size=K, fee=399.0 * 1.2, evals=[ev(.08, .03, .08), ev(.04, .03, .08)],
                                                                  funded=fu(.03, .08, ("every", 14), min_days=3)), 20, None, "as above"),
}


def main() -> int:
    FF.FIRMS.update(NEW)
    D2.PROGS = list(NEW)
    print("CFDDEEP2 Addendum B: 9 new programs, same search (lines below are the CFDDEEP2 program's own output).")
    for n, (_, lev, cap, note) in NEW.items():
        print(f"  {n}: leverage {lev}, risk cap {cap}, {note}")
    print()
    return D2.main()


if __name__ == "__main__":
    sys.exit(main())
