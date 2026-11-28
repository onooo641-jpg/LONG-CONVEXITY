"""Batch NF41 #734-#737: GPU-rental / DePIN host economics from public snapshots (docs/PREREG_BATCH_NF41_20261128.md).

    uv run python -m scripts.batch_nf41_20261128 | tee docs/jx_runs/batch_nf41_20261128.txt
"""
from __future__ import annotations

import json
import re

import numpy as np
import pandas as pd

from scripts.batch_nf15_20261128 import PUB

KWH, STRESS = 0.12, 1.5
HW = {"RTX 3090": (800, 350), "RTX 4090": (2000, 450), "RTX 5090": (3000, 575), "A100 80GB": (9000, 400), "H100": (25000, 700),
      "L40S": (8000, 350)}


def norm_vast(name):
    n = str(name).upper()
    for k, pat in (("RTX 3090", r"RTX 3090$"), ("RTX 4090", r"RTX 4090$"), ("RTX 5090", r"RTX 5090$"), ("H100", r"H100"),
                   ("L40S", r"L40S"), ("A100 80GB", r"A100.*(80|SXM4)")):
        if re.search(pat, n):
            return k
    return None


def norm_akash(m, ram):
    m, ram = str(m).lower(), str(ram)
    return {"rtx3090": "RTX 3090", "rtx4090": "RTX 4090", "rtx5090": "RTX 5090", "h100": "H100", "l40s": "L40S"}.get(m) or \
        ("A100 80GB" if m == "a100" and ram.startswith("80") else None)


