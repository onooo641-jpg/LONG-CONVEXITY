from scripts import cfdcross_20261226 as C


class B:
    def __init__(self):
        self.paid = []

    def buy(self, t, fee):
        self.paid.append((t, fee))


def test_failed_account_is_replaced_at_once_only_when_it_is_the_last_one():
    p = C.Pair([], None, None, "66")
    p.b = {0: B()}
    p.failed(0, 5, 79.)
    assert p.b[0].paid == [(5, 79.)] and not p.owed
    p.b[1] = B()
    p.failed(0, 9, 79.)
    assert len(p.b[0].paid) == 1 and p.owed == {0: 79.}
