"""#859 Stage 1 (kill-only): do fast, filtered early buyers of new Pump.fun coins make money?

Rules: docs/PREREG_859_PUMPFUN_EARLY_BUYERS_20261202.md (addenda A, B, C). Measurement only, no money.
Reads data/pumpfun/sample.jsonl, data/pumpfun/gt/gt_*.jsonl and data/pumpfun/rpc_early_*.jsonl.gz.

    uv run python -m scripts.pumpfun_859_20261202 | tee docs/jx_runs/pumpfun_859_20261202.txt
"""
from __future__ import annotations

import argparse
import json
import math
import random
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1] / "data" / "pumpfun"
FIX_EPOCH = 1796193681          # addendum B fix: only coins sampled at or after this are analysed
STAKE = 0.1                     # SOL per bot trade
FEE = 0.0125                    # Pump.fun bonding-curve fee per side (on-chain, addendum C)
TX_COST = 0.0015                # Jito 0.001 + priority 0.0005 SOL per transaction
K = 30.0 * 1.073e9              # virtual-reserve constant (SOL x tokens)
SUPPLY = 1e9
TP, SL, HOLD = 2.0, 0.5, 1800
KILL_MEAN, KILL_TP = -0.10, 0.02
SOL_USD = 130.0                 # only for the $/yr arithmetic line; stated, not a result


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


WSOL = "So11111111111111111111111111111111111111112"


def sol_quoted(rec):
    """Addendum F: every trade quoted in wrapped SOL (the quote token is fixed at creation)."""
    q = {a["to_token_address"] if a["kind"] == "sell" else a["from_token_address"] for a in rec.get("trades", [])}
    return q == {WSOL}


def gt_trades(rec):
    out = []
    for a in rec["trades"]:
        buy = a["kind"] == "buy"
        sol = float(a["from_token_amount"] if buy else a["to_token_amount"])
        tok = float(a["to_token_amount"] if buy else a["from_token_amount"])
        if sol <= 0 or tok <= 0:
            continue
        out.append({"t": ts(a["block_timestamp"]), "slot": int(a["block_number"]), "w": a["tx_from_address"],
                    "buy": buy, "sol": sol, "tok": tok})
    return sorted(out, key=lambda x: (x["slot"], x["t"]))


def rpc_trades(rec):
    if rec.get("source") == "events":           # exact Pump.fun TradeEvents (same amounts GeckoTerminal reports)
        return sorted(({**x, "t": float(x["t"])} for x in rec["trades"] if x.get("t") and x["sol"] > 0 and x["tok"] > 0),
                      key=lambda x: (x["slot"], x["t"]))
    out = []
    for x in rec["trades"]:
        if not x.get("t") or not x.get("tok"):
            continue
        buy = x["tok"] > 0
        sol = (-x["sol"] - x["fee"]) if buy else (x["sol"] + x["fee"])
        if sol <= 0:
            continue
        out.append({"t": float(x["t"]), "slot": int(x["slot"]), "w": x["signer"], "buy": buy, "sol": sol, "tok": abs(x["tok"])})
    return sorted(out, key=lambda x: (x["slot"], x["t"]))


def merge(g):
    """One record per coin. Legacy: one read at >= 40 min. v2 (addendum E): reads at 10 and 40 min, unioned;
    complete only if the 10-min read is not truncated and the 40-min read reaches back past the 10-min read's end."""
    if "legacy" in g:
        return g["legacy"]
    a, b = g.get("r10"), g.get("r40")
    if a is None or a["status"] != "ok":
        return {**(a or b), "status": "failed"}
    if a["truncated"]:
        return {**a, "truncated": True}
    if b is None:
        return {**a, "status": "pending"}
    if b["status"] != "ok":
        return {**b, "status": "failed"}
    gap = b["truncated"] and b["trades"] and a["trades"] and \
        min(x["block_timestamp"] for x in b["trades"]) >= max(x["block_timestamp"] for x in a["trades"])
    seen, trades = set(), []
    for x in a["trades"] + b["trades"]:
        k = (x["tx_hash"], x["kind"], x["from_token_amount"], x["to_token_amount"])
        if k not in seen:
            seen.add(k)
            trades.append(x)
    return {**b, "truncated": bool(gap), "trades": trades}


