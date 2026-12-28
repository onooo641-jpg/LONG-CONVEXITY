"""The CFD paper log also logs half-days, closed at 12:55 like the bot; other days are unchanged."""
import pandas as pd

from scripts import forward_cfd as F


def bars(iv):
    rows = []
    for d in pd.bdate_range("2026-11-16", "2026-12-24"):
        last = 13 * 60 + 14 if d == pd.Timestamp("2026-12-24") else 959
        for m in range(560, last + 1, iv):
            x = 25_000 + (m - 570) * (1 if m > 569 else 0) * .5
            rows.append((pd.Timestamp(d + pd.Timedelta(minutes=m), tz=F.NY).tz_convert("UTC"), x, x + 100, x - .1 if m > 570 else x - 100, x + .5))
    return pd.DataFrame(rows, columns=["ts", "open", "high", "low", "close"])


def test_half_day(monkeypatch, tmp_path):
    monkeypatch.setattr(F, "yahoo", lambda iv, rg, sym="NQ=F": bars(int(iv[:-1])))
    monkeypatch.setattr(F, "LOG", tmp_path / "log.csv")
    real = pd.Timestamp

    class Now(real):
        @classmethod
        def now(cls, tz=None):
            return real("2026-12-24 22:00", tz=F.NY)
    monkeypatch.setattr(F.pd, "Timestamp", Now)
    F.main()
    f = pd.read_csv(tmp_path / "log.csv")
    a, b = f[(f.date == "2026-12-24") & (f.rule == "OD575")], f[(f.date == "2026-12-23") & (f.rule == "OD575")]
    assert len(a) == 2 and len(b) == 2
    print(a.to_string(), b.to_string())
    assert set(a.exit_ts_ny) <= {"12:54"} or (a.exit_kind != "close").all()
    assert set(b.exit_ts_ny) <= {"15:55"} or (b.exit_kind != "close").all()
