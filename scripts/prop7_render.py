"""#861 Stage 0: render official rule pages of five unchecked futures prop firms (Purdia, The5ers Futures, Hola Prime
Futures, Phidias, NexGen). Breadth-first within each firm's own domains, rule-related links only; keeps text, and raw HTML
for pages whose text is short (script-loaded content). Public pages only, no login.

    uv run --with playwright python scripts/prop7_render.py
"""
from __future__ import annotations

import gzip
import json
import re
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parent.parent / "data" / "public" / "prop7_render.json.gz"
FIRMS = {
    "purdia": (["https://purdiacapital.com/", "https://purdia.com/", "https://help.purdiacapital.com/",
                "https://purdiacapital.com/faq", "https://purdiacapital.com/rules"], ("purdia",)),
    "the5ers": (["https://the5ers.com/futures/", "https://the5ers.com/futures-faqs/",
                 "https://the5ers.com/futures-faqs/futures-trading-commissions-contracts-2026/",
                 "https://the5ers.com/restricted-countries/"], ("the5ers",)),
    "holaprime": (["https://holaprime.com/futures/", "https://holaprime.com/futures/faq/",
                   "https://holaprime.com/futures/prohibited-trading-practices/",
                   "https://holaprime.com/futures/faq/trading-platforms/commission-fee-structure/"], ("holaprime",)),
    "phidias": (["https://phidiaspropfirm.com/", "https://phidiaspropfirm.com/faq", "https://help.phidiaspropfirm.com/"],
                ("phidias",)),
    "nexgen": (["https://nexgenprotraderfunding.com/", "https://www.nexgenprotraderfunding.com/",
                "https://nexgenprotrader.com/"], ("nexgen",)),
    "savius": (["https://savius.com/", "https://www.savius.com/", "https://saviusfunding.com/", "https://help.savius.com/"],
               ("savius",)),
    "swissfirmup": (["https://swissfirmup.com/", "https://www.swissfirmup.com/", "https://help.swissfirmup.com/"],
                    ("swissfirmup", "firmup")),
    "leeloo": (["https://leelootrading.com/", "https://www.leelootrading.com/", "https://help.leelootrading.com/"],
               ("leeloo",)),
    "apex": (["https://apextraderfunding.com/", "https://support.apextraderfunding.com/hc/en-us",
              "https://apextraderfunding.com/rules", "https://support.apextraderfunding.com/"], ("apextraderfunding",)),
    "ftmo": (["https://ftmo.com/en/faq/", "https://ftmo.com/en/trading-objectives/", "https://ftmo.com/en/terms-and-conditions/"],
             ("ftmo.com",)),
    "alphacapital": (["https://alphacapitalgroup.uk/", "https://alphacapitalgroup.uk/faq/", "https://help.alphacapitalgroup.uk/"],
                     ("alphacapitalgroup",)),
    "audacity": (["https://audacitycapital.co.uk/", "https://audacitycapital.co.uk/faq/", "https://audacity.capital/"],
                 ("audacitycapital", "audacity.capital")),
    "goattrader": (["https://www.goatfundedtrader.com/", "https://help.goatfundedtrader.com/", "https://www.goatfundedtrader.com/faq"],
                   ("goatfundedtrader",)),
    "fundednext": (["https://fundednext.com/", "https://help.fundednext.com/", "https://fundednext.com/faq"], ("fundednext.com",)),
    "the5erscfd": (["https://the5ers.com/", "https://the5ers.com/faqs/", "https://help.the5ers.com/"], ("the5ers.com",)),
    "fundingpips": (["https://fundingpips.com/", "https://help.fundingpips.com/", "https://fundingpips.com/faq"], ("fundingpips",)),
    "e8markets": (["https://e8markets.com/", "https://help.e8markets.com/", "https://e8markets.com/faq"], ("e8markets",)),
    "brightfunded": (["https://brightfunded.com/", "https://help.brightfunded.com/", "https://brightfunded.com/faq"],
                     ("brightfunded",)),
    # #878 (2026-12-08): firms never checked, plus corrected domains for two unresolved ones
    "ticktick": (["https://tickticktrader.com/", "https://tickticktrader.com/terms-conditions", "https://help.tickticktrader.com/",
                  "https://tickticktrader.com/faq"], ("tickticktrader",)),
    "oneup": (["https://oneuptrader.com/", "https://www.oneuptrader.com/", "https://help.oneuptrader.com/",
               "https://oneuptrader.com/faq"], ("oneuptrader",)),
    "uprofit": (["https://uprofit.com/", "https://www.uprofit.com/", "https://help.uprofit.com/", "https://uprofit.com/faq"],
                ("uprofit",)),
    "tradersyard": (["https://tradersyard.com/", "https://www.tradersyard.com/", "https://help.tradersyard.com/",
                     "https://tradersyard.com/futures"], ("tradersyard",)),
    "earn2trade": (["https://www.earn2trade.com/", "https://earn2trade.com/faq", "https://help.earn2trade.com/"],
                   ("earn2trade",)),
    "aquafutures": (["https://aquafutures.io/", "https://www.aquafutures.io/",
                     "https://intercom.help/aquafutures-help-center/en/"], ("aquafutures", "intercom.help")),
    "saviusllc": (["https://www.saviusllc.com/", "https://saviusllc.com/"], ("saviusllc",)),
    "tradovateprop": (["https://prop.tradovate.com/find-a-prop-firm"], ("prop.tradovate.com",)),
    # #878 addendum A: firms new to the repo from the Tradovate Prop directory
    "emergeprofit": (["https://emergeprofit.com/", "https://help.emergeprofit.com/", "https://emergeprofit.com/faq"],
                     ("emergeprofit",)),
    "lifeup": (["https://www.lifeuptrading.com/en-us", "https://help.lifeuptrading.com/", "https://www.lifeuptrading.com/faq"],
               ("lifeuptrading",)),
    "tx3": (["https://www.tx3futures.com/", "https://help.tx3futures.com/", "https://www.tx3futures.com/faq"], ("tx3futures",)),
    # #882 (2026-12-08): Earn2Trade Access price/target and the prohibited-conduct article (help-centre collections)
    "e2taccess": (["https://help.earn2trade.com/en/collections/19822082-earn2trade-access",
                   "https://help.earn2trade.com/en/collections/4640989-trading-rules",
                   "https://help.earn2trade.com/en/collections/15877353-start-here-programs",
                   "https://www.earn2trade.com/access", "https://www.earn2trade.com/pricing",
                   "https://help.earn2trade.com/en/"], ("help.earn2trade.com", "www.earn2trade.com")),
    # PROPSEARCH8 (2026-12-08): firms new to the repo from Jx's outside list, plus Bulenox/BluSky bot re-check
    "taurus": (["https://taurusarena.com/", "https://taurusarena.com/plans", "https://taurusarena.com/faq",
                "https://help.taurusarena.com/"], ("taurusarena",)),
    "phoenix": (["https://phoenixtraderfunding.com/", "https://www.phoenixtraderfunding.com/",
                 "https://phoenixtraderfunding.com/faq"], ("phoenixtraderfunding",)),
    "hyperticks": (["https://hyperticks.com/", "https://www.hyperticks.com/", "https://intercom.help/HyperTicks/en/"],
                   ("hyperticks", "intercom.help")),
    "futureify": (["https://futureify.com/", "https://www.futureify.com/", "https://help.futureify.com/"], ("futureify",)),
    "propshop": (["https://propshoptrader.com/", "https://www.propshoptrader.com/", "https://help.propshoptrader.com/"],
                 ("propshoptrader",)),
    "nextprop": (["https://nextproptrader.com/", "https://www.nextproptrader.com/", "https://nextproptrader.com/faq"],
                 ("nextproptrader",)),
    "halcyon": (["https://halcyontraderfunding.com/", "https://www.halcyontraderfunding.com/",
                 "https://halcyontraderfunding.com/faq"], ("halcyontraderfunding",)),
    "bulenox": (["https://bulenox.com/", "https://bulenox.com/help/", "https://bulenox.com/faq"], ("bulenox",)),
    "blusky": (["https://bluskytrading.com/", "https://www.bluskytrading.com/", "https://help.bluskytrading.com/"],
               ("bluskytrading",)),
    # PROPSEARCH8 pass 2: FAQ answers hidden in accordions (raw HTML kept for every page of these keys)
    "phoenixfaq": ([f"https://phoenixtraderfunding.com/faq/detail/{c}/{i}" for c, ids in {
        1: (32, 33, 34, 35, 36, 38, 39, 67, 75, 84, 125, 127), 2: (48, 49, 50, 51, 57, 63, 68, 82, 83, 91, 96, 98, 99, 113,
        122, 123, 128, 133, 134), 3: (52, 53, 54, 64, 65, 85, 86), 5: (66, 94, 97, 114, 126)}.items() for i in ids],
        ("phoenixtraderfunding",)),
    "bulenoxfaq": (["https://bulenox.com/faq", "https://bulenox.com/help-center", "https://bulenox.com/legal/Terms_of_Use.pdf"],
                   ("bulenox",)),
    "propshopfaq": (["https://propshoptrader.com/help?market=Futures", "https://propshoptrader.com/legal",
                     "https://propshoptrader.com/platforms"], ("propshoptrader",)),
    "bluskyfaq": (["https://help.blusky.pro/en/", "https://bluskytrading.com/faq", "https://bluskytrading.com/rules"],
                  ("blusky",)),
    # PROPSEARCH8 pass 3: Bulenox help-centre sections, PropShop answers (click-to-expand), BluSky conduct articles
    "bulenoxhelp": ([f"https://bulenox.com/help-center/{x}" for x in ("qualification-account", "fast-track-account",
                     "momentum-account", "master-account", "funded-account", "connection", "payment", "warning",
                     "general")], ("bulenox",)),
    "propshopexp": (["https://propshoptrader.com/help?market=Futures", "https://propshoptrader.com/help"], ("propshoptrader",)),
    "bluskyrules": (["https://help.blusky.pro/en/articles/12069208-ethical-trading-conduct-policy-blusky-trading-company",
                     "https://help.blusky.pro/en/articles/12433943-multiple-accounts-copy-trading",
                     "https://help.blusky.pro/en/articles/12109372-blusky-risk-team-reviews"], ("blusky.pro",)),
    # PROPSEARCH8 pass 4: Bulenox help-centre sections (real slugs) and the help-centre bundle holding all section text
    "bulenoxhelp2": (["https://bulenox.com/assets/HelpCenter-DfNfbMzs.js"] + [f"https://bulenox.com/help-center/{x}" for x in
                     ("qualification", "fast-track", "momentum", "master", "funded", "subscription")], ("bulenox.com/help",)),
    "bulenoxexp": ([f"https://bulenox.com/help-center/{x}" for x in ("qualification", "momentum", "master", "fast-track", "funded")],
                   ("bulenox.com/help",)),
    "propshopexp2": (["https://propshoptrader.com/help?market=Futures"], ("propshoptrader.com/help",)),
    "propshopjs": (["https://propshoptrader.com/assets/help-CPObCmij.js", "https://propshoptrader.com/assets/blocks-BEC53CMQ.js"],
                   ("propshoptrader.com/help",)),
    # PROPSEARCH9 (2026-12-09): directory pages, to find futures firms not yet in the repo (names only; rules are read
    # from each firm's own pages afterwards)
    "dirfpf": (["https://fundedprogramfinder.com/futures-prop-firms-list/"], ("fundedprogramfinder.com/futures",)),
    "dirpfc": (["https://propfirm.compare/new-prop-firms", "https://propfirm.compare/futures"], ("propfirm.compare/new",)),
    "dirwhich": (["https://whichprop.co/"], ("whichprop.co/firm",)),
    "dirtrack": (["https://track360.io/blog/prop-trading-firms-directory-2026"], ("track360.io/blog/prop-trading-firms-dir",)),
    "dirdamn": (["https://damnpropfirms.com/futures-prop-firms/"], ("damnpropfirms.com/futures",)),
    "dirmemo": (["https://prop-memo.com/en/articles/futures-prop-firms-ea-allowed-2026"], ("prop-memo.com/en/articles/futures",)),
    "diralgo": (["https://algoproven.com/best-prop-firms-for-algo-trading"], ("algoproven.com/best",)),
    "dirpfm": (["https://propfirmmatch.com/futures"], ("propfirmmatch.com/futures",)),
    # PROPSEARCH9 Stage 0 (2026-12-09): re-opened firms and futures firms new to the repo (domain guesses + directory
    # pages that link the official site)
    "tradeday": (['https://www.tradeday.com/', 'https://www.tradeday.com/faq', 'https://www.tradeday.com/rules', 'https://help.tradeday.com/', 'https://www.tradeday.com/evaluations'], ('tradeday',)),
    "ftmofut": (['https://ftmo.com/en/futures/', 'https://ftmo.com/en/futures/faq/', 'https://ftmo.com/en/futures/faq/ftr-which-instruments-can-i-trade-and-what-strategies-am-i-allowed-to-use/'], ('ftmo.com/en/futures',)),
    "etf": (['https://elitetraderfunding.com/', 'https://help.elitetraderfunding.com/', 'https://elitetraderfunding.com/faq'], ('elitetraderfunding',)),
    "legends2": (['https://legendstrading.com/', 'https://www.legendstrading.com/', 'https://help.legendstrading.com/', 'https://legendstrading.com/faq'], ('legendstrading',)),
    "funderpro": (['https://funderpro.com/futures/', 'https://funderpro.com/', 'https://traderssecondbrain.com/prop-firm/funderpro-futures'], ('funderpro',)),
    "ment": (['https://mentfunding.com/', 'https://www.mentfunding.com/', 'https://propfirmmatch.com/futures/prop-firms/ment-funding'], ('mentfunding', 'ment-funding')),
    "fundrr": (['https://tradefundrr.com/', 'https://www.tradefundrr.com/', 'https://propfirmmap.com/blog/tradefundrr-review'], ('tradefundrr',)),
    "4prop": (['https://4proptrader.com/', 'https://www.4proptrader.com/'], ('4proptrader',)),
    "precision": (['https://precisionfunding.com/', 'https://www.precisionfunding.io/', 'https://precisionfundingfutures.com/'], ('precisionfunding',)),
    "humble": (['https://humblefutures.com/', 'https://www.humblefutures.com/'], ('humblefutures',)),
    "tenacity": (['https://nexusfi.com/d/prop-firms/tenacity-trading/', 'https://tenacitytrading.com/', 'https://www.tenacitytrading.io/'], ('tenacity',)),
    "midgard": (['https://thegodfunded.com/en/firms/midgardtrading/', 'https://midgardtrading.com/', 'https://www.midgardtrading.com/'], ('midgard',)),
    "alphafunded": (['https://alphafunded.com/', 'https://www.alphafunded.io/', 'https://alphafunded.co/'], ('alphafunded',)),
    "boxcar": (['https://thegodfunded.com/en/firms/boxcartrading/', 'https://boxcartrading.com/', 'https://www.boxcartrading.com/'], ('boxcar',)),
    "elevate": (['https://fundedbyelevate.com/', 'https://elevatexfutures.com/', 'https://www.elevatex.com/'], ('elevate',)),
    "livox": (['https://livoxcapital.com/', 'https://www.livoxcapital.com/'], ('livox',)),
    "wildfunded": (['https://wildfunded.com/', 'https://www.wildfunded.com/'], ('wildfunded',)),
    "dayone": (['https://dayonefunded.com/', 'https://www.dayonefunded.com/'], ('dayonefunded',)),
    "lmi": (['https://lmitrade.com/', 'https://www.lmitrade.com/', 'https://libertymarketinvestment.com/'], ('lmitrade', 'libertymarket')),
}
RAW_ALWAYS = {"phoenixfaq", "bulenoxfaq", "propshopfaq", "bluskyfaq", "bulenoxhelp", "propshopexp", "bluskyrules",
              "bulenoxhelp2", "propshopjs"}