def load(fix_epoch):
    sample = {}
    for line in (ROOT / "sample.jsonl").read_text().splitlines():
        r = json.loads(line)
        sample.setdefault(r["mint"], r)
    reads = defaultdict(dict)
    for f in sorted((ROOT / "gt").glob("gt_*.jsonl")):
        for line in f.read_text().splitlines():
            r = json.loads(line)
            reads[r["mint"]].setdefault(r.get("read", "legacy"), r)
    gt = {m: merge(g) for m, g in reads.items()}
    early = {}
    for f in sorted(ROOT.glob("rpc_early_*.jsonl")):
        for line in f.read_text().splitlines():
            r = json.loads(line)
            early.setdefault(r["mint"], r)
    coins = {m: s for m, s in sample.items() if s.get("sampled_at", 0) >= fix_epoch and s.get("created_ms")}
    return coins, gt, early


def impact(price):
    return STAKE / math.sqrt(price * K) if price > 0 else 0.0


def vwap(tr):
    s, q = sum(x["sol"] for x in tr), sum(x["tok"] for x in tr)
    return s / q if q else None


def score(tr, entry, t_entry):
    """Returns (net return, hit TP?, reason)."""
    after = [x for x in tr if x["t"] > t_entry]
    exit_p, why, tp = None, "mark", False
    for i, x in enumerate(after):
        p = x["sol"] / x["tok"]
        trig = "tp" if p >= TP * entry else "sl" if p <= SL * entry else "time" if x["t"] >= t_entry + HOLD else None
        if trig:
            nxt = after[i + 1] if i + 1 < len(after) else x
            exit_p, why, tp = nxt["sol"] / nxt["tok"], trig, trig == "tp"
            break
    if exit_p is None:
        last = after[-1] if after else ([x for x in tr if x["t"] <= t_entry] or [None])[-1]
        exit_p = last["sol"] / last["tok"] if last else entry
    return exit_p, tp, why


def net(entry, exit_p, fee=FEE):
    tokens = STAKE * (1 - fee) / (entry * (1 + impact(entry)))
    proceeds = tokens * exit_p * (1 - impact(exit_p)) * (1 - fee)
    return (proceeds - STAKE - 2 * TX_COST) / STAKE


