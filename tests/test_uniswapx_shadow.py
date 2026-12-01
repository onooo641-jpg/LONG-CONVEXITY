"""#820 shadow quoter scoring (pure functions)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import uniswapx_shadow as S  # noqa: E402


def test_best_net_respects_budget_and_gas():
    src = {"kyber": {"out": 1000.0, "gas_usd": 0.5, "ms": 200}, "paraswap": {"out": 1010.0, "gas_usd": 0.5, "ms": 400}}
    assert S.best_net(src, upu=0.01, budget=True) == (950.0, 200, "kyber")       # paraswap outside 350 ms; gas 0.5$/0.01 = 50 units
    assert S.best_net(src, upu=0.01, budget=False)[2] == "paraswap"


def test_evaluate_margins_and_post_fill_profit():
    rows = [{"q0": (1010.0, 200, "k"), "qpost": (1009.0, 0, "k"), "settled_out": 1000.0},   # wins at 1 and 3 bps
            {"q0": (1000.2, 200, "k"), "qpost": (999.0, 0, "k"), "settled_out": 1000.0}]    # wins at 1 bp? 1000.2*0.9999=1000.1 -> yes
    st, lat = S.evaluate(rows)
    assert st[1]["wins"] == 2 and st[3]["wins"] == 1 and st[10]["wins"] == 1
    q = 1010.0 * (1 - 3 / 1e4)
    assert abs(st[3]["mean_profit_bps"] - (1009.0 - q) / 1000.0 * 1e4) < 1e-9
    assert lat == [200, 200]
