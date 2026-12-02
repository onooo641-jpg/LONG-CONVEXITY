"""Rule gate: list every product's rule categories that are unknown (blocks it from any plan) or at risk (needs a firm's
written answer). Run before quoting any plan figure.

    uv run python -m scripts.rule_gate
"""
from __future__ import annotations

import sys

from backtest.rules_register import CATEGORIES, REGISTER, status


def main() -> int:
    blocked = 0
    for product in REGISTER:
        st = status(product)
        bad = st["missing"] + st["unknown"]
        blocked += bool(bad)
        print(f"== {product}: {len(st['modelled'])} modelled, {len(st['ok'])} ok, {len(st['risk'])} risk, "
              f"{len(bad)} unknown/missing of {len(CATEGORIES)}")
        for c in bad:
            print(f"   UNKNOWN  {c}: {REGISTER[product].get(c, ('', '', 'not in register'))[2]}")
        for c in st["risk"]:
            print(f"   RISK     {c}: {REGISTER[product][c][2]}")
    print(f"\n{blocked} product(s) still have unknown rule categories: they cannot count in a plan until filled.")
    return 1 if blocked else 0


if __name__ == "__main__":
    sys.exit(main())