def coin_rows(coins, gt, early):
    by_creator = defaultdict(list)
    for m, s in coins.items():
        by_creator[s["creator"]].append(s["created_ms"] / 1000)
    rows, status = [], defaultdict(int)
    for m, s in coins.items():
        g = gt.get(m)
        if g is None:
            status["not_read"] += 1
            continue
        if g["status"] == "pending":
            status["pending_40min_read"] += 1
            continue
        if g["status"] == "ok" and g["trades"] and not sol_quoted(g):
            status["excluded_non_sol_quote"] += 1
            continue
        if g["status"] != "ok":
            status["failed"] += 1
            rows.append({"mint": m, "missing": "failed"})
            continue
        if g["truncated"]:
            if m in early and early[m]["trades"]:
                tr, src = rpc_trades(early[m]), "rpc"
            else:
                status["busy_missing"] += 1
                rows.append({"mint": m, "missing": "busy"})
                continue
        else:
            tr, src = gt_trades(g), "gt"
        status[f"ok_{src}"] += 1
        if not tr:
            status["no_trades"] += 1
            continue
        t0 = s["created_ms"] / 1000
        slot0 = tr[0]["slot"] if tr[0]["t"] <= t0 + 2 else None
        if slot0 is None:
            status["no_creation_slot"] += 1
        creator = s["creator"]
        in0 = [x for x in tr if x["slot"] == slot0] if slot0 is not None else []
        cre_tok = sum(x["tok"] for x in in0 if x["w"] == creator and x["buy"])
        others0 = {x["w"] for x in in0 if x["buy"] and x["w"] != creator}
        prior = sum(1 for c in by_creator[creator] if t0 - 7 * 86400 <= c < t0)
        trap = cre_tok / SUPPLY > 0.10 or len(others0) >= 3 or prior > 5
        r = {"mint": m, "src": src, "t0": t0, "trap": trap, "cre_pct": cre_tok / SUPPLY, "bundled": len(others0),
             "prior": prior, "n_trades": len(tr), "trades": tr, "creator": creator}
        for name, horizon in (("b10", 10), ("b60", 60)):
            post = [x for x in tr if (slot0 is None or x["slot"] > slot0) and x["t"] <= t0 + horizon]
            buys = [x for x in post if x["buy"] and x["w"] != creator]
            entry = vwap(buys)
            if entry is None:
                before = [x for x in tr if x["t"] <= t0 + horizon]
                entry = before[-1]["sol"] / before[-1]["tok"] if before else None
            if entry:
                ex, tp, why = score(tr, entry, t0 + horizon)
                r[name] = (net(entry, ex), tp, why, net(entry, ex, fee=0.0))
        if slot0 is not None:
            buys0 = [x for x in in0 if x["buy"] and x["w"] != creator] or [x for x in in0 if x["buy"]]
            entry = vwap(buys0)
            if entry:
                ex, tp, why = score([x for x in tr if x["slot"] > slot0], entry, in0[-1]["t"] - 1e-6)
                r["b0"] = (net(entry, ex), tp, why, net(entry, ex, fee=0.0))
        rows.append(r)
    return rows, status


def boot_upper(xs, n=2000, seed=1):
    rnd = random.Random(seed)
    means = sorted(sum(rnd.choice(xs) for _ in xs) / len(xs) for _ in range(n))
    return means[int(0.975 * n)], means[int(0.025 * n)]


def summ(label, vals):
    if not vals:
        print(f"  {label}: no trades")
        return None
    rets = [v[0] for v in vals]
    hi, lo = boot_upper(rets)
    tp = sum(v[1] for v in vals) / len(vals)
    why = defaultdict(int)
    for v in vals:
        why[v[2]] += 1
    print(f"  {label}: n={len(vals)} mean {sum(rets)/len(rets):+.1%} (95% {lo:+.1%}..{hi:+.1%}) median {median(rets):+.1%} "
          f"positive {sum(r > 0 for r in rets)/len(rets):.0%} TP hit {tp:.1%} | fee-0 mean {sum(v[3] for v in vals)/len(vals):+.1%} "
          f"| exits {dict(why)}")
    return sum(rets) / len(rets), hi, tp


