import pandas as pd

import scripts.review_529_forward as R


def test_combined_rule():
    w389 = pd.DataFrame({"coin": ["A", "B", "C"], "day": ["2026-12-02", "2026-12-02", "2026-11-30"], "ret": [0.05, 0.10, 0.2], "size": [1, 1, 1]})
    w520 = pd.DataFrame({"coin": ["A", "D"], "day": ["2026-12-02", "2026-12-03"], "ret": [0.0, 0.0], "ret522": [0.02, None], "size": [1, 1]})
    f = R.combined(w389, w520)
    # A: #522 wins the coin-day (0.02); B: #389 (0.10); C: before the window; D: next close not known yet
    assert sorted(zip(f["coin"], f["rule"], f["r"])) == [("A", "522", 0.02), ("B", "389", 0.10)]


def test_executable_figures_keep_every_389_fill():
    import pandas as pd

    from scripts.review_529_forward import executable
    w389 = pd.DataFrame({"coin": ["A", "B"], "day": ["2026-12-02", "2026-12-02"], "ret": [-0.01, 0.03], "size": [1.0, 1.0]})
    w520 = pd.DataFrame({"coin": ["A"], "day": ["2026-12-02"], "ret522": [0.05], "size": [1.0]})
    x = executable(w389, w520)
    assert (x["n522"], x["nboth"]) == (1, 3)
    assert abs(x["m522"] - 0.05) < 1e-12 and abs(x["mboth"] - 0.07 / 3) < 1e-12


def test_empty_logs_do_not_crash():
    import pandas as pd

    from scripts.review_529_forward import combined, executable
    w389 = pd.DataFrame(columns=["coin", "day", "level", "fill", "close", "ret", "size"])
    w520 = pd.DataFrame(columns=["coin", "day", "level", "fill", "close", "ret", "size", "ret522"])
    assert combined(w389, w520).empty and executable(w389, w520)["n522"] == 0
