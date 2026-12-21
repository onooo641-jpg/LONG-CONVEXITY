"""CFDOOS action (docs/PREREG_CFDOOS_20261221.md): WSFunded Ultra and Finotive 1-Phase Pro go back to market entry (A1)
because LB60 lost to A1 on 2021-23 ticks overall and in 2 of 3 years. Re-prices the six-account book (CFDBOOK path).

Run: CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote.csv uv run python -u -m scripts.cfdoos_book_20261221
"""
import scripts.cfdbook_20261221 as BK
import scripts.cfdquote_20261221 as Q

for n in ("WSFunded Ultra 2-Phase 100K", "Finotive 1-Phase Pro 100K"):
    assert Q.AFTER[n] == ("LB60", None)
    Q.AFTER[n] = ("A1", None)

if __name__ == "__main__":
    print("CFDOOS action: WSFunded Ultra and Finotive 1-Phase Pro at market entry (A1); other four unchanged\n")
    BK.main()
