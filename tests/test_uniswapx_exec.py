"""#820c simulated-swap scoring and storage-slot probing (pure functions, RPC mocked)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import uniswapx_exec as X  # noqa: E402


def test_keccak_vectors():
    assert X.keccak256(b"").hex().startswith("c5d2460186f7233c")
    assert X.keccak256(b"Transfer(address,address,uint256)").hex().startswith("ddf252ad")


def test_research_address_shape():
    assert X.RESEARCH.startswith("0x") and len(X.RESEARCH) == 42


def test_probe_decodes_slot_and_layout(monkeypatch):
    want = X.hx(X.bal_slot(X.RESEARCH, 9, False))     # e.g. native USDC balances at slot 9

    def fake_rpc(method, params, timeout=8.0):
        diff = params[2]["0xtok"]["stateDiff"]
        return diff[want], None                       # the token returns whatever sits in its real balance slot
    monkeypatch.setattr(X, "_rpc", fake_rpc)
    assert X._probe("0xtok", "0x", lambda s, v: X.bal_slot(X.RESEARCH, s, v)) == (9, False)
    want = X.hx(X.allow_slot(X.RESEARCH, "0x" + "11" * 20, X.ERC7201_ERC20 + 1, True))
    assert X._probe("0xtok", "0x", lambda s, v: X.allow_slot(X.RESEARCH, "0x" + "11" * 20, s, v)) == (X.ERC7201_ERC20 + 1, True)


def test_sane_and_best_sim():
    src = {"kyber": {"quoted": 1000, "sim": 990}, "openocean": {"quoted": 3000, "sim": 1000},   # 0.33 of own quote: not sane
           "paraswap": {"error": "x"}}
    assert X.sane(src["openocean"]) is None
    assert X.best_sim(src, gas_out=5) == 985


def test_score_unexecutable_and_profit():
    rows = [{"q0": (1010.0, 200, "k"), "settled_out": 1000.0, "spost": {"k": {"quoted": 1010, "sim": 1010}}, "gas_out": 0, "upu": 1.0},
            {"q0": (1010.0, 200, "k"), "settled_out": 1000.0, "spost": {"k": {"error": "revert"}}, "gas_out": 0, "upu": 1.0},
            {"q0": (900.0, 200, "k"), "settled_out": 1000.0, "spost": {}, "gas_out": 0, "upu": 1.0}]
    s = X.score(rows, 3)
    assert s["orders"] == 3 and s["wins"] == 2 and s["n_sim"] == 1 and s["unexec"] == 1 and s["coverage"] == 0.5
    q = 1010.0 * (1 - 3e-4)
    assert abs(s["mean"] - (1010 - q) / 1000 * 1e4) < 1e-9 and abs(s["usd"] - (1010 - q)) < 1e-9


def test_verdict_rules():
    base = {"orders": 160, "wins": 60, "share": 0.375, "n_sim": 55, "coverage": 55 / 60, "usd": 10.0, "mean": 1.0, "trimmed": 0.5}
    assert X.verdict(base, 300).startswith("PASS")
    assert X.verdict(dict(base, trimmed=-0.1), 300).startswith("FAIL")
    assert X.verdict(dict(base, coverage=0.7), 300).startswith("INCONCLUSIVE")
    assert X.verdict(dict(base, orders=100), 300).startswith("not final")
    assert X.verdict(base, 400).startswith("FAIL")
