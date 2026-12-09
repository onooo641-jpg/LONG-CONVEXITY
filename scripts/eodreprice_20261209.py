"""EODREPRICE: re-run five 'end-of-day' firm scripts with the loss limit on closed balance (docs/PREREG_EODREPRICE_20261209.md).

    uv run python -m scripts.eodreprice_20261209 | tee docs/jx_runs/eodreprice_20261209.txt
"""
from __future__ import annotations

import dataclasses as dc
import importlib
import multiprocessing as mp

import scripts.firmfit_20261208 as FF
from backtest.recycle import XFARules

MODULES = ["ps9_blusky_20261209", "ps9_elevate_20261209", "ps9_ftmo_20261209", "finotive_20261209",
           "traderslaunch_20261209"]
_ORIG_BUILD = FF.build
_CACHE: dict = {}


def cached_build(spec):
    return _CACHE[spec] if spec in _CACHE else _ORIG_BUILD(spec)


def closed(r):
    return dc.replace(r, realtime_mll=False, realtime_eval=False)


def patch(mod):
    """Set realtime_mll/realtime_eval False on every rules object the module uses (globals, dicts, defaults)."""
    for k, v in list(vars(mod).items()):
        if isinstance(v, XFARules):
            setattr(mod, k, closed(v))
        elif isinstance(v, dict) and v and all(isinstance(x, XFARules) for x in v.values()):
            setattr(mod, k, {a: closed(b) for a, b in v.items()})
        elif callable(v) and getattr(v, "__module__", None) == mod.__name__:
            if getattr(v, "__defaults__", None):
                v.__defaults__ = tuple(closed(d) if isinstance(d, XFARules) else d for d in v.__defaults__)
    if hasattr(mod, "rules") and callable(mod.rules) and not isinstance(mod.rules, XFARules):
        orig = mod.rules
        mod.rules = lambda *a, **k: closed(orig(*a, **k))


def main() -> int:
    specs = [("friend", s, (r, lt)) for s in ("Z", "W") for r in (900, 1300) for lt in (False, True)]
    specs += [("own", lt, None) for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for spec, out in zip(specs, pool.map(_ORIG_BUILD, specs, chunksize=1)):
            _CACHE[spec] = out
    FF.build = cached_build
    print("EODREPRICE: each firm's own script, unchanged except the loss limit is judged on closed balance\n"
          "(realtime_mll=False, realtime_eval=False), the Lucid reading. Script headers below are the originals.\n")
    for name in MODULES:
        mod = importlib.import_module(f"scripts.{name}")
        patch(mod)
        print(f"================ {name} (closed-balance reading)")
        mod.main()
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
