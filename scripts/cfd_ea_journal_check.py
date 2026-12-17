"""Check an OpeningDriveScaled.mq5 journal (MQL5/Files/opening_drive_journal.csv) against the CFDSCALE rule.

For every "signal" row it re-derives the direction from the logged 09:30 open and signal close, the stop from the logged
20-day median range (F x M x median), and the lot size from risk / stop / value per point; for every "entry" row it checks
the stop and target distances. If NQ bars for that day exist locally, it also compares the direction with the replay's
(US100 CFD vs NQ futures: expect ~97-99% agreement, not 100%).

    JOURNAL=path/to/opening_drive_journal.csv F=0.125 M=1 K=6 RISK=1 SIZE=100000 ENTRY=950 \
        uv run python -m scripts.cfd_ea_journal_check

MODE=ORB (EA InpMode=1): the signal row logs the range high/low instead of the 09:30 open and signal close, so the
direction is checked only against NQ (scripts/cfdbest_20261217.py family ORB, range end = ENTRY).
"""
from __future__ import annotations

import os

import numpy as np
import pandas as pd


def main() -> int:
    path = os.environ.get("JOURNAL", "opening_drive_journal.csv")
    F, M, K = float(os.environ.get("F", .125)), float(os.environ.get("M", 1)), float(os.environ.get("K", 6))
    risk, size, entry = float(os.environ.get("RISK", 1)), float(os.environ.get("SIZE", 100000)), int(os.environ.get("ENTRY", 950))
    mode = os.environ.get("MODE", "OD").upper()
    j = pd.read_csv(path)
    sig = j[j.event == "signal"].copy()
    ent = j[j.event == "entry"].copy()
    print(f"journal {path}: {len(sig)} signals, {len(ent)} entries, {int((j.event == 'skip').sum())} skips, "
          f"{int((j.event == 'exit').sum())} exits")
    bad = 0
    for _, r in sig.iterrows():
        o930, sc, d, med, S, lots, vpp = (float(r[c]) for c in ("b", "c", "d", "e", "f", "g", "i"))
        want_d = int(np.sign(sc - o930))
        want_S = F * M * med
        want_lots = risk / 100 * size / want_S / vpp
        msgs = []
        if mode == "OD" and want_d != int(d):
            msgs.append(f"direction {int(d)} vs {want_d}")
        if abs(S - want_S) > 0.01 * want_S + 0.02:
            msgs.append(f"stop {S:.2f} vs {want_S:.2f}")
        if lots > want_lots * 1.0001 + 1e-9:
            msgs.append(f"lots {lots} above the risk size {want_lots:.2f}")
        if msgs:
            bad += 1
            print(f"  {r['a']}: " + "; ".join(msgs))
    for _, r in ent.iterrows():
        if r["a"] != "ok":
            print(f"  entry failed {r['ny']}: retcode {r['b']}")
            continue
        px, sl, tp = float(r["c"]), float(r["d"]), float(r["e"])
        dist_s, dist_t = abs(px - sl), abs(tp - px)
        if dist_s > 0 and abs(dist_t / dist_s - K) > 0.02 * K:
            bad += 1
            print(f"  {r['ny']}: target/stop {dist_t / dist_s:.2f} vs K {K}")
    try:
        import scripts.cfdverify_replay_20261217 as R
        days = pd.to_datetime(sig["a"], format="%Y.%m.%d", errors="coerce").dropna()
        if len(days):
            b = R.nq_bars(str(days.min().date() - pd.Timedelta(days=3)), str(days.max().date() + pd.Timedelta(days=2)))
            import scripts.cfdbest_20261217 as B
            fams, _, _ = B.family_setups(b)
            st = fams.get((mode, (entry // 100) * 60 + entry % 100), [])
            nq = {pd.Timestamp(s["day"]).date(): s["drive"] for s in st}
            same = [(int(float(r["d"])) == nq[pd.Timestamp(dd).date()])
                    for dd, (_, r) in zip(pd.to_datetime(sig["a"], format="%Y.%m.%d"), sig.iterrows())
                    if pd.Timestamp(dd).date() in nq]
            if same:
                print(f"direction agrees with NQ on {np.mean(same):.0%} of {len(same)} days with NQ data")
    except Exception as e:  # noqa: BLE001
        print(f"(NQ comparison skipped: {e})")
    print("OK: every logged decision follows the rule" if bad == 0 else f"{bad} rows need a look")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
