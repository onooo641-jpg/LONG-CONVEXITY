"""LIVECHECK self-test: does scripts/live_check.py call every day OK when the bot behaves, and catch faults?

    uv run python -m scripts.live_check_selftest_20261212

1. 40 random 2016-26 days (seed 1). The bot runs minute by minute with Jx's Lucid settings (as lucid_replay), its
   journal rows go to one file; the forward rows are made the way forward_822 makes them (run_model + broker_prices,
   ltf_sweep at $900). Expected: every day OK (no DATA/CHECK/STOP).
2. Fault injection on copies: (a) one placed order flipped to the other side, (b) one placed order removed with no
   reason, (c) a tick_crash row, (d) a 90 s order_timing row. Expected: (a)(b)(c) STOP, (d) CHECK.
"""
from __future__ import annotations

import json
import logging
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

import scripts.lucid_replay_20261210 as LR
import scripts.prop_replay_20261201 as PR
from bridge.journal import Journal
from bridge.live import LiveEngine
from bridge.topstepx import DryRunBroker
from ict import data as D

NY = PR.NY
N = 40


def one(day: str):
    logging.disable(logging.CRITICAL)
    import scripts.forward_822 as F
    bars = PR.day_bars(day)
    if bars.empty:
        return day, [], None
    b = bars[["ts", "open", "high", "low", "close", "volume"]]
    with tempfile.TemporaryDirectory() as tmp:
        j = Journal(Path(tmp) / "j.jsonl")
        conf = LR.cfg()
        eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf, bars=b), journal=j, risk_usd=LR.RISK)
        for m in pd.date_range(pd.Timestamp(f"{day} 09:30", tz=NY), pd.Timestamp(f"{day} 15:30", tz=NY), freq="1min"):
            eng.tick(m.tz_convert("UTC"))
            if eng.closed:
                break
        # order_timing compares wall-clock time with the historic signal time: meaningless in a replay.
        rows = [r for r in j.read() if r["event"] not in ("order_timing", "order_late")]
    sent = F.run_model("ltf_sweep", b, day)
    row = {"date": day, "model": "ltf_sweep", "sent": len(sent), "side": "", "entry": "", "stop": "", "target": "",
           "exit_reason": ""}
    if sent:
        s0 = sent[0]
        e, st, tg = F.broker_prices(s0["side"], s0["entry"], s0["stop"], s0["target"])
        row.update(side=s0["side"], entry=e, stop=st, target=tg)
    return day, rows, row


def check(journal_rows, fwd_rows, tmp: Path, tag: str) -> str:
    jp, fp = tmp / f"j_{tag}.jsonl", tmp / f"f_{tag}.csv"
    jp.write_text("\n".join(json.dumps(r, default=str) for r in journal_rows) + "\n")
    pd.DataFrame(fwd_rows).to_csv(fp, index=False)
    import contextlib
    import io
    from scripts import live_check
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        live_check.main(["--journal", str(jp), "--forward", str(fp)])
    return buf.getvalue()


def main() -> int:
    days_all = pd.read_parquet(D.PROCESSED_DIR / "nq_1m.parquet", columns=["ts"])["ts"]
    days_all = sorted(d for d in pd.Series(days_all.dt.tz_convert(NY).dt.normalize().dt.date.unique())
                      if pd.Timestamp("2016-01-04").date() <= d <= pd.Timestamp("2026-10-27").date()
                      and pd.Timestamp(d).dayofweek < 5)
    rng = np.random.default_rng(1)
    sample = sorted(str(d) for d in rng.choice(days_all, size=N, replace=False))
    with ProcessPoolExecutor(4) as pool:
        res = [r for r in pool.map(one, sample) if r[2] is not None]
    jrows = [r for _, rows, _ in res for r in rows]
    frows = [f for _, _, f in res]
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        out = check(jrows, frows, tmp, "clean")
        print("== 1. clean run")
        print(out)
        placed_days = [d for d, rows, _ in res if any(r["event"] == "placed" for r in rows)]
        d0 = placed_days[0]
        flip = [dict(r, side=("sell" if r["side"] == "buy" else "buy")) if r["event"] == "placed" and r.get("day") == d0
                else r for r in jrows]
        d1 = placed_days[1]
        drop = [r for r in jrows if not (r.get("day") == d1 and r["event"] in ("placed", "order_timing"))]
        d2 = placed_days[2]
        ts2 = next(r["ts"] for r in jrows if r.get("day") == d2)
        crash = jrows + [{"ts": ts2, "event": "tick_crash", "day": d2, "error": "test"}]
        d3 = placed_days[3]
        late = jrows + [{"ts": ts2.replace(ts2[:10], d3) if isinstance(ts2, str) else ts2, "event": "order_timing",
                         "key": f"{d3}T15:00:00+00:00|buy", "latency_s": 90.0}]
        for tag, rows, day, want in (("flip", flip, d0, "STOP"), ("drop", drop, d1, "STOP"),
                                     ("crash", crash, d2, "STOP"), ("late", late, d3, "CHECK")):
            o = check(rows, frows, tmp, tag)
            line = next((ln for ln in o.splitlines() if ln.strip().startswith(day)), "")
            got = line.split()[1] if line else "missing"
            print(f"== 2{tag}: {day} expected {want} got {got}: {'ok' if got == want else 'WRONG'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
