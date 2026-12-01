"""#822: the live engine running each own strategy sends exactly the research generator's orders (bars known so far only)."""
from __future__ import annotations

import dataclasses

import pandas as pd
import pytest

from bridge.journal import Journal
from bridge.live import LiveEngine
from bridge.signals import OWN
from bridge.topstepx import DryRunBroker
from ict import data as D
from strategies import registry
from tests.test_live import cfg, needs_data

NY = "America/New_York"
DAY = "2023-03-08"


@pytest.fixture(scope="module")
def window():
    edge = pd.Timestamp(DAY, tz="UTC")
    f = pd.read_parquet(D.PROCESSED_DIR / "nq_1m.parquet",
                        filters=[("ts", ">=", edge - pd.Timedelta(days=7)), ("ts", "<", edge + pd.Timedelta(days=1))])
    return f.reset_index(drop=True)


@needs_data
@pytest.mark.parametrize("name", OWN)
def test_engine_sends_what_the_research_generator_finds(name, window, tmp_path):
    conf = dataclasses.replace(cfg(), strategy=name)
    j = Journal(tmp_path / "j.jsonl")
    eng = LiveEngine(cfg=conf, broker=DryRunBroker(conf, bars=window[["ts", "open", "high", "low", "close", "volume"]]),
                     journal=j, risk_usd=900.0)
    for m in pd.date_range(pd.Timestamp(f"{DAY} 06:55", tz=NY), pd.Timestamp(f"{DAY} 15:29", tz=NY), freq="1min"):
        eng.tick(m.tz_convert("UTC"))
        if eng.closed:
            break
    sent = [(r["key"].split("|")[0], r["entry"], r["stop"], r["target"]) for r in j.read() if r["event"] == "placed"]

    five = D.add_time_columns(D.resample(window[["ts", "open", "high", "low", "close", "volume"]], "5min"))
    five = five[five["ts"] < pd.Timestamp(f"{DAY} 18:00", tz=NY).tz_convert("UTC")]
    o = registry.generate(name, five)
    o = o[pd.to_datetime(o["trading_date"]).dt.date == pd.Timestamp(DAY).date()]
    want = [(pd.Timestamp(r.valid_from).isoformat(), float(r.entry_price), float(r.stop_price), float(r.target_price))
            for r in o.itertuples()]
    assert sent == want
