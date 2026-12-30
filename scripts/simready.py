"""Start-up of the account simulators (about 90 s), shared by the tests. init() does it once per process.
`uv run python -W ignore -m scripts.simready SOCKET` keeps one prepared process open; `SOCKET=... python3 -I scripts/simrun.py scripts.MODULE args` then runs a test in a copy of it at once.
Both ways use the same init(), so a test gives the same output with and without the prepared process."""
import sys

_G = None


def init():
    """-> scripts.grownext_20261230 with today's plans of all eleven $10K accounts loaded, payout and card costs on"""
    global _G
    if _G is None:
        argv, sys.argv = sys.argv, ["x", "none"]
        import scripts.grownext_20261230 as G
        W, L = G.E.setup()
        for m in (G, G.E, G.X):
            m.W, m.L = W, L
        G.G3.T.V = G.G3.C.arms()
        G.G3.T.B = G.G3.T.big()
        G.SPEC = G.specs()
        G.BIG0 = G.G3.T.V[G.C.FP]
        G.C.World.first = True
        G.N.load()
        G.R.XFER = G.N.XFER = (10., .02)
        sys.argv, _G = argv, G
    return _G


if __name__ == "__main__":
    import json
    import os
    import runpy
    import signal
    import socket
    import traceback

    from scripts import simready
    simready.init()
    path = sys.argv[1]
    if os.path.exists(path):
        os.unlink(path)
    s = socket.socket(socket.AF_UNIX)
    s.bind(path)
    s.listen(8)
    signal.signal(signal.SIGCHLD, signal.SIG_IGN)
    print("ready", flush=True)
    while True:
        c, _ = s.accept()
        mod, *args = json.loads(c.recv(65536))
        if os.fork():
            c.close()
            continue
        signal.signal(signal.SIGCHLD, signal.SIG_DFL)
        s.close()
        os.dup2(c.fileno(), 1)
        os.dup2(c.fileno(), 2)
        sys.argv = [mod, *args]
        try:
            runpy.run_module(mod, run_name="__main__", alter_sys=True) if not mod.endswith(".py") else runpy.run_path(mod, run_name="__main__")
        except SystemExit:
            pass
        except BaseException:
            traceback.print_exc()
        sys.stdout.flush()
        sys.stderr.flush()
        os._exit(0)