#: Keys whose pages hide answers behind click-to-expand items: every collapsed item is opened before the text is read.
EXPAND = {"bulenoxhelp", "propshopexp", "bulenoxexp", "propshopexp2"}
KW = re.compile(r"faq|rule|term|polic|prohib|automat|bot|algo|copy|countr|restrict|plan|pricing|challenge|evaluat|funded|"
                r"payout|drawdown|news|consisten|platform|ninja|tradovate|rithmic|commission|fee|ip|vps|account|article|"
                r"collection|help|support|futures|legal|scaling|contract|inactiv", re.IGNORECASE)
PER_FIRM = 45
WAIT = "networkidle"  # set to "domcontentloaded" by 'wait:dom' in the request file (sites that never go idle)
PAUSE = 0.0           # seconds between pages, set by 'pause:N' (sites that rate-limit)


def grab(browser, url, raw=False, expand=False):
    page = browser.new_page(user_agent="Mozilla/5.0 (research script; public pages only)")
    try:
        r = page.goto(url, wait_until=WAIT, timeout=60000)
        page.wait_for_timeout(4000 if WAIT != "networkidle" else 1500)
        extra = []
        if expand:
            # Accordions that keep one item open: read the page after every click and keep each new line once.
            seen_lines = set(page.inner_text("body").splitlines())
            for el in page.query_selector_all('[aria-expanded="false"], details:not([open]) > summary')[:200]:
                try:
                    el.click(timeout=1500)
                    page.wait_for_timeout(400)
                except Exception:  # noqa: BLE001, S112
                    continue
                for line in page.inner_text("body").splitlines():
                    if line.strip() and line not in seen_lines:
                        seen_lines.add(line)
                        extra.append(line)
        txt = (page.inner_text("body") + ("\n\n[EXPANDED]\n" + "\n".join(extra) if extra else ""))[:200000]
        links = page.eval_on_selector_all("a[href]", "els => els.map(e => e.href)")
        d = {"status": r.status if r else None, "text": txt, "links": sorted(set(links))[:500]}
        if raw or len(txt) < 1500:
            d["raw"] = page.content()[:1500000]
        return d
    except Exception as exc:  # noqa: BLE001
        return {"status": f"error: {exc.__class__.__name__}: {str(exc)[:200]}", "text": "", "links": []}
    finally:
        page.close()