def econ(price, util, take, model):
    cost, watts = HW[model]
    gross = price * util * 8760 * (1 - take)
    power = watts / 1000 * util * 8760 * KWH * STRESS
    net = gross - power
    units = int(15000 // cost)
    return net, net / cost, units, units * net


def table(num, label, rows, take, util_note):
    print(f"{num} {label}")
    best = None
    for model, units, price, util in rows:
        net, roi, k, pot = econ(price, util, take, model)
        flag = "" if units >= 30 else " (< 30 units: not eligible)"
        print(f"   {model:<10} listed units {units:>4} | $/GPU-h {price:.3f} | utilisation {util:.0%} | net ${net:,.0f}/GPU-yr | "
              f"ROI {roi:+.0%}/yr | $15K buys {k} -> ${pot:,.0f}/yr{flag}")
        if units >= 30 and (best is None or roi > best[1]):
            best = (model, roi, pot)
    print(f"   utilisation source: {util_note}; platform take {take:.0%}; power ${KWH}/kWh x {STRESS}")
    kill = best is None or best[1] < 0.5 or best[2] < 1000
    print(f"   best eligible: {best[0] if best else 'none'}" + (f" ROI {best[1]:+.0%}, ${best[2]:,.0f}/yr" if best else ""))
    print(f"   VERDICT {'KILL (Stage 1)' if kill else 'SURVIVES snapshot -> 8-week forward log of price and utilisation'}\n")


def main():
    snap = json.loads((PUB / "batchnf41_snap.json").read_text())
    d = snap["data"]
    print(f"snapshot {pd.Timestamp(snap['fetched'], unit='s')} UTC\n")
    # #734 Vast.ai
    offers = {o["id"]: o for k in ("vast_rentable", "vast_rented") for o in (d.get(k) or {}).get("offers", [])}
    v = pd.DataFrame([{"model": norm_vast(o.get("gpu_name")), "n": o.get("num_gpus") or 1,
                       "ph": (o.get("dph_total") or 0) / max(o.get("num_gpus") or 1, 1)} for o in offers.values()])
    print(f"Vast.ai: {len(offers)} distinct offers returned (API capped the reply at 64 per query; the rented filter was not applied)")
    rows = [(m, int(g["n"].sum()), float(g["ph"].median()), 0.5) for m, g in v.dropna(subset=["model"]).groupby("model")]
    table("#734", "Vast.ai GPU hosting (snapshot sample)", rows, 0.25, "ASSUMED 50% (rented counts not exposed)")
    # #735 Akash GPU
    alloc = {}
    for vend in ((d.get("akash_gpu") or {}).get("gpus", {}).get("details", {}) or {}).values():
        for x in vend:
            k = norm_akash(x.get("model"), x.get("ram"))
            if k:
                a = alloc.setdefault(k, [0, 0])
                a[0] += x.get("allocatable", 0)
                a[1] += x.get("allocated", 0)
    price = {}
    for x in (d.get("akash_gpu_prices") or {}).get("models", []):
        k = norm_akash(x.get("model"), x.get("ram"))
        if k and (x.get("price") or {}).get("med") is not None:
            price.setdefault(k, []).append((x["availability"]["total"], x["price"]["med"]))
    rows = []
    for k, ps in price.items():
        tot = sum(t for t, _ in ps)
        p = sum(t * pr for t, pr in ps) / tot if tot else np.nan
        a = alloc.get(k, [0, 0])
        rows.append((k, a[0], p, a[1] / a[0] if a[0] else 0.0))
    table("#735", "Akash GPU providers", rows, 0.04, "allocated / allocatable (Akash API)")
    # #736 io.net
    io = ((d.get("ionet_stats") or {}).get("data") or [{}])[0]
    util = io.get("active_gpu", 0) / io["verified_gpu"] if io.get("verified_gpu") else np.nan
    print("#736 io.net workers")
    print(f"   active GPUs {io.get('active_gpu')}, verified {io.get('verified_gpu')}, total {io.get('total_gpu')}: utilisation {util:.2%} of verified")
    rows = [(m, 999, 1.0, util) for m in ("RTX 4090", "H100")]
    for m, _, p, u in rows:
        net, roi, k, pot = econ(p, u, 0.0, m)
        print(f"   {m} even at a generous $1.00/GPU-h: net ${net:,.0f}/GPU-yr, ROI {roi:+.1%}/yr, $15K -> ${pot:,.0f}/yr")
    print("   VERDICT KILL (Stage 1)\n")
    # #737 Akash CPU
    now = (d.get("akash_dashboard") or {}).get("now", {})
    cap = (d.get("akash_capacity") or {}).get("resources", {})
    usd_day = now.get("dailyUUsdSpent", 0) / 1e6
    # all GPU models (not only the scored ones): allocated units x median price x 24
    allp = {}
    for x in (d.get("akash_gpu_prices") or {}).get("models", []):
        if (x.get("price") or {}).get("med") is not None:
            allp[(str(x.get("model")).lower(), str(x.get("ram")))] = x["price"]["med"]
    gpu_day = 0.0
    for vend in ((d.get("akash_gpu") or {}).get("gpus", {}).get("details", {}) or {}).values():
        for x in vend:
            pr = allp.get((str(x.get("model")).lower(), str(x.get("ram"))))
            gpu_day += (x.get("allocated", 0) * pr * 24) if pr is not None else 0.0
    cpu_active, cpu_total = cap.get("cpu", {}).get("active", 0) / 1000, cap.get("cpu", {}).get("total", 0) / 1000
    cpu_day = max(usd_day - gpu_day, 0.0)
    per_vcpu_yr = cpu_day * 365 / cpu_total if cpu_total else np.nan
    server_vcpu, server_w = 128, 500
    gross = per_vcpu_yr * server_vcpu * 0.96
    power = server_w / 1000 * 8760 * KWH * STRESS
    print("#737 Akash CPU providers (non-GPU)")
    print(f"   network spend ${usd_day:,.0f}/day; of which all GPU models ~${gpu_day:,.0f}/day; rest (CPU/other) ~${cpu_day:,.0f}/day")
    print(f"   vCPUs active {cpu_active:,.0f} of {cpu_total:,.0f} ({cpu_active / cpu_total:.0%}); revenue per listed vCPU ${per_vcpu_yr:,.2f}/yr")
    print(f"   a $15K 128-vCPU server: gross ${gross:,.0f}/yr - power ${power:,.0f} = ${gross - power:,.0f}/yr (ROI {(gross - power) / 15000:+.0%})")
    print(f"   VERDICT {'KILL (Stage 1)' if (gross - power) / 15000 < 0.5 or gross - power < 1000 else 'SURVIVES snapshot'}\n")


if __name__ == "__main__":
    main()
