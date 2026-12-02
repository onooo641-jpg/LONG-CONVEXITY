import importlib
import os


def _reload(val):
    if val is None:
        os.environ.pop("BRIDGE_TARGET_R", None)
    else:
        os.environ["BRIDGE_TARGET_R"] = val
    import bridge.live
    import bridge.signals
    return importlib.reload(bridge.live).LIVE_CONFIG, importlib.reload(bridge.signals).LIVE_CONFIG


def test_default_is_the_frozen_one_to_one():
    a, b = _reload(None)
    assert a.target_r == 1.0 and b.target_r == 1.0 and a.min_session_bars == 0


def test_opt_in_075():
    try:
        a, b = _reload("0.75")
        assert a.target_r == 0.75 and b.target_r == 0.75
    finally:
        _reload(None)