def wallets(rows):
    pnl = defaultdict(lambda: [0.0, 0.0, 0.0])      # (wallet, coin) -> sol out - sol in, tok bought, tok sold
    early_buys = defaultdict(int)
    for r in rows:
        if "trades" not in r:
            continue
        for x in r["trades"]:
            k = (x["w"], r["mint"])
            if x["buy"]:
                pnl[k][0] -= x["sol"]; pnl[k][1] += x["tok"]
                if x["t"] <= r["t0"] + 10 and x["w"] != r["creator"]:
                    early_buys[x["w"]] += 1
            else:
                pnl[k][0] += x["sol"]; pnl[k][2] += x["tok"]
    per_w = defaultdict(float)
    for (w, _), (p, b, s) in pnl.items():
        if b > 0 and s >= 0.99 * b:
            per_w[w] += p
    vals = sorted(per_w.values())
    if vals:
        pos = [v for v in vals if v > 0]
        top = sorted(pos, reverse=True)[: max(1, len(vals) // 100)]
        print(f"  Q1 wallets that fully exited a coin: {len(vals)}; positive {len(pos)/len(vals):.0%}; median {median(vals):+.4f} SOL; "
              f"top 1% take {sum(top)/max(sum(pos),1e-9):.0%} of all winners' profit")
    snipers = [w for w, n in early_buys.items() if n >= 20]
    sp = sorted(per_w.get(w, 0.0) for w in snipers)
    if sp:
        print(f"  Active early wallets (>= 20 buys within 10 s): {len(sp)}; positive {sum(v > 0 for v in sp)/len(sp):.0%}; "
              f"median {median(sp):+.3f} SOL; total {sum(sp):+.2f} SOL (realised, fully exited coins only)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix-epoch", type=int, default=FIX_EPOCH)
    a = ap.parse_args()
    coins, gt, early = load(a.fix_epoch)
    rows, status = coin_rows(coins, gt, early)
    ok = [r for r in rows if "trades" in r]
    missing_busy = [r for r in rows if r.get("missing") == "busy"]
    failed = [r for r in rows if r.get("missing") == "failed"]
    print(f"#859 Stage 1 — coins sampled after fix: {len(coins)}; status {dict(sorted(status.items()))}")
    if ok:
        t0s = [r["t0"] for r in ok]
        print(f"  creation times {datetime.utcfromtimestamp(min(t0s)):%Y-%m-%d %H:%M} .. {datetime.utcfromtimestamp(max(t0s)):%Y-%m-%d %H:%M} UTC; "
              f"trap-filtered out {sum(r['trap'] for r in ok)}/{len(ok)} "
              f"(creator>10% {sum(r['cre_pct']>0.10 for r in ok)}, bundled>=3 {sum(r['bundled']>=3 for r in ok)}, serial>5 {sum(r['prior']>5 for r in ok)})")
    print("Entries (net of 1.25%/side fee, own impact, 0.003 SOL tx costs; 0.1 SOL per trade):")
    summ("creation slot, unfiltered (filters not knowable)", [r["b0"] for r in ok if "b0" in r])
    summ("first 10 s, unfiltered", [r["b10"] for r in ok if "b10" in r])
    res = summ("first 10 s, FILTERED (kill-test rule)", [r["b10"] for r in ok if "b10" in r and not r["trap"]])
    summ("first 60 s, unfiltered", [r["b60"] for r in ok if "b60" in r])
    summ("first 60 s, filtered", [r["b60"] for r in ok if "b60" in r and not r["trap"]])
    filt = [r["b10"] for r in ok if "b10" in r and not r["trap"]]
    if missing_busy and filt:
        best = (net(1.0, 2.0), True, "best-case", net(1.0, 2.0, 0.0))
        print("  Busy coins missing → scored as best case (+100% exit):")
        summ("first 10 s, FILTERED + missing busy at best case", filt + [best] * len(missing_busy))
    share_failed = len(failed) / max(1, len(rows))
    print(f"Failed reads {len(failed)} ({share_failed:.1%}); busy coins missing {len(missing_busy)}")
    wallets(ok)
    if res is None:
        print("VERDICT: no data")
        return
    mean, hi, tp = res
    if share_failed > 0.10:
        verdict = "INCONCLUSIVE (>10% failed reads)"
    elif (mean <= KILL_MEAN and hi < 0) or tp < KILL_TP:
        verdict = "KILL"
    else:
        verdict = "NOT KILLED at Stage 1 (cannot pass here; full 3-month test needed)"
    span_days = (max(r["t0"] for r in ok) - min(r["t0"] for r in ok)) / 86400
    n_per_day = len(filt) / span_days if span_days >= 1 / 24 else float("nan")
    print(f"Arithmetic: {n_per_day:.0f} filtered trades/day in our sample (a subset of all coins) x 0.1 SOL x mean {mean:+.1%} "
          f"= {n_per_day*365*STAKE*mean:+.1f} SOL/yr (~${n_per_day*365*STAKE*mean*SOL_USD:+,.0f} at ${SOL_USD:.0f}/SOL)")
    print(f"VERDICT (filtered 10 s rule; kill if mean <= {KILL_MEAN:.0%} with upper bound < 0, or TP hit < {KILL_TP:.0%}): {verdict}")


if __name__ == "__main__":
    main()
