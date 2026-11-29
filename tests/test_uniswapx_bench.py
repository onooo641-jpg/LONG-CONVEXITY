import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import uniswapx_bench as B  # noqa: E402


def test_budget_picks_best_net_within_350ms():
    src = {"kyber": {"out": 1000, "gas_usd": 0.0, "ms": 200}, "odos": {"out": 1010, "gas_usd": 0.0, "ms": 400},
           "paraswap": {"out": 1005, "gas_usd": 1.0, "ms": 100}, "openocean": {"error": "x", "ms": 50}}
    b = B.budget(src, upu=1.0)  # paraswap net 1004 beats kyber 1000; odos is over budget
    assert b[4] == "paraswap" and b[1] == 1005


def test_summarize_counts_competitive(tmp_path):
    B.set_dir(tmp_path)
    ev = [{"event": "start", "ts": 0}, {"event": "new", "hash": "h", "legs": ["a", "1", "b", "0", "0"], "ts": 1}]
    for i in range(3):
        ev.append({"event": "mquote", "hash": "h", "ts": 2 + i, "src": {
            "kyber": {"out": 1000, "out_usd": 1000.0, "gas_usd": 0.0, "ms": 100},
            "odos": {"out": 1003, "gas_usd": 0.0, "ms": 120}}})
    ev += [{"event": "final", "hash": "h", "status": "filled", "fillTimestamp": 10,
            "settledAmounts": [{"tokenOut": "b", "amountOut": "1001"}], "ts": 11}, {"event": "stop", "ts": 3600}]
    B.LOG.write_text("\n".join(json.dumps(e) for e in ev) + "\n")
    lines = B.summarize()
    assert "budget (best of sources <= 350 ms) 100.0% vs Kyber-only 0.0%" in lines[2]
