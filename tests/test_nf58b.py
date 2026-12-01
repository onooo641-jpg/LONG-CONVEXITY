

def test_814_price_resolution():
    import pandas as pd
    import scripts.batch_nf58b_20261201 as B
    days = pd.date_range("2024-01-02", periods=60, freq="B")
    B._TI = pd.DataFrame({"day": pd.date_range("2024-01-01", "2025-06-30", freq="D")})   # data runs well past the deals
    fd = pd.Timestamp("2024-01-01")
    paid = pd.DataFrame({"day": days, "c": [9.0] * 59 + [9.9]})
    assert B.price_resolution(paid, fd, 10.0) == (10.0, days[-1], "completed")
    unpaid = pd.DataFrame({"day": days, "c": [9.0] * 59 + [6.0]})
    assert B.price_resolution(unpaid, fd, 10.0) == (6.0, days[-1], "terminated")
    long = pd.DataFrame({"day": pd.date_range("2024-01-02", "2025-03-01", freq="B"), "c": 8.0})
    px, end, st = B.price_resolution(long, fd, 10.0)
    assert st == "terminated" and end >= fd + pd.Timedelta(days=400)
    B._TI = pd.DataFrame({"day": pd.date_range("2024-01-01", "2024-04-01", freq="D")})   # data ends soon after
    live = pd.DataFrame({"day": pd.date_range("2024-01-02", "2024-03-29", freq="B"), "c": 9.5})
    assert B.price_resolution(live, fd, 10.0)[2] == "unresolved"
    B._TI = None
