from scripts import cfdrelay_20261226 as C


def test_simulators_are_edited_as_intended():
    """every text edit must hit exactly once, else the relay would silently run on changed rules"""
    f, p = C.gen_firms(), C.gen_fp()
    assert "yield did" in f and "yield did" in p and "W.failed" in f and "W.failed" in p
    assert f.count("did = True") == p.count("did = True") == 1


def test_a_failed_account_waits_only_if_the_other_is_alive():
    w = C.World.__new__(C.World)
    w.ev, w.pt, w.owed, w.me, w.acc = [], 0., {}, 0, {0: None}
    w.failed(5, 77.)
    assert w.ev == [(5, -77.)] and not w.owed
    w.acc[1] = None
    w.failed(9, 77.)
    assert len(w.ev) == 1 and w.owed == {0: 77.}