def main() -> int:
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        req = (Path(__file__).resolve().parent.parent / ".github" / "prop7_render_request.txt").read_text()
        only = [f for f in FIRMS if f"firm:{f}" in req.split()]
        global WAIT, PAUSE
        if "wait:dom" in req:
            WAIT = "domcontentloaded"
        m = re.search(r"pause:(\d+)", req)
        PAUSE = float(m.group(1)) if m else 0.0
        for firm, (seeds, doms) in FIRMS.items():
            if only and firm not in only:
                continue
            queue, seen, n = list(seeds), set(), 0
            cap = max(PER_FIRM, len(seeds))
            while queue and n < cap:
                u = queue.pop(0).split("#")[0]
                if u in seen:
                    continue
                seen.add(u)
                d = grab(b, u, firm in RAW_ALWAYS, firm in EXPAND)
                if PAUSE:
                    import time
                    time.sleep(PAUSE)
                out[u] = {**d, "firm": firm}
                n += 1
                print(f"{firm} {u}: {d['status']}, text {len(d['text'])}", flush=True)
                for l in d["links"]:
                    host = urlparse(l).netloc.lower()
                    if any(x in host for x in doms) and KW.search(urlparse(l).path) and l.split("#")[0] not in seen:
                        queue.append(l)
        b.close()
    path = OUT.with_name(f"prop7_render_{'_'.join(only)}.json.gz") if only else OUT
    path.write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"wrote {path.name}: {len(out)} pages")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
