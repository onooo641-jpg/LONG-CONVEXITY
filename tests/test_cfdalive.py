import os
import subprocess
import sys

from scripts import cfdalive_20261226 as A


class B:
    fee, me, t = {0: 77.}, 0, 0

    def mk(self, second):
        def g():
            while True:
                yield False, False
        return g()


def test_quiet_account_is_closed_after_its_limit(monkeypatch):
    day = A.DAY
    monkeypatch.setattr(A.N, "_P", dict(ent=[day * k for k in range(20000, 20100)], LO="2024-10-04", HI="2024-12-31", YRS=1.))
    p = A.Alive([(k, 0) for k in range(100)], None, None, "66", True, {0: 30})
    lost = []
    monkeypatch.setattr(A.Alive, "open", lambda s, k, t=None: (s.b.update({k: B()}), s.g.update({k: s.b[k].mk(0)}), next(s.g[k]), s.on.update({k: False}), s.bought.update({k: 1})))
    monkeypatch.setattr(A.Alive, "failed", lambda s, k, t, fee: lost.append(t))
    B.ev = B.req = []
    p.run()
    assert p.lost == len(lost) == 2 and lost[1] - lost[0] == 31 * day


def test_cost_counts_toward_the_limits_only_with_the_switch():
    code = "import scripts.cfdrelay_20261226 as C; print(C.COSTLIM)"
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env={**os.environ, "COSTLIM": "1"})
    assert out.stdout.strip().endswith("True"), out.stderr[-300:]
