"""Weekly warning: did a firm in our tables change what its pages say about Malaysia or about payout methods?
Reads the radar's saved pages plus a few live ones, compares with data/radar/country_watch.json, prints the changes, saves the new state.
uv run python -m scripts.country_watch"""
import glob
import html
import json
import os
import re
import urllib.request

STATE = "data/radar/country_watch.json"
FIRMS = "audacity brightfunded cfd_finotive own_finotive cfd_wsfunded ftmo fxify lucid own_blueberry own_ttp ttp_ tradingpit topstep".split()
LIVE = {
    "live AIFO who can join": "https://aifo.com/faq/who-can-join-aifo/",
    "live AIFO what is restricted": "https://aifo.com/faq/what-trading-is-restricted-at-aifo/",
    "live Topstep eligibility": "https://help.topstep.com/en/articles/8284116-am-i-eligible-to-trade-with-topstep",
    "live Lucid restricted countries": "https://support.lucidtrading.com/en/articles/11404636-restricted-countries",
    "live Lucid payout methods": "https://support.lucidtrading.com/en/articles/12890325-payout-methods",
}
PAY = "crypto usdt usdc rise riseworks workmarket paypal wise skrill hyperwallet echlon plaid".split() + ["bank transfer"]


def text(raw):
    raw = re.sub(r"<(script|style|svg).*?</\1>", " ", raw, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))


def facts(t):
    low = t.lower()
    pay = [w for w in PAY if re.search(r"\b" + w + r"\b", low)] if re.search(r"payout method|withdrawal method|payment method|how (do|can) i (withdraw|get paid)", low) else []
    return {"malaysia": "malaysia" in low, "limits": bool(re.search(r"restricted countr|ineligible|challenges only|not available in|prohibited jurisdiction", low)), "pay": pay}


def changes(old, new):
    """pages new to the crawl count only if they name Malaysia; pages that vanished are not a change"""
    out = []
    for k, n in new.items():
        o = old.get(k)
        if o is None:
            if n["malaysia"]:
                out.append(f"NEW PAGE names Malaysia: {k}")
            continue
        if n["malaysia"] != o["malaysia"]:
            out.append(f"MALAYSIA {'now named' if n['malaysia'] else 'no longer named'}: {k}")
        if n["pay"] != o["pay"] and o["pay"] and n["pay"]:
            out.append(f"PAYOUT METHODS {k}: gone {sorted(set(o['pay']) - set(n['pay']))}, new {sorted(set(n['pay']) - set(o['pay']))}")
    return out


def main():
    old = json.load(open(STATE)) if os.path.exists(STATE) else {}
    new, failed = {}, []
    for f in sorted(glob.glob("data/radar/snapshots/*.txt")):
        n = os.path.basename(f)
        if n.startswith(tuple(FIRMS)):
            new[n] = facts(text(open(f, errors="replace").read()))
    for k, u in LIVE.items():
        try:
            q = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            t = text(urllib.request.urlopen(q, timeout=25).read().decode("utf-8", "replace"))
            if len(t) < 500:
                raise ValueError("page almost empty")
            new[k] = facts(t)
        except Exception as e:
            failed.append(f"{k}: {str(e)[:80]}")
    c = changes(old, new) if old else []
    print(f"{len(new)} pages checked, {len(failed)} live pages not readable")
    print("\n".join(failed + (c or ["first run: state saved" if not old else "no change"])))
    json.dump({**old, **new}, open(STATE, "w"), indent=0, sort_keys=True)


if __name__ == "__main__":
    main()
