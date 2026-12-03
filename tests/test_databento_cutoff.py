from scripts.fetch_databento import licensed_end


def test_licensed_end_parses_cutoff():
    msg = ("422 dataset_unavailable_range\nPart or all of your request for dataset 'GLBX.MDP3' requires a subscription "
           "and/or license to access. Try again with an end time before 2026-12-02T18:05:13.517977000Z.")
    assert licensed_end(msg) == "2026-12-02"


def test_licensed_end_ignores_other_errors():
    assert licensed_end("500 server error") is None
