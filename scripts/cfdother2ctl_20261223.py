"""CFDOTHER2 positive control: the same search on CFD programs that already pass on the main engine. MK=NQ."""
import scripts.cfdother2_20261223 as X

X.PROG.clear()
X.PROG.update({"FundingPips 1-Step Flex 100K": (1e5, 666., (.12,), .12, .03, 0, .8, "ev14"), "Finotive 1-Phase 100K": (1e5, 650., (.10,), .075, .04, 0, .8, "ev7"),
               "Finotive 1-Phase Pro 100K": (1e5, 914., (.10,), .08, .04, 0, .8, "ev7"), "Venus 1-Step 100K": (1e5, 450., (.08,), .15, .06, 0, .95, "ev14d")})
X.PAY.update({"ev14": ((14, 0., 0),), "ev7": ((7, 0., 0),), "ev14d": ((14, 0., 5),)})
X.costlev = lambda n, mk: (1.5e-4, 5. if n.startswith("FundingPips") else 20.)

if __name__ == "__main__":
    X.main()
