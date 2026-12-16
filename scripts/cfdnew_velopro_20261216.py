"""CFDNEW Addendum F (docs/PREREG_CFDNEW_20261216.md): Velotrade PRO 1-Step 100K (3% static, 3% daily, 10% target).

    uv run python -m scripts.cfdnew_velopro_20261216 | tee docs/jx_runs/cfdnew_velopro_20261216.txt
"""
from __future__ import annotations

import sys

import scripts.cfdnew_bgvelo_20261216 as E


def velopro(fee):
    return E.P.prod(E.SIZE, .10, .03, .03, fee, .80)


old = E.FIRMS["VELO 1-Step 100K (QQQ 5x)"]
E.FIRMS = {"VELO PRO 1-Step 100K (QQQ 5x)": (velopro, *old[1:5], (446.0, 558.0))}
E.FEES_ALL = sorted({f for v in E.FIRMS.values() for f in v[5]})

if __name__ == "__main__":
    sys.exit(E.main())
