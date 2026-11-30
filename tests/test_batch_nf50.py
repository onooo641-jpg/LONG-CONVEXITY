import scripts.batch_nf50_20261130 as N


def test_vnorm():
    assert N.vnorm("kraken", "PF_XBTUSD") == "BTC"
    assert N.vnorm("kraken", "PF_ETHUSD") == "ETH"
    assert N.vnorm("bitfinex", "AVAXF0:USTF0") == "AVAX"
    assert N.vnorm("woo", "PERP_SOL_USDT") == "SOL"
    assert N.vnorm("woo", "PERP_1000PEPE_USDT") == "PEPE"
