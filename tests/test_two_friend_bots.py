"""Two Topstep bots (his original and W) on two accounts: separate engines, and neither may enter opposite the other."""
import pandas as pd

from bridge.config import Config
from bridge.hedge import HedgeRegistry


def _cfg(monkeypatch, acct, strategy):
    for k, v in {"BRIDGE_BROKER": "topstepx", "TOPSTEPX_USERNAME": "x", "TOPSTEPX_API_KEY": "x",
                 "TOPSTEPX_ACCOUNT_ID": acct, "BRIDGE_PRESET": "Topstep 50K", "BRIDGE_STRATEGY": strategy}.items():
        monkeypatch.setenv(k, v)
    return Config.from_env(live=False)


def test_two_bots_do_not_hedge(monkeypatch, tmp_path):
    a = _cfg(monkeypatch, "1", "ltf_sweep")
    b = _cfg(monkeypatch, "2", "ltf_sweep#868W")
    assert a.strategy == "ltf_sweep" and b.strategy == "ltf_sweep#868W"
    assert a.engine_id != b.engine_id
    reg = HedgeRegistry(tmp_path / "h.json")
    now = pd.Timestamp("2026-12-08 15:00", tz="UTC")
    end = now + pd.Timedelta(hours=5)
    assert reg.claim("NQ", 1, "k1", now, end, engine=a.engine_id) is None          # original buys
    assert reg.claim("NQ", -1, "k2", now, end, engine=b.engine_id) is not None      # W may not sell against it
    assert reg.claim("NQ", 1, "k3", now, end, engine=b.engine_id) is None           # same direction is fine
