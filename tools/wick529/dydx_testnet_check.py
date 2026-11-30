"""dYdX TESTNET check for #529 (no real money). Runs on GitHub Actions only.

Creates an ephemeral wallet (never saved), funds it from the public testnet faucet, then:
  1. places post-only LONG-TERM (stateful) bids 50% below market across markets until the chain refuses -> stateful cap;
  2. cancels them;
  3. places post-only SHORT-TERM bids (good-til-block +20) until refused -> short-term cap (is the equity tier enforced?);
and writes a JSON report. Bids are far below market, so nothing fills. The mnemonic exists only in memory for this run.

    python tools/wick529/dydx_testnet_check.py --out data/public/dydx_testnet_check.json
"""
from __future__ import annotations

import argparse
import asyncio
import json
import random
import time
import traceback


async def run(out_path, max_orders=330):
    rep = {"started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "steps": []}

    def note(**k):
        rep["steps"].append(k)
        print(k, flush=True)

    try:
        from mnemonic import Mnemonic
        from dydx_v4_client import MAX_CLIENT_ID, OrderFlags
        from dydx_v4_client.faucet_client import FaucetClient
        from dydx_v4_client.node.client import NodeClient
        from dydx_v4_client.wallet import Wallet
        from dydx_v4_client.indexer.rest.constants import OrderType
        from dydx_v4_client.indexer.rest.indexer_client import IndexerClient
        from dydx_v4_client.key_pair import KeyPair
        from dydx_v4_client.network import TESTNET
        from dydx_v4_client.node.market import Market
        from v4_proto.dydxprotocol.clob.order_pb2 import Order

        mn = Mnemonic("english").generate(strength=256)
        key = KeyPair.from_mnemonic(mn)
        address = Wallet(key, 0, 0).address
        note(step="wallet", address=address)
        node = await NodeClient.connect(TESTNET.node)
        indexer = IndexerClient(TESTNET.rest_indexer)
        import dydx_v4_client.network as netmod
        note(step="network_config", fields=[a for a in dir(TESTNET) if not a.startswith("_")],
             module_names=[a for a in dir(netmod) if a.isupper() or "FAUCET" in a.upper()])
        furl = getattr(TESTNET, "faucet_url", None) or getattr(netmod, "TESTNET_FAUCET", None) or "https://faucet.v4testnet.dydx.exchange"
        faucet = FaucetClient(furl)
        # addendum: native tokens first, wait for the account, then USDC to the subaccount (earlier USDC requests returned 202
        # but never reached a fresh subaccount)
        try:
            rn = await faucet.fill_native(address)
            note(step="faucet_native", status=getattr(rn, "status_code", str(rn)[:100]))
        except Exception as e:  # noqa: BLE001
            note(step="faucet_native", error=f"{type(e).__name__}: {str(e)[:150]}")
        acct = None
        for k in range(36):
            try:
                acct = await node.get_account(address)
                note(step="account_on_chain", after_s=10 * k)
                break
            except Exception:  # noqa: BLE001
                time.sleep(10)
        if acct is None:
            raise RuntimeError("account did not appear")
        time.sleep(15)
        sts = []
        for k in range(3):
            try:
                r = await faucet.fill(address, 0, 2000)
                sts.append(getattr(r, "status_code", str(r)[:60]))
            except Exception as e:  # noqa: BLE001
                sts.append(f"{type(e).__name__}: {str(e)[:80]}")
            time.sleep(60)
            try:
                sub = await indexer.account.get_subaccount(address, 0)
                if float(((sub or {}).get("subaccount") or {}).get("equity") or 0) > 0:
                    break
            except Exception:  # noqa: BLE001
                pass
        note(step="faucet_usdc", status=sts)
        try:
            bals = await node.get_account_balances(address)
            bl = [(b.denom, b.amount) for b in getattr(bals, "balances", [])] if not isinstance(bals, list) else [(b.denom, b.amount) for b in bals]
            note(step="bank_balances", balances=bl)
            usdc = [(d, int(a)) for d, a in bl if d.startswith("ibc/") or "usdc" in d.lower()]
            if usdc:
                wallet0 = await Wallet.from_mnemonic(node, mn, address)
                q = usdc[0][1]
                tx = await node.deposit(wallet0, address, 0, 0, q)
                note(step="deposit_to_subaccount", quantums=q, code=getattr(getattr(tx, "tx_response", None), "code", None),
                     log=str(getattr(getattr(tx, "tx_response", None), "raw_log", ""))[:200])
        except Exception as e:  # noqa: BLE001
            note(step="bank_balances", error=f"{type(e).__name__}: {str(e)[:300]}")
        eq = 0.0
        for k in range(60):  # wait up to ~10 minutes for the subaccount's USDC (net collateral)
            try:
                sub = await indexer.account.get_subaccount(address, 0)
                eq = float(((sub or {}).get("subaccount") or {}).get("equity") or 0)
            except Exception:  # noqa: BLE001
                eq = 0.0
            if eq >= 1_000:
                time.sleep(20)
                try:
                    sub = await indexer.account.get_subaccount(address, 0)
                    eq = float(((sub or {}).get("subaccount") or {}).get("equity") or 0)
                except Exception:  # noqa: BLE001
                    pass
                break
            time.sleep(10)
        note(step="funded", equity=eq, waited_s=10 * k)
        wallet = await Wallet.from_mnemonic(node, mn, address)
        mk = (await indexer.markets.get_perpetual_markets()).get("markets", {})
        names = [k for k, v in mk.items() if v.get("status") == "ACTIVE"][:200]
        note(step="markets", active=len(names))

        async def place(flag, n):
            ok, err, ids = 0, None, []
            height = await node.latest_block_height()
            for i in range(n):
                tk = names[i % len(names)]
                m = Market(mk[tk])
                px = float(mk[tk]["oraclePrice"]) * 0.5
                step = float(mk[tk]["stepSize"])
                size = max(step, round(12 / px / step) * step)
                oid = m.order_id(address, 0, random.randint(0, MAX_CLIENT_ID), flag)
                kw = dict(good_til_block=height + 18) if flag == OrderFlags.SHORT_TERM else dict(good_til_block_time=int(time.time()) + 3600)
                try:
                    order = m.order(oid, OrderType.LIMIT, Order.Side.SIDE_BUY, size=size, price=px,
                                    time_in_force=Order.TimeInForce.TIME_IN_FORCE_POST_ONLY, reduce_only=False, **kw)
                    tx = await node.place_order(wallet, order)
                    if flag != OrderFlags.SHORT_TERM:
                        wallet.sequence += 1
                    code = getattr(getattr(tx, "tx_response", None), "code", 0)
                    if code:
                        err = f"code {code}: {str(getattr(tx.tx_response, 'raw_log', ''))[:300]}"
                        break
                    ok += 1
                    ids.append((oid, kw))
                except Exception as e:  # noqa: BLE001
                    err = f"{type(e).__name__}: {str(e)[:300]}"
                    break
            return ok, err, ids

        ok, err, ids = await place(OrderFlags.LONG_TERM, max_orders)
        note(step="stateful", accepted=ok, first_refusal=err)
        cancelled = 0
        for oid, kw in ids:
            try:
                await node.cancel_order(wallet, oid, good_til_block_time=kw.get("good_til_block_time"))
                wallet.sequence += 1
                cancelled += 1
            except Exception:  # noqa: BLE001
                pass
        note(step="cancel_stateful", cancelled=cancelled)
        ok2, err2, _ = await place(OrderFlags.SHORT_TERM, max_orders)
        note(step="short_term", accepted=ok2, first_refusal=err2)
    except Exception as e:  # noqa: BLE001
        note(step="error", error=f"{type(e).__name__}: {e}", trace=traceback.format_exc()[-1500:])
    rep["finished"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    with open(out_path, "w") as fh:
        json.dump(rep, fh, indent=1, default=str)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/public/dydx_testnet_check.json")
    asyncio.run(run(ap.parse_args().out))
