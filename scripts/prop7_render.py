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
    # LUCIDLIKE2 (2026-12-09): breach-basis tables (which firms judge the loss limit on closing balance only) and new names
    "dirbreach": (["https://cryptoslate.com/prop-firms/futures-trading/", "https://w1337-cyber.github.io/aurafy-growth-assets/prop-firms/",
                   "https://thepropfirmguide.com/prop-firm-rules-comparison/", "https://thepropfirmguide.com/prop-firm-drawdown-types/",
                   "https://damnpropfirms.com/trading-guides/prop-firm-drawdown-policies-compared/",
                   "https://damnpropfirms.com/trading-guides/drawdown-rules-futures-prop-firms/",
                   "https://tradersunion.com/ratings/prop/common/with-balance-based-drawdown/",
                   "https://prop.tradovate.com/find-a-prop-firm", "https://pipback.com/firms/features/eod-drawdown"],
                  ("cryptoslate.com/prop-firms", "aurafy-growth-assets/prop-firms", "thepropfirmguide.com/prop-firm-",
                   "damnpropfirms.com/trading-guides/drawdown", "prop.tradovate.com/find", "pipback.com/firms/")),
    "atlasfut": (["https://atlasfunded.com/futures", "https://atlasfunded.com/futures?model=ftdirect",
                  "https://www.atlasfunded.com/trading-rules", "https://help.atlasfunded.com/", "https://atlasfunded.com/faq"],
                 ("atlasfunded",)),
    "topone2": (["https://www.toponefutures.com/", "https://toponefutures.com/faq", "https://help.toponefutures.com/",
                 "https://help.toponefutures.com/en/", "https://toponefutures.com/rules"], ("toponefutures",)),
    "imperial": (["https://imperialtraderfunding.com/", "https://www.imperialtraderfunding.com/",
                  "https://imperialtraderfunding.com/faq", "https://help.imperialtraderfunding.com/"], ("imperialtraderfunding",)),
    "imperial2": (["https://imperialtraderfunding.zendesk.com/hc/en-us",
                   "https://imperialtraderfunding.zendesk.com/hc/en-us/articles/39389975794075-What-are-the-rules-per-account-type",
                   "https://imperialtraderfunding.zendesk.com/hc/en-us/articles/39477980880283-Rules-For-Instant-Funding"],
                  ("imperialtraderfunding.zendesk.com/hc/en-us",)),
    "ty2": (["https://help.tradersyard.com/en/articles/18852724-futures-eod-trailing-maximum-drawdown", "https://help.tradersyard.com/en/articles/18852730-futures-trading-rules-prohibited-practices", "https://help.tradersyard.com/en/articles/18852734-futures-commissions-fees-trading-costs", "https://help.tradersyard.com/en/articles/18852735-futures-funded-account-reward-eligibility", "https://help.tradersyard.com/en/articles/18852736-futures-payout-withdrawal-reward-split", "https://help.tradersyard.com/en/articles/18852739-futures-reward-caps", "https://help.tradersyard.com/en/articles/18852740-reward-frequency-review-cooldown", "https://help.tradersyard.com/en/articles/18852784-futures-faqs", "https://help.tradersyard.com/en/articles/18852770-live-account-rules-rewards", "https://help.tradersyard.com/en/articles/16188350-accounts-plans-platform", "https://help.tradersyard.com/en/articles/16188437-trading-rules-risk-management", "https://help.tradersyard.com/en/articles/16414108-country-restrictions-for-tradersyard-challenges"], ("help.tradersyard.com/en/articles/1885",)),
    "the5ers2": (["https://the5ers.com/futures-faqs/", "https://the5ers.com/futures-faqs/?cat=day-trading",
                  "https://the5ers.com/futures-faqs/?cat=faqs"], ("the5ers.com/futures-faqs/",)),
    "ttp2": (["https://thetradingpit.com/futures", "https://support.thetradingpit.com/en/", "https://support.thetradingpit.com/en/articles/836071", "https://support.thetradingpit.com/en/articles/836068", "https://support.thetradingpit.com/en/articles/836079", "https://support.thetradingpit.com/en/articles/836080", "https://support.thetradingpit.com/en/articles/835070", "https://thetradingpit.com/terms-and-conditions", "https://thetradingpit.com/restricted-countries"], ("support.thetradingpit.com/en/articles", "support.thetradingpit.com/en/collections")),
    "ttp3": (["https://support.thetradingpit.com/en/collections/1461315-getting-started", "https://support.thetradingpit.com/en/collections/1461320-policy", "https://support.thetradingpit.com/en/collections/1461317-futures", "https://support.thetradingpit.com/en/collections/1464262-futures-prime", "https://support.thetradingpit.com/en/articles/857316-futures-instant-rules", "https://support.thetradingpit.com/en/articles/835071-gambling-policy"], ("support.thetradingpit.com/en/articles",)),
    "hydrafut": (["https://hydrafunding.io/", "https://www.hydrafunding.io/futures", "https://help.hydrafunding.io/",
                  "https://hydrafunding.io/faq"], ("hydrafunding",)),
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
    # PROPSEARCH9 pass 2 (2026-12-09): TradeDay articles + EOD pricing toggle, Elevate X / Day One FAQ accordions,
    # ETF copier/algo and country articles, FTMO Futures rules and FAQ
    "tradeday2": (['https://tradeday.freshdesk.com/en/support/solutions/articles/103000085101-automated-algo-and-bot-trading', 'https://tradeday.freshdesk.com/en/support/solutions/articles/103000354796-multiple-accounts', 'https://tradeday.freshdesk.com/en/support/solutions/articles/103000123294-prohibited-countries', 'https://tradeday.freshdesk.com/en/support/solutions/articles/103000335937-quick-pay-funded-sim-payout-policy', 'https://tradeday.freshdesk.com/en/support/solutions/articles/103000353468-quick-pay-funded-sim-path-to-live-trading', 'https://tradeday.freshdesk.com/en/support/solutions/articles/103000008849-what-is-the-consistency-objective-', 'https://tradeday.freshdesk.com/en/support/solutions/articles/103000008894-are-there-any-fees-when-i-am-funded-', 'https://tradeday.freshdesk.com/en/support/solutions/articles/103000008899-are-there-any-inactivity-fees-or-minimum-trading-requirements-', 'https://tradeday.freshdesk.com/en/support/solutions/articles/103000121031-prohibited-trade-practices', 'https://tradeday.freshdesk.com/en/support/solutions/articles/103000262630-how-do-i-request-a-payout-withdrawal-and-how-long-does-it-take-', 'https://tradeday.freshdesk.com/en/support/solutions/articles/103000008833-can-i-have-multiple-accounts-can-i-use-copy-trader-'], ("tradeday.freshdesk.com/en/support/solutions/articles",)),
    "tradedayeod": (["https://members.tradeday.com/membership-plans-pricing", "https://www.tradeday.com/"], ("tradeday.com/x",)),
    "elevate2": (["https://elevatexfutures.com/faq", "https://elevatexfutures.com/"], ("elevatexfutures.com/x",)),
    "dayone2": (["https://www.dayonefunded.com/faq/trading-rules", "https://www.dayonefunded.com/faq/general",
                 "https://www.dayonefunded.com/faq/funded-accounts", "https://www.dayonefunded.com/faq/express-account",
                 "https://www.dayonefunded.com/faq/growth-account", "https://www.dayonefunded.com/futures/express",
                 "https://www.dayonefunded.com/futures/growth", "https://www.dayonefunded.com/futures"], ("dayonefunded.com/x",)),
    "etf2": (["https://elitetraderfunding.app/help/trade-copier-disclaimer", "https://elitetraderfunding.app/trade-copier-disclaimer",
              "https://elitetraderfunding.app/help/countries-restricted-and-supported", "https://elitetraderfunding.app/help"],
             ("elitetraderfunding.app/help",)),
    "ftmofut2": (['https://ftmo.com/en/futures/trading-objectives-and-rules/', 'https://ftmo.com/en/futures/forbidden-trading-practices/', 'https://ftmo.com/en/futures/comparison-table/', 'https://ftmo.com/en/futures/how-it-works/', 'https://ftmo.com/en/futures/faq/ftr-what-are-the-trading-objectives/', 'https://ftmo.com/en/futures/faq/ftr-how-does-your-consistency-rule-work/', 'https://ftmo.com/en/futures/faq/ftr-how-many-accounts-can-i-have/', 'https://ftmo.com/en/futures/faq/ftr-can-i-trade-news/', 'https://ftmo.com/en/futures/faq/ftr-how-do-ftmo-futures-commissions-work/', 'https://ftmo.com/en/futures/faq/ftr-what-are-the-account-specifications/', 'https://ftmo.com/en/futures/faq/how-do-the-growth-and-pro-products-differ/', 'https://ftmo.com/en/futures/faq/how-does-the-payment-for-the-evaluation-work-is-it-one-time-fee-or-a-subscription/', 'https://ftmo.com/en/futures/faq/who-can-join-ftmo-futures/', 'https://ftmo.com/en/futures/faq/what-is-the-maximum-number-of-contracts-i-can-trade/', 'https://ftmo.com/en/futures/faq/how-do-i-withdraw-my-payout-from-a-sim-funded-account/', 'https://ftmo.com/en/futures/faq/how-does-the-transfer-to-a-live-funded-account-work/', 'https://ftmo.com/en/futures/faq/who-is-eligible-for-a-live-funded-account/', 'https://ftmo.com/en/futures/faq/ftr-which-platforms-can-i-use-for-trading/', 'https://ftmo.com/en/futures/faq/ftr-can-i-travel-or-use-vpn-vps/', 'https://ftmo.com/en/futures/faq/i-have-successfully-passed-the-evaluation-what-to-do-now/', 'https://futures.ftmo.com/en/configure-account/'], ("ftmo.com/en/futures/faq",)),
    # PROPSEARCH9 pass 3 (2026-12-09): small CME futures firms whose rules were not on the first pages
    "livox2": (["https://livoxcapital.com/faqs/", "https://livoxcapital.com/cuentas/", "https://livoxcapital.com/evaluaciones/",
                "https://livoxcapital.com/pase-directo/", "https://livoxcapital.com/plataformas/", "https://livoxcapital.com/ayuda/",
                "https://livoxcapital.com/en/", "https://livoxcapital.com/terminos-y-condiciones/"], ("livoxcapital.com",)),
    "wild2": (["https://wildfunded.com/challenges", "https://wildfunded.com/faq", "https://wildfunded.com/rules",
               "https://wildfunded.com/en/faq", "https://help.wildfunded.com/", "https://wildfunded.com/terms",
               "https://wildfunded.com/terms-and-conditions", "https://wildfunded.com/en/challenges"], ("wildfunded.com",)),
    "tenacity2": (["https://tenacitytrading.co/", "https://tenacity.trading/", "https://www.tenacitytradingfirm.com/",
                   "https://tenacitytrading.net/", "https://tenacityfunding.com/", "https://www.tenacitytrading.com/"],
                  ("tenacity",)),
    # PROPSEARCH10 (2026-12-15): re-check Malaysia lists of firms killed for Malaysia (lists change), bot policies said to
    # have changed (MFFU July 2025, Apex March 2026), and directory pages for firms not yet in the repo (names only)
    "ps10fnf": (["https://helpfutures.fundednext.com/en/articles/17228971-are-any-countries-restricted-on-fundednext-futures",
                 "https://helpfutures.fundednext.com/en/articles/14274473-are-any-countries-restricted-on-fundednext-futures",
                 "https://helpfutures.fundednext.com/en/"], ("helpfutures.fundednext.com",)),
    "ps10mffu": (["https://help.myfundedfutures.com/en/articles/8229993-restricted-countries-policy",
                  "https://help.myfundedfutures.com/en/"], ("help.myfundedfutures.com",)),
    "ps10tradeify": (["https://help.tradeify.co/en/", "https://tradeify.co/faq", "https://tradeify.co/terms-of-service"],
                     ("tradeify.co",)),
    "ps10alpha": (["https://help.alpha-futures.com/en/articles/9523389-countries-with-limitations",
                   "https://help.alpha-futures.com/en/"], ("help.alpha-futures.com",)),
    "ps10goat": (["https://help.goatfundedfutures.com/en/articles/14094470-which-countries-are-restricted",
                  "https://help.goatfundedfutures.com/en/"], ("help.goatfundedfutures.com",)),
    "ps10apex": (["https://support.apextraderfunding.com/hc/en-us", "https://apextraderfunding.com/"],
                 ("apextraderfunding.com",)),
    "ps10dir": (["https://damnpropfirms.com/best-prop-firms-for-algo-trading/",
                 "https://tradersforge.net/prop-firms/best-for-ninjatrader",
                 "https://propfirmsradar.com/prop-firms-for-ninjatrader",
                 "https://tradetanto.com/learn/futures-prop-firm-comparison",
                 "https://algopropfirms.pages.dev/", "https://finseeds.com/firms/prop-firms-with-ninjatrader/",
                 "https://fundedprogramfinder.com/futures-prop-firms/"], ("algopropfirms.pages.dev",)),
    # PROPSEARCH10 pass 2: FTMO Futures breach basis (balance vs equity) and 10FOUR (Hong Kong, 2026) help centre
    "ps10ftmo": (["https://ftmo.com/en/futures/faq/ftr-what-is-the-difference-between-balance-and-equity/",
                  "https://ftmo.com/en/faq/futures/ftr-what-is-the-difference-between-balance-and-equity/",
                  "https://ftmo.com/en/futures/trading-objectives-and-rules/",
                  "https://ftmo.com/en/futures/faq/ftr-what-are-the-trading-objectives/"], ("ftmo.com/en/futures/faq/ftr-w",)),
    "ps10tenfour": (["https://intercom.help/10-four-7b8055c6eaf7/en/",
                     "https://intercom.help/10-four-7b8055c6eaf7/en/articles/13729946-what-is-10-four",
                     "https://intercom.help/10-four-7b8055c6eaf7/en/articles/13727500-are-there-any-countries-where-futures-trading-is-restricted",
                     "https://10four.com/", "https://www.10four.com/", "https://propfirmmap.com/blog/10four-review"],
                    ("intercom.help", "10four.com")),
    # PROPSEARCH10 pass 3: Apex bot rule + fees (Malaysia not on its list), Elevate Atlas pricing, Tradeify help centre
    "ps10apex2": (["https://apextraderfunding.com/help-center/getting-started/prohibited-activities",
                   "https://apextraderfunding.com/help-center/additional-helpful-items/new-products/",
                   "https://apextraderfunding.com/help-center/billing/evaluation-plan-fees-and-access-explained/",
                   "https://apextraderfunding.com/help-center/billing/pa-activation-process-deadline-explained/",
                   "https://apextraderfunding.com/help-center/eod-trailing-drawdown-accounts/eod-payouts/",
                   "https://apextraderfunding.com/help-center/additional-helpful-items/daily-loss-limit-explained/",
                   "https://apextraderfunding.com/help-center/additional-helpful-items/50-consistency-requirement/",
                   "https://apextraderfunding.com/help-center/getting-started/restricted-countries/",
                   "https://apextraderfunding.com/help-center/tradovate/tradovate-group-copier/",
                   "https://apextraderfunding.com/"], ("apextraderfunding.com/help-center/getting",)),
    "ps10atlas": (["https://elevatexfutures.com/"], ("elevatexfutures.com/x",)),
    "ps10tradeify2": (["https://help.tradeify.co/en/articles/10495888-rules-restricted-countries",
                       "https://intercom.help/tradeify-test/en/articles/11807996-rules-restricted-countries",
                       "https://help.tradeify.co/en/"], ("help.tradeify.co",)),
    # PROPSEARCH10 pass 4 (2026-12-15): bigger directories and Malaysia-filtered lists, to find futures firms not yet in
    # the repo (names only; rules are then read from each firm's own pages)
    "ps10dir2": (["https://fundedfast.com/business/vendors/volumetrica",
                  "https://damnpropfirms.com/prop-firms-for-malaysia/",
                  "https://propfirmmatch.com/futures/prop-firm-lists/countries/malaysia",
                  "https://propfirmmatch.com/futures/prop-firm-lists/restricted-countries/malaysia",
                  "https://propfirmmatch.com/futures/prop-firm-lists/platforms/volumetrica-trading",
                  "https://propfirmmatch.com/futures/prop-firm-lists/platforms/ninjatrader",
                  "https://propfirmmatch.com/futures/prop-firm-lists/platforms/tradovate",
                  "https://propfirmmatch.com/futures/prop-firm-lists/platforms/rithmic",
                  "https://propfirmmap.com/firms-by-platform/volumetrica",
                  "https://propfirmmap.com/firms-by-platform/ninjatrader",
                  "https://propfirmmap.com/firms-by-platform/tradovate",
                  "https://propfirmmap.com/firms-by-platform/rithmic",
                  "https://thegodfunded.com/en/lists/", "https://thegodfunded.com/en/lists/platforms/volumetrica/",
                  "https://www.babypips.com/prop-firms/directory/futures",
                  "https://crosstrade.io/prop-funding", "https://volumetricatrading.com/en/futurespropfirm",
                  "https://saveonpropfirms.com/tools/country-checker/malaysia",
                  "https://proptradingvibes.com/best-prop-firms/malaysia",
                  "https://fundedfast.com/", "https://fundedfast.com/business/vendors"], ("fundedfast.com/business",)),
    "ps10dir3": (["https://propfirmcorner.com/futures-prop-firms/", "https://trackytrade.com/prop-firms",
                  "https://propnavi.io/en/blog/best-futures-prop-firms/",
                  "https://prop-memo.com/en/articles/futures-prop-firms-automation-2026-09",
                  "https://pipback.com/firms/features/eod-drawdown", "https://whichprop.co/",
                  "https://proptradingvibes.com/best-prop-firms/eod-drawdown",
                  "https://miltraders.com/best-eod-drawdown-futures-prop-firms/",
                  "https://h2tfunding.com/", "https://damnpropfirms.com/prop-firm-rules/"], ()),
    "ps10elite": (["https://futureselite.com/", "https://futureselite.com/faq", "https://futureselite.com/rules",
                   "https://help.futureselite.com/", "https://futureselite.com/terms-and-conditions"],
                  ("futureselite.com",)),
    "ps10elev100": (["https://elevatexfutures.com/", "https://elevatexfutures.com/faq",
                     "https://elevatexfutures.com/accounts", "https://elevatexfutures.com/how-it-works"],
                    ("elevatexfutures.com",)),
    "ps10velo": (["https://velotrade.com/", "https://velotrade.com/faq", "https://velotrade.com/futures"],
                 ("velotrade.com",)),
    # PROPSEARCH10 pass 6 (2026-12-15): futures firms new to the repo from the propfirmmap / FundedFast platform lists;
    # official sites (domains from each directory's Trustpilot link) for Stage 0: Malaysia, bots, breach basis
    "n18th": (["https://trade18th.com/", "https://trade18th.com/faq", "https://trade18th.com/rules", "https://trade18th.com/terms"], ("trade18th.com",)),
    "nastro": (["https://astrofund.io/", "https://astrofund.io/faq", "https://astrofund.io/rules", "https://astrofund.io/terms"], ("astrofund.io",)),
    "natlasf": (["https://atlasfunded.com/", "https://atlasfunded.com/faq", "https://atlasfunded.com/rules", "https://atlasfunded.com/terms"], ("atlasfunded.com",)),
    "nbp4u": (["https://bestprop4u.com/", "https://bestprop4u.com/faq", "https://bestprop4u.com/rules", "https://bestprop4u.com/terms"], ("bestprop4u.com",)),
    "ncypher": (["https://cypherticks.com/", "https://cypherticks.com/faq", "https://cypherticks.com/rules", "https://cypherticks.com/terms"], ("cypherticks.com",)),
    "nemerge": (["https://emergeprofit.com/", "https://emergeprofit.com/faq", "https://emergeprofit.com/rules", "https://emergeprofit.com/terms"], ("emergeprofit.com",)),
    "nfli": (["https://flicapital.com/", "https://flicapital.com/faq", "https://flicapital.com/rules", "https://flicapital.com/terms"], ("flicapital.com",)),
    "nfhero": (["https://fundedherofutures.com/", "https://fundedherofutures.com/faq", "https://fundedherofutures.com/rules", "https://fundedherofutures.com/terms"], ("fundedherofutures.com",)),
    "nlvlup": (["https://lvlupfutures.com/", "https://lvlupfutures.com/faq", "https://lvlupfutures.com/rules", "https://lvlupfutures.com/terms"], ("lvlupfutures.com",)),
    "nmil": (["https://miltraders.com/", "https://miltraders.com/faq", "https://miltraders.com/rules", "https://miltraders.com/terms"], ("miltraders.com",)),
    "npropedc": (["https://propedcapital.com/", "https://propedcapital.com/faq", "https://propedcapital.com/rules", "https://propedcapital.com/terms"], ("propedcapital.com",)),
    "nproptime": (["https://proptime-usa.com/", "https://proptime-usa.com/faq", "https://proptime-usa.com/rules", "https://proptime-usa.com/terms"], ("proptime-usa.com",)),
    "nshark": (["https://sharkfutures.com/", "https://sharkfutures.com/faq", "https://sharkfutures.com/rules", "https://sharkfutures.com/terms"], ("sharkfutures.com",)),
    "ntsport": (["https://trade-sport.com/", "https://trade-sport.com/faq", "https://trade-sport.com/rules", "https://trade-sport.com/terms"], ("trade-sport.com",)),
    "ntots": (["https://traderonthestreet.com/", "https://traderonthestreet.com/faq", "https://traderonthestreet.com/rules", "https://traderonthestreet.com/terms"], ("traderonthestreet.com",)),
    "nuzo": (["https://uzo.com/", "https://uzo.com/faq", "https://uzo.com/rules", "https://uzo.com/terms"], ("uzo.com",)),
    "nveridium": (["https://veridiumtrading.com/", "https://veridiumtrading.com/faq", "https://veridiumtrading.com/rules", "https://veridiumtrading.com/terms"], ("veridiumtrading.com",)),
    "nwinb": (["https://winbance.com/", "https://winbance.com/faq", "https://winbance.com/rules", "https://winbance.com/terms"], ("winbance.com",)),
    "nzenit": (["https://zenitfunding.com/", "https://zenitfunding.com/faq", "https://zenitfunding.com/rules", "https://zenitfunding.com/terms"], ("zenitfunding.com",)),
    "nyrm": (["https://yrmprop.com/", "https://yrmprop.com/faq", "https://yrmprop.com/rules", "https://yrmprop.com/terms"], ("yrmprop.com",)),
    "ps10pfm": (["https://propfirmmap.com/firms/18thstreettrading", "https://propfirmmap.com/firms/astrofund", "https://propfirmmap.com/firms/atlasfunded", "https://propfirmmap.com/firms/bestprop4u", "https://propfirmmap.com/firms/cypherticks", "https://propfirmmap.com/firms/dojotraders", "https://propfirmmap.com/firms/emergeprofit", "https://propfirmmap.com/firms/flicapital", "https://propfirmmap.com/firms/fundedhero", "https://propfirmmap.com/firms/icebergfunding", "https://propfirmmap.com/firms/kingdomwealthfunding", "https://propfirmmap.com/firms/lvlupfutures", "https://propfirmmap.com/firms/miltraders", "https://propfirmmap.com/firms/netrico", "https://propfirmmap.com/firms/propedcapital", "https://propfirmmap.com/firms/proptimeusa", "https://propfirmmap.com/firms/sharkfutures", "https://propfirmmap.com/firms/sparrowfunding", "https://propfirmmap.com/firms/tradepathfunding", "https://propfirmmap.com/firms/tradesport", "https://propfirmmap.com/firms/traderonthestreet", "https://propfirmmap.com/firms/uzomarkets", "https://propfirmmap.com/firms/veridiumtrading", "https://propfirmmap.com/firms/vertexfunding", "https://propfirmmap.com/firms/winbance", "https://propfirmmap.com/firms/zenitfunding", "https://propfirmmap.com/firms/yrmprop", "https://propfirmmap.com/firms/solo-clash", "https://propfirmmap.com/firms/soloclash"], ()),
    # PROPSEARCH10 pass 7 (2026-12-15): follow-ups on the new firms that passed the first screen
    "nfhero2": (["https://fundedherofutures.com/rules/account-ownership-trading-integrity/", "https://fundedherofutures.com/rules/can-i-automate-my-trading-with-fundedhero-futures/", "https://fundedherofutures.com/rules/can-i-copy-trade-at-fundedhero-futures/", "https://fundedherofutures.com/rules/hero-x-one-step/", "https://fundedherofutures.com/rules/hero-one-one-step/", "https://fundedherofutures.com/rules/hero-zero-two-step-no-activation-fee/", "https://fundedherofutures.com/rules/hero-one-two-step/", "https://fundedherofutures.com/rules/how-many-accounts-can-i-have-at-fundedhero-futures/", "https://fundedherofutures.com/rules/minimum-hold-duration-policy/", "https://fundedherofutures.com/rules/payout-eligibility-by-challenge-type/", "https://fundedherofutures.com/rules/payout-guide-for-sim-funded-accounts-fundedhero-futures/", "https://fundedherofutures.com/rules/prohibited-trading-practices-at-fundedhero-futures/", "https://fundedherofutures.com/rules/trailing-withdrawable-balance-policy/", "https://fundedherofutures.com/rules/understanding-the-consistency-rule-at-fundedhero-futures/", "https://fundedherofutures.com/rules/what-can-get-your-account-flagged-or-terminated/", "https://fundedherofutures.com/rules/what-happens-if-i-break-the-rules/", "https://fundedherofutures.com/rules/what-is-the-maximum-drawdown-at-fundedhero-futures/", "https://fundedherofutures.com/rules/what-s-an-account-reset-at-fundedhero-futures/", "https://fundedherofutures.com/rules/what-s-the-max-allocation-at-fundedhero-futures/", "https://fundedherofutures.com/rules/what-s-the-max-contract-limit-per-account/", "https://fundedherofutures.com/rules/important-reset-notes-for-fundedhero-futures/", "https://fundedherofutures.com/rules/what-are-the-permitted-trading-hours-at-fundedhero-futures/", "https://fundedherofutures.com/rules/is-news-trading-allowed-at-fundedhero-futures/", "https://fundedherofutures.com/rules/what-happens-if-i-don-t-close-my-trade-by-the-end-of-the-day/", "https://fundedherofutures.com/rules/ninjatrader-setup-guide/", "https://fundedherofutures.com/terms-and-conditions/", "https://fundedherofutures.com/plans/"], ()),
    "n18th2": (["https://trade18th.com/faq", "https://trade18th.com/qualification", "https://trade18th.com/progression", "https://trade18th.com/offer", "https://trade18th.com/risk-disclosure"], ()),
    "ps10news": (["https://ninjatrader.com/news/nt-technologies-launches-new-platform-experience-for-prop-traders-under-new-brands/",
                  "https://propfirmmatch.com/futures/prop-firm-announcements", "https://propfirmmatch.com/futures/prop-firm-announcements?page=2",
                  "https://propfirmmatch.com/futures/prop-firm-announcements?page=3", "https://www.quantvps.com/blog/list-of-futures-prop-trading-firms",
                  "https://tradersforge.net/prop-firms/best-for-ninjatrader", "https://thefalconai.com/blog/best-futures-prop-firms-2026",
                  "https://alphatradecircle.com/blog/best-futures-prop-firms-2026", "https://propfirmsradar.com/prop-firms-for-ninjatrader",
                  "https://finseeds.com/firms/prop-firms-with-ninjatrader/", "https://thepropfirmguide.com/best-prop-firms-ninjatrader/",
                  "https://fundedtrading.com/best-futures-prop-firms/", "https://damnpropfirms.com/?p=28096",
                  "https://crosstrade.io/learn/risk-management/trailing-drawdown-survival-guide"], ()),
    "nwinb2": (["https://winbance.com/", "https://winbance.com/en", "https://winbance.com/en/faq", "https://winbance.com/faq",
                "https://winbance.com/en/rules", "https://winbance.com/en/terms", "https://help.winbance.com/"], ("winbance.com",)),
    "ps10ftmo3": (["https://ftmo.com/en/futures/trading-objectives-and-rules/", "https://ftmo.com/en/futures/",
                   "https://ftmo.com/en/futures/faq/"], ()),
    # PROPSEARCH10 pass 11: white-label futures programmes never read (propfirmmap platform lists)
    "nice": (["https://icebergfunding.com/", "https://icebergfunding.com/rules", "https://icebergfunding.com/faq", "https://icebergfunding.com/terms", "https://icebergfunding.com/futures"], ("icebergfunding.com",)),
    "ntpath": (["https://tradepathfunding.com/", "https://tradepathfunding.com/rules", "https://tradepathfunding.com/faq", "https://tradepathfunding.com/terms", "https://tradepathfunding.com/payouts/", "https://tradepathfunding.com/futures"], ("tradepathfunding.com",)),
    "nsparrow": (["https://tdbfinance.odoo.com/sparrowfunding", "https://sparrowfunding.com/", "https://sparrowfunding.com/rules", "https://sparrowfunding.com/faq", "https://talonfutures.com/"], ("sparrowfunding", "talonfutures")),
    "nvertex": (["https://vertexfunding.com/", "https://vertexfunding.com/rules", "https://vertexfunding.com/faq", "https://vertexfunding.co.uk/", "https://vertex-funding.com/"], ("vertex",)),
    "ndojo": (["https://dojotraders.com/", "https://dojotraders.com/rules/", "https://dojotraders.com/faq/", "https://dojotraders.com/terms/", "https://dojotraders.com/futures/"], ("dojotraders.com",)),
    "nkingdom": (["https://kingdomwealthfunding.com/", "https://kingdomwealthfunding.com/rules/", "https://kingdomwealthfunding.com/faq/", "https://kingdomwealthfunding.com/terms/"], ("kingdomwealthfunding.com",)),
    "nnetrico": (["https://netrico.us/", "https://netrico.us/rules", "https://netrico.us/faq", "https://netrico.us/terms"], ("netrico.us",)),
    "ntpath2": (["https://tradepathfunding.com/plans/"], ("tradepathfunding.com",)),
    "gemrep": (["https://share.gemini.google/k4RFdgFvopYX"], ()),   # friend's Gemini report (TSNOACT reconcile)
    "nfhero3": (["https://fundedherofutures.com/rules/who-can-trade-at-fundedhero-futures/",
                 "https://fundedherofutures.com/rules/account-ownership-trading-integrity/",
                 "https://fundedherofutures.com/rules/what-can-get-your-account-flagged-or-terminated/",
                 "https://fundedherofutures.com/rules/prohibited-trading-practices-at-fundedhero-futures/",
                 "https://fundedherofutures.com/terms-and-conditions/", "https://fundedhero.com/", "https://fundedhero.com/faq/",
                 "https://dashboard.fundedherofutures.com/register", "https://dashboard.fundedherofutures.com/sign-up"],
                ("fundedhero.com", "fundedherofutures.com")),
    "plat14": (["https://www.projectx.com/", "https://www.projectx.com/firms", "https://www.projectx.com/partners",
                "https://www.quantower.com/prop-firms", "https://www.quantower.com/prop-trading",
                "https://www.rithmic.com/prop-firms", "https://ninjatrader.com/prop-firms/", "https://ninjatrader.com/partners/prop-firms/",
                "https://volumetricatrading.com/prop-firms", "https://www.tickblaze.com/prop-firms", "https://dxfutures.com/prop-firms",
                "https://www.wealthcharts.com/prop-firms", "https://prop.tradovate.com/find-a-prop-firm"], ()),
    "nlegends": (["https://thelegendstrading.com/", "https://thelegendstrading.com/faq", "https://thelegendstrading.com/rules",
                  "https://thelegendstrading.com/pricing", "https://thelegendstrading.com/terms", "https://thelegendstrading.com/terms-of-service",
                  "https://thelegendstrading.com/evaluation", "https://thelegendstrading.com/master", "https://help.thelegendstrading.com/",
                  "https://support.thelegendstrading.com/", "https://thelegendstrading.com/restricted-countries"], ("thelegendstrading.com",)),
    "nlegends3p": (["https://propfirmmap.com/firms/legendstrading", "https://propfirmmap.com/firms/legends-trading", "https://propfirmmap.com/firms/thelegendstrading",
                    "https://propfirmmatch.com/prop-firms/legends-trading", "https://propfirmmatch.com/futures/prop-firms/legends-trading",
                    "https://www.trustpilot.com/review/thelegendstrading.com", "https://crosstrade.io/prop-funding",
                    "https://www.whichprop.com/prop-firms/legends-trading", "https://www.proptradingvibes.com/legends-trading-review",
                    "https://dashboard.thelegendstrading.com/"], ()),
    "nlegends4": (["https://dashboard.thelegendstrading.com/signup", "https://dashboard.thelegendstrading.com/register",
                   "https://dashboard.thelegendstrading.com/sign-up", "https://thelegendstrading.com/about", "https://thelegendstrading.com/contact",
                   "https://knowledge.thelegendstrading.com/"], ()),
    "ps10new18": (["https://phidiaspropfirm.com/new-futures-prop-firms", "https://propfirmmatch.com/futures/prop-firm-announcements",
                   "https://propfirmmatch.com/futures/prop-firm-announcements?page=2", "https://newyorkcityservers.com/futures-prop-firms",
                   "https://www.quantvps.com/blog/list-of-futures-prop-trading-firms", "https://propnavi.io/en/blog/best-futures-prop-firms/",
                   "https://www.proptraderz.com/battle/axis-funded-vs-swiss-firmup/",
                   "https://gladiatorfutures.com/", "https://www.gladiatorfutures.com/faq", "https://axisfunded.com/", "https://www.axisfunded.com/faq"], ()),
    "phidias2": (["https://phidiaspropfirm.com/rules", "https://phidiaspropfirm.com/faq", "https://phidiaspropfirm.com/accounts",
                  "https://help.phidiaspropfirm.com/", "https://help.phidiaspropfirm.com/en/", "https://phidiaspropfirm.com/terms-and-conditions",
                  "https://phidiaspropfirm.com/terms"], ("phidiaspropfirm.com",)),
    "unver20": (["https://swissfirmup.com/", "https://swissfirmup.com/faq", "https://swissfirmup.com/rules", "https://www.swissfirmup.com/",
                 "https://dojotraders.com/", "https://dojotraders.com/faq",
                 "https://propshoptrader.com/", "https://propshoptrader.com/faq", "https://intercom.help/propshoptrader/en/",
                 "https://imperialfunding.com/", "https://imperialfunding.com/faq",
                 "https://www.humblefunding.co/", "https://www.humblefunding.co/faq",
                 "https://www.oneuptrader.com/", "https://www.oneuptrader.com/faq", "https://help.oneuptrader.com/",
                 "https://elevatexfutures.com/atlas", "https://elevatexfutures.com/faq"],
                ("swissfirmup.com", "dojotraders.com", "propshoptrader.com", "imperialfunding.com", "humblefunding.co",
                 "oneuptrader.com", "elevatexfutures.com")),
    "humble21": (["https://www.humblefunding.co/faq"], ("humblefunding.co",)),
    "humble21p": (["https://www.humblefunding.co/#plans-section", "https://www.humblefunding.co/legal-disclaimers",
                   "https://www.humblefunding.co/about-us"], ("humblefunding.co",)),
    "pst21": (["https://propshoptrader.com/help?market=Futures"], ("propshoptrader.com",)),
    "hum22": (["https://www.humblefunding.co/assets/index-C-dnmUr5.js"], ()),
    "pst22": (["https://dashboardanalytix.com/client-terms-and-policies/"], ()),
    "pst22p": (["https://propshoptrader.com/"], ()),
    "dir23": (["https://tradesyncer.pages.dev/propfirms/", "https://tradesyncer.com/prop-firm-trade-copier", "https://www.babypips.com/prop-firms/directory/futures",
               "https://livepropfirmtrading.com/prop-firms-that-allow-bots/", "https://www.proptraderz.com/best-prop-firms-end-of-day-drawdown/",
               "https://www.jptradingcapital.com/blog/en/best-prop-firm-for-futures-trading", "https://1palgos.io/insights/best-prop-firm-for-futures-2026",
               "https://thepropfirmguide.com/prop-firm-rules-comparison/", "https://vettedbrokers.net/futures-prop-firms-that-allow-automated-trading-and-bots/",
               "https://www.tesseratrades.com/learn/prop-firm-trading-bot", "https://propfirmmatch.com/prop-firm-lists/brokers/ninjatrader",
               "https://prop.ninjatrader.com/find-a-prop-firm/"], ()),
    "dir24": (["https://www.proptraderz.com/prop-firm-radar/", "https://www.proptraderz.com/what-prop-firms-allow/", "https://1palgos.io/prop-firm-finder",
               "https://thepropfirmguide.com/futures-all-firms/", "https://thepropfirmguide.com/futures-compare/", "https://thepropfirmguide.com/delisted-firms/",
               "https://thepropfirmguide.com/best-prop-firms-for-indian-traders/", "https://www.proptraderz.com/trading-platforms-radar/"], ()),
    "ptz25": (['https://www.proptraderz.com/prop-firms/the-futures-desk/', 'https://www.proptraderz.com/prop-firms/quantum-x-futures/', 'https://www.proptraderz.com/prop-firms/rev-one-trading/', 'https://www.proptraderz.com/prop-firms/upcomers-futures/', 'https://www.proptraderz.com/prop-firms/fandora-funded/', 'https://www.proptraderz.com/prop-firms/fund-your-edge/', 'https://www.proptraderz.com/prop-firms/day-one-funded-futures/', 'https://www.proptraderz.com/prop-firms/certa-futures/', 'https://www.proptraderz.com/prop-firms/whitepips-futures/', 'https://www.proptraderz.com/prop-firms/papaya-funding-futures/', 'https://www.proptraderz.com/prop-firms/nys-markets-futures/', 'https://www.proptraderz.com/prop-firms/get-funded-now-futures/', 'https://www.proptraderz.com/prop-firms/funded-forge/', 'https://www.proptraderz.com/prop-firms/fundedcore/', 'https://www.proptraderz.com/prop-firms/paragon-funded-trader/', 'https://www.proptraderz.com/prop-firms/alpha-trader-futures/', 'https://www.proptraderz.com/prop-firms/lvlup-futures/', 'https://www.proptraderz.com/prop-firms/halcyon-trader-funding/', 'https://www.proptraderz.com/prop-firms/nextgen-funding/', 'https://www.proptraderz.com/prop-firms/swiss-firmup/', 'https://www.proptraderz.com/prop-firms/dojotraders/', 'https://www.proptraderz.com/prop-firms/traderfunder/', 'https://www.proptraderz.com/prop-firms/funded-traders-global/', 'https://www.proptraderz.com/prop-firms/tradexprop/', 'https://1palgos.io/prop-firms/tradeshield-eod', 'https://1palgos.io/prop-firms/the-futures-desk-eod', 'https://1palgos.io/prop-firms/the-futures-desk-static'], ()),
    "off26": (['https://fundyouredge.com/', 'https://help.fundyouredge.com/', 'https://www.revonetrading.com/', 'https://thefuturesdesk.com/', 'https://fandorafunded.com/futures', 'https://fandorafunded.com/trading-rules', 'https://fandorafunded.com/terms', 'https://certafutures.com/', 'https://tradeshieldfunding.com/', 'https://tradeshieldfutures.com/', 'https://www.tradeshield.com/', 'https://tradeshield.io/', 'https://quantumxfutures.com/'], ()),
    "rev27": (['https://revonetrading.com/rules', 'https://revonetrading.com/legal/terms', 'https://help.revonetrading.com/', 'https://revonetrading.com/compare', 'https://revonetrading.com/changelog', 'https://revonetrading.com/stats', 'https://revonetrading.com/about-us', 'https://www.blackarrowtrading.com/en/', 'https://www.blackarrowtrading.com/en/download', 'https://www.thefuturesdesk.com/knowledge-base#article=tfd-overview', 'https://www.thefuturesdesk.com/terms-conditions', 'https://www.certafutures.com/evaluation', 'https://www.certafutures.com/legal/terms', 'https://www.certafutures.com/live-accounts'], ()),
    "ptz28": (['https://www.proptraderz.com/trading-platforms/ninjatrader/', 'https://www.proptraderz.com/trading-platforms/ninjatrader-8/', 'https://www.proptraderz.com/trading-platforms/tradovate/', 'https://www.proptraderz.com/trading-platforms/rithmic/', 'https://www.proptraderz.com/trading-platforms/r-trader-pro/', 'https://www.proptraderz.com/prop-firm-rule-changes/', 'https://www.proptraderz.com/prop-firm-pass-probability/', 'https://www.proptraderz.com/latest-prop-firm-deals/', 'https://thepropfirmguide.com/futures-deals/', 'https://www.proptraderz.com/trading-platforms/blackarrow/', 'https://www.proptraderz.com/compare-trading-platforms/'], ()),
    "cme29": (['https://www.proptraderz.com/cme-non-professional-rule-2027-prop-firms/', 'https://www.proptraderz.com/topstep-best-trading-combine/', 'https://www.proptraderz.com/forum/topic/topstep-lot-limits-for-the-labs-best-trading-combine/'], ()),
    "ofp44": (['https://ofpfunding.com/trading-rules/', 'https://tradelocker.com/hub/prop-firms/ofp-funding', 'https://www.forexpeacearmy.com/community/threads/ofp-funding-refusing-2250-payout-using-false-gambling-rule-instant-account.87627/', 'https://propfirmmatch.com/unlisted-prop-firms/ofp-funding?tab=warnings'], ()),
    "ofp43": (['https://ofpfunding.com/?plan=plus', 'https://ofpfunding.com/trading-rules/', 'https://ofpfunding.com/trading-rules', 'https://ofpfunding.com/help/', 'https://ofpfunding.com/help', 'https://ofpfunding.com/platforms/', 'https://ofpfunding.com/about-ofp/', 'https://ofpfunding.com/reward-tracker/'], ()),
    "ofp42p": (['https://ofpfunding.com/'], ()),
    "ofp42c": (['https://ofpfunding.com/'], ()),
    "ofp41": (['https://ofpfunding.com/', 'https://ofpfunding.com/instant-funding/', 'https://ofpfunding.com/pricing/', 'https://ofpfunding.com/faq/', 'https://help.ofpfunding.com/', 'https://ofpfunding.com/instant-plus/', 'https://ofpfunding.com/rules/'], ()),
    "cfd49": (['https://ftmo.com/en/1-step-challenge/', 'https://ftmo.com/en/2-step-challenge/', 'https://ftmo.com/en/trading-objectives/', 'https://ftmo.com/en/forbidden-trading-practices/', 'https://ftmo.com/en/faq/', 'https://ftmo.com/en/terms-and-conditions/', 'https://e8markets.com/', 'https://e8markets.com/pricing', 'https://help.e8markets.com/en/', 'https://help.e8markets.com/en/articles/6929927-trading-policies-and-prohibited-trading-strategies', 'https://help.e8markets.com/en/articles/11775980-e8-one', 'https://help.e8markets.com/en/articles/15274219-e8-pro', 'https://the5ers.com/high-stakes/', 'https://the5ers.com/faqs/', 'https://the5ers.com/terms-and-conditions/', 'https://the5ers.com/faqs/payout-policy-and-hub-credit-in-the-high-stakes-program/', 'https://the5ers.com/faqs/what-is-the-drawdown-rule-for-high-stakes/', 'https://www.thinkcapital.com/instant-funding/', 'https://www.thinkcapital.com/terms-of-services/', 'https://www.thinkcapital.com/faq/', 'https://www.thinkcapital.com/best-instant-funding-prop-firm-us-traders/', 'https://propfirmmatch.com/prop-firms/ftmo?tab=warnings', 'https://propfirmmatch.com/prop-firms/e8-markets?tab=warnings', 'https://propfirmmatch.com/prop-firms/the5ers?tab=warnings', 'https://propfirmmatch.com/prop-firms/thinkcapital?tab=warnings', 'https://propfirmstats.com/prop-firms/ftmo', 'https://propfirmstats.com/prop-firms/e8-markets', 'https://propfirmstats.com/prop-firms/the5ers', 'https://propfirmstats.com/prop-firms/think-capital'], ("help.e8markets.com/en/articles", "the5ers.com/faqs")),
    "cfd60": (['https://help.fundingpips.com/hc/en-us/articles/34501697434385-1-Step-Flex', 'https://help.fundingpips.com/hc/en-us/articles/34504137479441-News-Trading-Weekend-Holding', 'https://help.fundingpips.com/hc/en-us/articles/34447233911953-Level-Up-Your-Trading', 'https://help.fundingpips.com/hc/en-us/articles/48368490585105-Compare-Account-Models', 'https://help.fundingpips.com/hc/en-us/articles/51307058233361-FundingPips-Legacy-Rules', 'https://help.fundingpips.com/hc/en-us/articles/34505029138449-Trading-Conduct-and-Security-Standards', 'https://help.goatfundedtrader.com/2-step-premium.html', 'https://help.goatfundedtrader.com/trading-rules.html', 'https://help.goatfundedtrader.com/en/articles/18469543-how-does-the-80-margin-rule-work', 'https://help.goatfundedtrader.com/en/articles/10742118-what-are-prohibited-trading-practices', 'https://help.goatfundedtrader.com/rewards.html', 'https://fundedsquad.com/1-step', 'https://finotivefunding.com/faq'], ()),
    "cfd59": (['https://help.fundingpips.com/hc/en-us/articles/48368490585105-Compare-Account-Types', 'https://help.fundingpips.com/hc/en-us/articles/34447233911953', 'https://help.fundingpips.com/hc/en-us/articles/34447107645841', 'https://help.fundingpips.com/hc/en-us/articles/52074915619217', 'https://help.fundingpips.com/hc/en-us/articles/34504564970385-Your-Rewards-Your-Way', 'https://help.fundingpips.com/hc/en-us/articles/47328410434065-Responsible-Trading-Policy', 'https://help.fundingpips.com/hc/en-us/articles/34505029138449-Trading-Conduct-and-Security-Standards', 'https://help.fundingpips.com/hc/en-us/search?query=1+Step+Flex', 'https://help.fundingpips.com/hc/en-us/search?query=Zero'], ()),
    "cfd58": (['https://propfirmmatch.com/prop-firm-challenges/fundingpips-flex-1-step-100k', 'https://help.fundingpips.com/', 'https://fundingpips.com/flex', 'https://fundingpips.com/faq', 'https://fundingpips.com/challenges', 'https://fundingpips.com/zero'], ()),
    "cfd57": (['https://help.goatfundedtrader.com/en/'], ()),
    "cfd56a": (['https://wsfunded.com/en/faq'], ()),
    "cfd56b": (['https://wsfunded.com/en/'], ()),
    "cfd56c": (['https://help.goatfundedtrader.com/en/'], ()),
    "cfd55": (['https://propfirmmatch.com/prop-firm-challenges/wsfunded-instant-funded-pro-100k', 'https://propfirmmatch.com/prop-firm-challenges/funding-pips-zero-instant-100k', 'https://propfirmmatch.com/prop-firm-challenges/fundingpips-zero-instant-100k', 'https://propfirmmatch.com/prop-firm-challenges/goat-funded-trader-hero-no-evaluation-100k', 'https://propfirmmatch.com/prop-firm-challenges/leveraged-instant-instant-funding-100k', 'https://propfirmmatch.com/prop-firm-challenges/finotive-funding-1-phase-challenge-1-step-100k', 'https://propfirmmatch.com/prop-firm-challenges/finotive-funding-2-phase-challenge-2-step-100k', 'https://propfirmmatch.com/prop-firm-challenges/tradeify-fx-direct-instant-funding-100k', 'https://propfirmmatch.com/prop-firm-challenges/funding-pips-flex-1-step-100k', 'https://propfirmmatch.com/prop-firm-challenges/goat-funded-trader-goat-2-steps-100k', 'https://wsfunded.com/en/faq', 'https://wsfunded.com/en/', 'https://wsfunded.com/en/instant-funding', 'https://fundingpips.com/zero', 'https://fundingpips.com/', 'https://help.fundingpips.com/en/', 'https://help.fundingpips.com/en/collections/zero', 'https://goatfundedtrader.com/hero', 'https://help.goatfundedtrader.com/en/', 'https://finotivefunding.com/instant-funding', 'https://finotivefunding.com/challenge'], ()),
    "cfd54": (['https://finotivefunding.com/', 'https://finotivefunding.com/faq', 'https://finotivefunding.com/terms-and-conditions', 'https://finotivefunding.com/restricted-countries', 'https://blueberryfunded.com/', 'https://blueberryfunded.com/faq', 'https://blueberryfunded.com/terms-and-conditions', 'https://fundedelite.com/', 'https://fundedelite.com/faq', 'https://fundedelite.com/terms-and-conditions', 'https://cryptofundtrader.com/faq', 'https://cryptofundtrader.com/terms-and-conditions', 'https://audacitycapital.co.uk/', 'https://audacitycapital.co.uk/faq', 'https://audacitycapital.co.uk/terms-and-conditions', 'https://aquafunded.com/faq', 'https://aquafunded.com/terms-and-conditions', 'https://goatfundedtrader.com/', 'https://goatfundedtrader.com/faq', 'https://wsfunded.com/', 'https://wsfunded.com/faq', 'https://propfirmmatch.com/prop-firms/finotive-funding', 'https://propfirmmatch.com/prop-firms/finotive-funding?tab=rules', 'https://propfirmmatch.com/prop-firms/blueberry-funded', 'https://propfirmmatch.com/prop-firms/blueberry-funded?tab=rules', 'https://propfirmmatch.com/prop-firms/fundedelite', 'https://propfirmmatch.com/prop-firms/fundedelite?tab=rules', 'https://propfirmmatch.com/prop-firms/crypto-fund-trader', 'https://propfirmmatch.com/prop-firms/crypto-fund-trader?tab=rules', 'https://propfirmmatch.com/prop-firms/leveraged', 'https://propfirmmatch.com/prop-firms/leveraged?tab=rules', 'https://propfirmmatch.com/prop-firms/audacity-capital', 'https://propfirmmatch.com/prop-firms/audacity-capital?tab=rules', 'https://propfirmmatch.com/prop-firms/aquafunded', 'https://propfirmmatch.com/prop-firms/aquafunded?tab=rules', 'https://propfirmmatch.com/prop-firms/goat-funded-trader', 'https://propfirmmatch.com/prop-firms/goat-funded-trader?tab=rules', 'https://propfirmmatch.com/prop-firms/wsfunded', 'https://propfirmmatch.com/prop-firms/wsfunded?tab=rules', 'https://propfirmmatch.com/prop-firms/monevis', 'https://propfirmmatch.com/prop-firms/monevis?tab=rules', 'https://propfirmmatch.com/prop-firms/funded-squad', 'https://propfirmmatch.com/prop-firms/funded-squad?tab=rules', 'https://propfirmmatch.com/prop-firms/funderpro', 'https://propfirmmatch.com/prop-firms/funderpro?tab=rules', 'https://propfirmmatch.com/prop-firms/the-funded-way', 'https://propfirmmatch.com/prop-firms/the-funded-way?tab=rules'], ()),
    "cfd53": (['https://propfirmmatch.com/prop-firms/aquafunded/challenges', 'https://propfirmmatch.com/prop-firms/aquafunded/challenges?page=2', 'https://propfirmmatch.com/prop-firms/aquafunded/challenges?page=3', 'https://propfirmmatch.com/prop-firms/aquafunded/challenges?page=4', 'https://propfirmmatch.com/prop-firms/aquafunded/challenges?page=5', 'https://propfirmmatch.com/prop-firms/atmos-funded/challenges', 'https://propfirmmatch.com/prop-firms/atmos-funded/challenges?page=2', 'https://propfirmmatch.com/prop-firms/atmos-funded/challenges?page=3', 'https://propfirmmatch.com/prop-firms/atmos-funded/challenges?page=4', 'https://propfirmmatch.com/prop-firms/atmos-funded/challenges?page=5', 'https://propfirmmatch.com/prop-firms/audacity-capital/challenges', 'https://propfirmmatch.com/prop-firms/audacity-capital/challenges?page=2', 'https://propfirmmatch.com/prop-firms/audacity-capital/challenges?page=3', 'https://propfirmmatch.com/prop-firms/audacity-capital/challenges?page=4', 'https://propfirmmatch.com/prop-firms/audacity-capital/challenges?page=5', 'https://propfirmmatch.com/prop-firms/blue-guardian/challenges', 'https://propfirmmatch.com/prop-firms/blue-guardian/challenges?page=2', 'https://propfirmmatch.com/prop-firms/blue-guardian/challenges?page=3', 'https://propfirmmatch.com/prop-firms/blue-guardian/challenges?page=4', 'https://propfirmmatch.com/prop-firms/blue-guardian/challenges?page=5', 'https://propfirmmatch.com/prop-firms/blueberry-funded/challenges', 'https://propfirmmatch.com/prop-firms/blueberry-funded/challenges?page=2', 'https://propfirmmatch.com/prop-firms/blueberry-funded/challenges?page=3', 'https://propfirmmatch.com/prop-firms/blueberry-funded/challenges?page=4', 'https://propfirmmatch.com/prop-firms/blueberry-funded/challenges?page=5', 'https://propfirmmatch.com/prop-firms/brightfunded/challenges', 'https://propfirmmatch.com/prop-firms/brightfunded/challenges?page=2', 'https://propfirmmatch.com/prop-firms/brightfunded/challenges?page=3', 'https://propfirmmatch.com/prop-firms/brightfunded/challenges?page=4', 'https://propfirmmatch.com/prop-firms/brightfunded/challenges?page=5', 'https://propfirmmatch.com/prop-firms/city-traders-imperium/challenges', 'https://propfirmmatch.com/prop-firms/city-traders-imperium/challenges?page=2', 'https://propfirmmatch.com/prop-firms/city-traders-imperium/challenges?page=3', 'https://propfirmmatch.com/prop-firms/city-traders-imperium/challenges?page=4', 'https://propfirmmatch.com/prop-firms/city-traders-imperium/challenges?page=5', 'https://propfirmmatch.com/prop-firms/crypto-fund-trader/challenges', 'https://propfirmmatch.com/prop-firms/crypto-fund-trader/challenges?page=2', 'https://propfirmmatch.com/prop-firms/crypto-fund-trader/challenges?page=3', 'https://propfirmmatch.com/prop-firms/crypto-fund-trader/challenges?page=4', 'https://propfirmmatch.com/prop-firms/crypto-fund-trader/challenges?page=5', 'https://propfirmmatch.com/prop-firms/e8-markets/challenges', 'https://propfirmmatch.com/prop-firms/e8-markets/challenges?page=2', 'https://propfirmmatch.com/prop-firms/e8-markets/challenges?page=3', 'https://propfirmmatch.com/prop-firms/e8-markets/challenges?page=4', 'https://propfirmmatch.com/prop-firms/e8-markets/challenges?page=5', 'https://propfirmmatch.com/prop-firms/evercrest-funding/challenges', 'https://propfirmmatch.com/prop-firms/evercrest-funding/challenges?page=2', 'https://propfirmmatch.com/prop-firms/evercrest-funding/challenges?page=3', 'https://propfirmmatch.com/prop-firms/evercrest-funding/challenges?page=4', 'https://propfirmmatch.com/prop-firms/evercrest-funding/challenges?page=5', 'https://propfirmmatch.com/prop-firms/finotive-funding/challenges', 'https://propfirmmatch.com/prop-firms/finotive-funding/challenges?page=2', 'https://propfirmmatch.com/prop-firms/finotive-funding/challenges?page=3', 'https://propfirmmatch.com/prop-firms/finotive-funding/challenges?page=4', 'https://propfirmmatch.com/prop-firms/finotive-funding/challenges?page=5', 'https://propfirmmatch.com/prop-firms/ftmo/challenges', 'https://propfirmmatch.com/prop-firms/ftmo/challenges?page=2', 'https://propfirmmatch.com/prop-firms/ftmo/challenges?page=3', 'https://propfirmmatch.com/prop-firms/ftmo/challenges?page=4', 'https://propfirmmatch.com/prop-firms/ftmo/challenges?page=5', 'https://propfirmmatch.com/prop-firms/funded-trading-plus/challenges', 'https://propfirmmatch.com/prop-firms/funded-trading-plus/challenges?page=2', 'https://propfirmmatch.com/prop-firms/funded-trading-plus/challenges?page=3', 'https://propfirmmatch.com/prop-firms/funded-trading-plus/challenges?page=4', 'https://propfirmmatch.com/prop-firms/funded-trading-plus/challenges?page=5', 'https://propfirmmatch.com/prop-firms/fundedelite/challenges', 'https://propfirmmatch.com/prop-firms/fundedelite/challenges?page=2', 'https://propfirmmatch.com/prop-firms/fundedelite/challenges?page=3', 'https://propfirmmatch.com/prop-firms/fundedelite/challenges?page=4', 'https://propfirmmatch.com/prop-firms/fundedelite/challenges?page=5', 'https://propfirmmatch.com/prop-firms/funding-pips/challenges', 'https://propfirmmatch.com/prop-firms/funding-pips/challenges?page=2', 'https://propfirmmatch.com/prop-firms/funding-pips/challenges?page=3', 'https://propfirmmatch.com/prop-firms/funding-pips/challenges?page=4', 'https://propfirmmatch.com/prop-firms/funding-pips/challenges?page=5', 'https://propfirmmatch.com/prop-firms/fxify/challenges', 'https://propfirmmatch.com/prop-firms/fxify/challenges?page=2', 'https://propfirmmatch.com/prop-firms/fxify/challenges?page=3', 'https://propfirmmatch.com/prop-firms/fxify/challenges?page=4', 'https://propfirmmatch.com/prop-firms/fxify/challenges?page=5', 'https://propfirmmatch.com/prop-firms/goat-funded-trader/challenges', 'https://propfirmmatch.com/prop-firms/goat-funded-trader/challenges?page=2', 'https://propfirmmatch.com/prop-firms/goat-funded-trader/challenges?page=3', 'https://propfirmmatch.com/prop-firms/goat-funded-trader/challenges?page=4', 'https://propfirmmatch.com/prop-firms/goat-funded-trader/challenges?page=5', 'https://propfirmmatch.com/prop-firms/hola-prime/challenges', 'https://propfirmmatch.com/prop-firms/hola-prime/challenges?page=2', 'https://propfirmmatch.com/prop-firms/hola-prime/challenges?page=3', 'https://propfirmmatch.com/prop-firms/hola-prime/challenges?page=4', 'https://propfirmmatch.com/prop-firms/hola-prime/challenges?page=5', 'https://propfirmmatch.com/prop-firms/ment-funding/challenges', 'https://propfirmmatch.com/prop-firms/ment-funding/challenges?page=2', 'https://propfirmmatch.com/prop-firms/ment-funding/challenges?page=3', 'https://propfirmmatch.com/prop-firms/ment-funding/challenges?page=4', 'https://propfirmmatch.com/prop-firms/ment-funding/challenges?page=5', 'https://propfirmmatch.com/prop-firms/propxp/challenges', 'https://propfirmmatch.com/prop-firms/propxp/challenges?page=2', 'https://propfirmmatch.com/prop-firms/propxp/challenges?page=3', 'https://propfirmmatch.com/prop-firms/propxp/challenges?page=4', 'https://propfirmmatch.com/prop-firms/propxp/challenges?page=5', 'https://propfirmmatch.com/prop-firms/the5ers/challenges', 'https://propfirmmatch.com/prop-firms/the5ers/challenges?page=2', 'https://propfirmmatch.com/prop-firms/the5ers/challenges?page=3', 'https://propfirmmatch.com/prop-firms/the5ers/challenges?page=4', 'https://propfirmmatch.com/prop-firms/the5ers/challenges?page=5', 'https://propfirmmatch.com/prop-firms/tradeify-fx/challenges', 'https://propfirmmatch.com/prop-firms/tradeify-fx/challenges?page=2', 'https://propfirmmatch.com/prop-firms/tradeify-fx/challenges?page=3', 'https://propfirmmatch.com/prop-firms/tradeify-fx/challenges?page=4', 'https://propfirmmatch.com/prop-firms/tradeify-fx/challenges?page=5', 'https://propfirmmatch.com/prop-firms/wsfunded/challenges', 'https://propfirmmatch.com/prop-firms/wsfunded/challenges?page=2', 'https://propfirmmatch.com/prop-firms/wsfunded/challenges?page=3', 'https://propfirmmatch.com/prop-firms/wsfunded/challenges?page=4', 'https://propfirmmatch.com/prop-firms/wsfunded/challenges?page=5', 'https://propfirmmatch.com/prop-firms/the-funded-way/challenges', 'https://propfirmmatch.com/prop-firms/the-funded-way/challenges?page=2', 'https://propfirmmatch.com/prop-firms/the-funded-way/challenges?page=3', 'https://propfirmmatch.com/prop-firms/the-funded-way/challenges?page=4', 'https://propfirmmatch.com/prop-firms/the-funded-way/challenges?page=5', 'https://propfirmmatch.com/prop-firms/monevis/challenges', 'https://propfirmmatch.com/prop-firms/monevis/challenges?page=2', 'https://propfirmmatch.com/prop-firms/monevis/challenges?page=3', 'https://propfirmmatch.com/prop-firms/monevis/challenges?page=4', 'https://propfirmmatch.com/prop-firms/monevis/challenges?page=5', 'https://propfirmmatch.com/prop-firms/funded-squad/challenges', 'https://propfirmmatch.com/prop-firms/funded-squad/challenges?page=2', 'https://propfirmmatch.com/prop-firms/funded-squad/challenges?page=3', 'https://propfirmmatch.com/prop-firms/funded-squad/challenges?page=4', 'https://propfirmmatch.com/prop-firms/funded-squad/challenges?page=5', 'https://propfirmmatch.com/prop-firms/funderpro/challenges', 'https://propfirmmatch.com/prop-firms/funderpro/challenges?page=2', 'https://propfirmmatch.com/prop-firms/funderpro/challenges?page=3', 'https://propfirmmatch.com/prop-firms/funderpro/challenges?page=4', 'https://propfirmmatch.com/prop-firms/funderpro/challenges?page=5', 'https://propfirmmatch.com/prop-firms/pipfarm/challenges', 'https://propfirmmatch.com/prop-firms/pipfarm/challenges?page=2', 'https://propfirmmatch.com/prop-firms/pipfarm/challenges?page=3', 'https://propfirmmatch.com/prop-firms/pipfarm/challenges?page=4', 'https://propfirmmatch.com/prop-firms/pipfarm/challenges?page=5', 'https://propfirmmatch.com/prop-firms/atlas-funded/challenges', 'https://propfirmmatch.com/prop-firms/atlas-funded/challenges?page=2', 'https://propfirmmatch.com/prop-firms/atlas-funded/challenges?page=3', 'https://propfirmmatch.com/prop-firms/atlas-funded/challenges?page=4', 'https://propfirmmatch.com/prop-firms/atlas-funded/challenges?page=5', 'https://propfirmmatch.com/prop-firms/sway-funded/challenges', 'https://propfirmmatch.com/prop-firms/sway-funded/challenges?page=2', 'https://propfirmmatch.com/prop-firms/sway-funded/challenges?page=3', 'https://propfirmmatch.com/prop-firms/sway-funded/challenges?page=4', 'https://propfirmmatch.com/prop-firms/sway-funded/challenges?page=5', 'https://propfirmmatch.com/prop-firms/leveraged/challenges', 'https://propfirmmatch.com/prop-firms/leveraged/challenges?page=2', 'https://propfirmmatch.com/prop-firms/leveraged/challenges?page=3', 'https://propfirmmatch.com/prop-firms/leveraged/challenges?page=4', 'https://propfirmmatch.com/prop-firms/leveraged/challenges?page=5', 'https://propfirmmatch.com/prop-firms/legends-trading/challenges', 'https://propfirmmatch.com/prop-firms/legends-trading/challenges?page=2', 'https://propfirmmatch.com/prop-firms/legends-trading/challenges?page=3', 'https://propfirmmatch.com/prop-firms/legends-trading/challenges?page=4', 'https://propfirmmatch.com/prop-firms/legends-trading/challenges?page=5'], ()),
    "cfd52": (['https://propfirmmatch.com/prop-firms/atmos-funded/challenges', 'https://propfirmmatch.com/prop-firms/tradeify-fx/challenges', 'https://propfirmmatch.com/prop-firms/rzr-funded/challenges', 'https://propfirmmatch.com/prop-firms/hola-prime/challenges', 'https://propfirmmatch.com/prop-firms/crypto-fund-trader/challenges', 'https://propfirmmatch.com/prop-firms/top-one-trader/challenges', 'https://propfirmmatch.com/prop-firm-challenges/atmos-funded-nova-1-step-100k', 'https://propfirmmatch.com/prop-firm-challenges/atmos-funded-instant-funding-instant-100k', 'https://propfirmmatch.com/prop-firm-challenges/tradeify-fx-2-step-lite-100k', 'https://propfirmmatch.com/prop-firm-challenges/tradeify-fx-2-step-classic-100k', 'https://propfirmmatch.com/prop-firm-challenges/tradeify-fx-direct-instant-funding-100k', 'https://propfirmmatch.com/prop-firms/rzr-funded#restricted-countries', 'https://propfirmmatch.com/prop-firms/hola-prime#restricted-countries', 'https://help.tradeifyfx.co/en/articles/16976062-the-live-program', 'https://help.tradeifyfx.co/en/articles/16976076-trading-rules-overview', 'https://help.tradeifyfx.co/en/', 'https://tradeifyfx.co/', 'https://help.atmosfunded.com/en/articles/10109079-anti-gambling-policy', 'https://help.atmosfunded.com/en/collections', 'https://atmosfunded.com/nova', 'https://atmosfunded.com/2-step', 'https://hantectrader.com/'], ()),
    "cfd51": (['https://atmosfunded.com/', 'https://help.atmosfunded.com/en/', 'https://help.atmosfunded.com/en/articles/12381281-what-are-prohibited-strategies', 'https://tradeify.co/fx', 'https://tradeifyfx.com/', 'https://help.tradeify.co/', 'https://toponetrader.com/faq', 'https://toponetrader.com/one-step', 'https://toponetrader.com/two-step', 'https://toponetrader.com/terms-and-conditions', 'https://hantectrader.com/compare-challenges', 'https://hantectrader.com/rules', 'https://hantectrader.com/faq', 'https://rebelsfunding.com/programs', 'https://rebelsfunding.com/faq', 'https://rebelsfunding.com/terms-and-conditions', 'https://holaprime.com/', 'https://holaprime.com/pricing', 'https://help.holaprime.com/', 'https://cryptofundtrader.com/', 'https://evercrestfunding.com/', 'https://propxp.com/', 'https://propfirmmatch.com/prop-firms/atmos-funded', 'https://propfirmmatch.com/prop-firms/tradeify-fx', 'https://propfirmmatch.com/prop-firms/top-one-trader', 'https://propfirmmatch.com/prop-firms/rzr-funded', 'https://propfirmmatch.com/prop-firms/hola-prime', 'https://propfirmmatch.com/prop-firms/instant-funding', 'https://propfirmmatch.com/prop-firms/atmos-funded?tab=warnings', 'https://propfirmmatch.com/prop-firms/tradeify-fx?tab=warnings', 'https://propfirmmatch.com/prop-firms/top-one-trader?tab=warnings', 'https://propfirmmatch.com/prop-firms/rzr-funded?tab=warnings', 'https://propfirmstats.com/prop-firms/atmos-funded', 'https://propfirmstats.com/prop-firms/top-one-trader', 'https://propfirmstats.com/prop-firms/rebels-funding', 'https://propfirmstats.com/prop-firms/hola-prime'], ()),
    "cfd50": (['https://wsfunded.com/', 'https://wsfunded.com/faq', 'https://wsfunded.com/terms-and-conditions', 'https://www.monevis.com/', 'https://help.monevis.com/en/', 'https://mentfunding.com/', 'https://mentfunding.com/faq', 'https://mentfunding.com/terms-of-service', 'https://fundedsquad.com/1-step', 'https://fundedsquad.com/faq', 'https://goatfundedtrader.com/', 'https://help.goatfundedtrader.com/compare-models.html', 'https://help.goatfundedtrader.com/rewards.html', 'https://www.thetradingpit.com/', 'https://www.thetradingpit.com/cfd', 'https://www.thetradingpit.com/pricing', 'https://help.thetradingpit.com/', 'https://holaprime.com/', 'https://holaprime.com/faq', 'https://brightfunded.com/1-step', 'https://brightfunded.com/2-step', 'https://help.brightfunded.com/en/articles/18450320', 'https://qtfunded.com/', 'https://qtfunded.com/faq', 'https://instantfunding.com/', 'https://instantfunding.com/help', 'https://fundedfolk.com/', 'https://hantectrader.com/', 'https://toponetrader.com/', 'https://rebelsfunding.com/', 'https://monetafunded.com/', 'https://fundingpips.com/', 'https://fxify.com/', 'https://propfirmmatch.com/prop-firm-challenges', 'https://propfirmmatch.com/best-prop-firms', 'https://propfirmmatch.com/instant-funding-prop-firms', 'https://propfirmmatch.com/prop-firm-rules', 'https://propfirmmatch.com/prop-firm-rules?page=2', 'https://propfirmmatch.com/prop-firm-rules?page=3', 'https://propfirmstats.com/payout-statistics', 'https://propfirmstats.com/countries/malaysia', 'https://propfirmstats.com/vps-vpn-ea-rules'], ("help.monevis.com/en/articles", "help.thetradingpit.com")),
    "inst48": (['https://help.thefundedway.com/en/articles/12018524', 'https://help.thefundedway.com/en/articles/12019093', 'https://help.thefundedway.com/en/articles/12019809', 'https://help.thefundedway.com/en/articles/12019853', 'https://help.thefundedway.com/en/articles/12019909', 'https://help.thefundedway.com/en/articles/12019996', 'https://help.thefundedway.com/en/articles/12020025', 'https://help.thefundedway.com/en/articles/12020116', 'https://help.thefundedway.com/en/articles/12020220', 'https://help.thefundedway.com/en/articles/12020230', 'https://help.thefundedway.com/en/articles/12020238', 'https://help.thefundedway.com/en/articles/12020248', 'https://help.thefundedway.com/en/articles/12318719', 'https://help.thefundedway.com/en/articles/12321935', 'https://help.thefundedway.com/en/articles/12323811', 'https://help.thefundedway.com/en/articles/12333179', 'https://help.thefundedway.com/en/articles/12451465', 'https://help.thefundedway.com/en/articles/12461431', 'https://help.thefundedway.com/en/articles/12461565', 'https://help.thefundedway.com/en/articles/12461640', 'https://help.thefundedway.com/en/articles/12461736', 'https://help.thefundedway.com/en/articles/12461845', 'https://help.thefundedway.com/en/articles/12555479', 'https://help.thefundedway.com/en/articles/12793371', 'https://help.thefundedway.com/en/articles/12793403', 'https://help.thefundedway.com/en/articles/12793410', 'https://help.thefundedway.com/en/articles/12793419', 'https://help.thefundedway.com/en/articles/12793435', 'https://help.thefundedway.com/en/articles/12793442', 'https://help.thefundedway.com/en/articles/12793447', 'https://help.thefundedway.com/en/articles/12793499', 'https://help.thefundedway.com/en/articles/12793522', 'https://help.thefundedway.com/en/articles/12817972', 'https://help.thefundedway.com/en/articles/12903560', 'https://help.thefundedway.com/en/articles/12903576', 'https://help.thefundedway.com/en/articles/12903600', 'https://help.thefundedway.com/en/articles/12903626', 'https://help.thefundedway.com/en/articles/12903650', 'https://help.thefundedway.com/en/articles/12971016', 'https://help.thefundedway.com/en/articles/12994301', 'https://help.thefundedway.com/en/articles/13007367', 'https://help.thefundedway.com/en/articles/13024387', 'https://help.thefundedway.com/en/articles/15895083', 'https://help.thefundedway.com/en/articles/15914005', 'https://help.thefundedway.com/en/articles/16136260', 'https://help.thefundedway.com/en/articles/17439098', 'https://audacity.capital/prohibited-trading-practices/', 'https://audacity.capital/funded-trader-program/', 'https://audacity.capital/faq/', 'https://www.blueguardian.com/instant-funding', 'https://help.blueguardian.com/en/', 'https://blueguardian.com/trading-rules', 'https://swayfunded.com/instant-funding', 'https://swayfunded.com/rules'], ()),
    "inst47": (['https://thefundedway.com/terms-conditions/', 'https://thefundedway.com/kyc-aml-policy/', 'https://thefundedway.com/programs/', 'https://help.thefundedway.com/en', 'https://thefundedway.com/the-funded-way-hedging-rules/', 'https://thefundedway.com/the-funded-way-account-breach-what-happens-next/', 'https://thefundedway.com/the-funded-way-instant-account-sizes/', 'https://thefundedway.com/faq#/article/12018524?lang=en', 'https://thefundedway.com/faq#/article/12019093?lang=en', 'https://thefundedway.com/faq#/article/12019809?lang=en', 'https://thefundedway.com/faq#/article/12019853?lang=en', 'https://thefundedway.com/faq#/article/12019909?lang=en', 'https://thefundedway.com/faq#/article/12019996?lang=en', 'https://thefundedway.com/faq#/article/12020025?lang=en', 'https://thefundedway.com/faq#/article/12020116?lang=en', 'https://thefundedway.com/faq#/article/12020220?lang=en', 'https://thefundedway.com/faq#/article/12020230?lang=en', 'https://thefundedway.com/faq#/article/12020238?lang=en', 'https://thefundedway.com/faq#/article/12020248?lang=en', 'https://thefundedway.com/faq#/article/12318719?lang=en', 'https://thefundedway.com/faq#/article/12321935?lang=en', 'https://thefundedway.com/faq#/article/12323811?lang=en', 'https://thefundedway.com/faq#/article/12333179?lang=en', 'https://thefundedway.com/faq#/article/12451465?lang=en', 'https://thefundedway.com/faq#/article/12461431?lang=en', 'https://thefundedway.com/faq#/article/12461565?lang=en', 'https://thefundedway.com/faq#/article/12461640?lang=en', 'https://thefundedway.com/faq#/article/12461736?lang=en', 'https://thefundedway.com/faq#/article/12461845?lang=en', 'https://thefundedway.com/faq#/article/12555479?lang=en', 'https://thefundedway.com/faq#/article/12793371?lang=en', 'https://thefundedway.com/faq#/article/12793403?lang=en', 'https://thefundedway.com/faq#/article/12793410?lang=en', 'https://thefundedway.com/faq#/article/12793419?lang=en', 'https://thefundedway.com/faq#/article/12793435?lang=en', 'https://thefundedway.com/faq#/article/12793442?lang=en', 'https://thefundedway.com/faq#/article/12793447?lang=en', 'https://thefundedway.com/faq#/article/12793499?lang=en', 'https://thefundedway.com/faq#/article/12793522?lang=en', 'https://thefundedway.com/faq#/article/12817972?lang=en', 'https://thefundedway.com/faq#/article/12903560?lang=en', 'https://thefundedway.com/faq#/article/12903576?lang=en', 'https://thefundedway.com/faq#/article/12903600?lang=en', 'https://thefundedway.com/faq#/article/12903626?lang=en', 'https://thefundedway.com/faq#/article/12903650?lang=en', 'https://thefundedway.com/faq#/article/12971016?lang=en', 'https://thefundedway.com/faq#/article/12994301?lang=en', 'https://thefundedway.com/faq#/article/13007367?lang=en', 'https://thefundedway.com/faq#/article/13024387?lang=en', 'https://thefundedway.com/faq#/article/15895083?lang=en', 'https://thefundedway.com/faq#/article/15914005?lang=en', 'https://thefundedway.com/faq#/article/16136260?lang=en', 'https://thefundedway.com/faq#/article/17439098?lang=en', 'https://thefundedway.com/faq#/collection/cfd-affiliate?lang=en', 'https://thefundedway.com/faq#/collection/cfd-extras?lang=en', 'https://thefundedway.com/faq#/collection/cfd-payouts?lang=en', 'https://thefundedway.com/faq#/collection/cfd-scaling?lang=en', 'https://thefundedway.com/faq#/collection/cfd-start?lang=en', 'https://thefundedway.com/faq#/collection/cfd-trading?lang=en', 'https://thefundedway.com/faq#/compare?lang=en', 'https://thefundedway.com/faq#/programs/instant?lang=en', 'https://propfirmmatch.com/prop-firms/the-funded-way?tab=warnings', 'https://propfirmmatch.com/prop-firms/sway-funded?tab=warnings', 'https://propfirmmatch.com/prop-firms/evercrest-funding?tab=warnings', 'https://propfirmmatch.com/prop-firms/blue-guardian?tab=warnings', 'https://propfirmmatch.com/prop-firms/propxp?tab=warnings', 'https://propfirmmatch.com/prop-firms/audacity-capital?tab=warnings', 'https://propfirmmatch.com/prop-firms/fxify?tab=warnings', 'https://propfirmmatch.com/unlisted-prop-firms/the-funded-way?tab=warnings', 'https://propfirmmatch.com/unlisted-prop-firms/sway-funded?tab=warnings', 'https://propfirmmatch.com/unlisted-prop-firms/evertrader?tab=warnings'], ()),
    "inst46": (['https://propfirmstats.com/prop-firms/thefundedway', 'https://propfirmstats.com/prop-firms/sway-funded', 'https://propfirmstats.com/prop-firms/evertrader', 'https://propfirmstats.com/prop-firms/tradersyard', 'https://propfirmstats.com/prop-firms/tradingfunds', 'https://propfirmstats.com/prop-firms/funded-trading-plus', 'https://propfirmstats.com/prop-firms/funding-pips', 'https://propfirmstats.com/prop-firms/audacity-capital', 'https://propfirmstats.com/prop-firms/think-capital', 'https://propfirmstats.com/prop-firms/myfundedcapital', 'https://propfirmstats.com/prop-firms/ttt-markets', 'https://propfirmstats.com/prop-firms/tx3-funding-fx', 'https://propfirmstats.com/prop-firms/fundednext', 'https://propfirmstats.com/prop-firms/spiceprop', 'https://propfirmstats.com/prop-firms/icfunded', 'https://propfirmstats.com/prop-firms/fxify', 'https://propfirmstats.com/prop-firms/evercrest-funding', 'https://propfirmstats.com/prop-firms/ifunds', 'https://propfirmstats.com/prop-firms/maven-trading', 'https://propfirmstats.com/prop-firms/ftmo', 'https://propfirmstats.com/countries/malaysia', 'https://propfirmstats.com/vps-vpn-ea-rules', 'https://propfirmstats.com/payout-statistics', 'https://propfirmstats.com/fastest-payouts', 'https://thefundedway.com/', 'https://thefundedway.com/faq', 'https://swayfunded.com/', 'https://swayfunded.com/faq', 'https://evertrader.com/', 'https://evertrader.com/faq', 'https://tradersyard.com/', 'https://www.fundedtradingplus.com/', 'https://www.fundedtradingplus.com/faq', 'https://fundingpips.com/instant-funding', 'https://audacity.capital/', 'https://www.thinkcapital.com/', 'https://myfundedcapital.com/', 'https://tttmarkets.com/', 'https://tx3funding.com/', 'https://ftuk.com/', 'https://ftuk.com/instant-funding'], ()),
    "bal40": (['https://audacity.capital/trading-guides/balance-base-drawdown-prop-firms/', 'https://dailyforex.com/forex-brokers/best-forex-brokers/balance-based-drawdown-prop-firms', 'https://fxnx.com/en/blog/unlock-funding-balance-based-dd-prop-firms-2026', 'https://fundedtrading.com/balance-based-drawdown/', 'https://fundedtrading.com/equity-based-drawdown/', 'https://fundedtrading.com/how-prop-firm-drawdown-works/', 'https://fundedtrading.com/prop-firms-for-expert-advisors-ea-trading/', 'https://tradersfundhub.com/blog/balance-based-drawdown-vs-equity-based-drawdown', 'https://intercom.help/SeacrestFunded/en/articles/12651316-what-is-floating-loss-and-how-does-it-impact-your-drawdown-limits', 'https://intercom.help/funding-your-trades/en/articles/14430329-instant-funding-prime', 'https://fundedtradermarkets.com/prop-firm-static-drawdown', 'https://coincodecap.com/best-prop-firms-with-static-drawdown', 'https://propfirmmatch.com/prop-firm-rules', 'https://propfirmmatch.com/prop-firm-rules?page=2', 'https://www.mql5.com/en/blogs/post/772232', 'https://myforexfirms.com/blogs/how-drawdown-rules-actually-work-across-top-prop-firms', 'https://propfirmmap.com/blog/understanding-prop-firm-drawdown-rules-complete-guide-2026'], ()),
    "inst39": (['https://www.blueguardian.com/', 'https://www.blueguardian.com/faq', 'https://www.blueguardian.com/pricing', 'https://www.blueguardian.com/terms-and-conditions', 'https://help.blueguardian.com/', 'https://ofpfunding.com/', 'https://ofpfunding.com/faq/', 'https://ofpfunding.com/instant-funding/', 'https://ofpfunding.com/terms-and-conditions/', 'https://propxp.com/', 'https://propxp.com/faq', 'https://propxp.com/instant-funding', 'https://ifunds.com/', 'https://ifunds.com/faq/', 'https://ifunds.com/instant-funding/', 'https://propfirmstats.com/firms/blue-guardian', 'https://propfirmstats.com/firms/ofp', 'https://propfirmstats.com/firms/propxp', 'https://propfirmstats.com/firms/ifunds'], ()),
    "inst38": (['https://propfirmstats.com/instant-funding', 'https://fundedtrading.com/best-instant-funding-prop-firms/', 'https://track360.io/blog/best-instant-funding-prop-firms-2026-no-challenge-comparison', 'https://www.holoforex.com/blogs/best-instant-funding-prop-firms', 'https://www.luxalgo.com/blog/instant-funding-prop-firms-2025/', 'https://citytradersimperium.com/instant-funding/', 'https://citytradersimperium.com/faq/', 'https://citytradersimperium.com/terms-and-conditions/', 'https://fundyourfx.com/', 'https://fundyourfx.com/faq/', 'https://sureleveragefunding.com/', 'https://sureleveragefunding.com/faq/', 'https://www.blueguardian.com/', 'https://www.blueguardian.com/instant-funding', 'https://fxify.com/instant-funding/', 'https://fxify.com/faq/', 'https://instantfunding.com/', 'https://instantfunding.com/faq/', 'https://vantatrading.io/pricing', 'https://vantatrading.io/faq'], ()),
    "cryoff37": (['https://vantatrading.io/', 'https://vantatrading.io/rules', 'https://vantatrading.io/faq', 'https://vantatrading.io/terms', 'https://vantatrading.io/pricing', 'https://docs.vantatrading.io/', 'https://myfundedperpetuals.com/terms', 'https://myfundedperpetuals.com/terms-of-use', 'https://myfundedperpetuals.com/challenges', 'https://myfundedperpetuals.com/markets', 'https://velotrade.com/restricted-countries', 'https://velotrade.com/instruments', 'https://velotrade.com/payouts', 'https://www.propr.xyz/developers', 'https://docs.propr.xyz/', 'https://e8markets.com/perpetuals', 'https://help.e8markets.com/en/', 'https://www.hyrotrader.com/faq/rules/'], ()),
    "cryoff36": (['https://www.propr.xyz/rules', 'https://www.propr.xyz/faq', 'https://www.propr.xyz/funded-terms', 'https://www.propr.xyz/terms', 'https://www.propr.xyz/universe', 'https://www.propr.xyz/developers', 'https://www.propr.xyz/changelog', 'https://www.propr.xyz/max', 'https://help.e8markets.com/en/articles/6929927-trading-policies-and-prohibited-trading-strategies', 'https://e8markets.com/', 'https://next.vestmarkets.com/prop-terms-of-service', 'https://docs.vestmarkets.com/trading/multi-account-trading', 'https://myfundedperpetuals.com/', 'https://myfundedperpetuals.com/faq', 'https://www.breakoutprop.com/', 'https://breakoutprop.com/symbols', 'https://intercom.help/breakoutprop/en/articles/11647201-what-trading-practices-are-prohibited-in-my-funded-account', 'https://www.sizeprop.com/our-rules', 'https://www.sizeprop.com/tos', 'https://www.hyrotrader.com/trading-rules/', 'https://www.hyrotrader.com/terms-and-conditions/', 'https://www.hyrotrader.com/trading-platforms/', 'https://velotrade.com/rules', 'https://velotrade.com/indices', 'https://velotrade.com/stocks', 'https://velotrade.com/api-access', 'https://velotrade.com/terms', 'https://velotrade.com/faq', 'https://velotrade.com/challenges', 'https://velotrade.com/blog/eod-trailing-vs-tick-by-tick-drawdown', 'https://cryptofundtrader.com/faq/', 'https://tradethepool.com/program-terms/', 'https://tradethepool.com/the-program/', 'https://tradethepool.com/terms-and-conditions/', 'https://tradethepool.com/funded-phase/', 'https://tradethepool.com/markets/', 'https://tradethepool.com/ai/ai-trading-bots-on-funded-accounts/', 'https://mubite.com/', 'https://www.fxempire.com/prop-firms/100xclub', 'https://blog.kraken.com/news/kraken-acquires-breakout'], ()),
    "cry35": (['https://propfirmmatch.com/perpetuals?tab=all', 'https://propfirmmatch.com/perpetuals/prop-firm-rules', 'https://propfirmmatch.com/llms.txt', 'https://propfirmmatch.com/crypto/prop-firm-lists/countries/united-states/challenges/eod-drawdown', 'https://propfirmmatch.com/crypto/blog/best-funded-stock-trading-accounts', 'https://edgeable.app/perpetuals/perp-prop-firms/', 'https://www.hyrotrader.com/blog/prop-firms-that-allow-bots/', 'https://www.hyrotrader.com/blog/hyperliquid-prop-firms/', 'https://velotrade.com/llms.txt', 'https://velotrade.com/blog/best-crypto-prop-firms-algo-traders', 'https://velotrade.com/blog/crypto-prop-firm-rules-explained', 'https://roya-trading.com/blog/best-prop-firm-trading-bots-api/', 'https://fundedtrading.com/propfirm/propr/', 'https://damnpropfirms.com/firm/hypernova/', 'https://damnpropfirms.com/perpetual-futures-prop-firms/hypernova/', 'https://defiprime.com/onchain-prop-firms', 'https://www.coingecko.com/learn/best-crypto-prop-firms', 'https://www.fxempire.com/prop-firms/best/stocks', 'https://www.fortraders.com/blog/best-prop-firm-for-stock-trading', 'https://www.babypips.com/prop-firms/directory', 'https://thegodfunded.com/en/firms/bungee/', 'https://www.sizeprop.com/blog/algorithmic-trading-prop-firm', 'https://www.eltraderfinanciado.com/en/perps/faq', 'https://propr.xyz/', 'https://www.tradethepool.com/', 'https://www.tradethepool.com/faq/'], ()),
    "dir34": (['https://fundedprogramfinder.com/futures-prop-firms-list/', 'https://fundedprogramfinder.com/price-lists/', 'https://fundedprogramfinder.com/prop-firms/', 'https://propfirmprice.com/', 'https://bestprops.com/compare/futures/', 'https://bestprops.com/best-futures-prop-firms/', 'https://bestprops.com/cheapest-futures-prop-firms/', 'https://bestprops.com/prop-firms/', 'https://spicyfutures.com/compare/', 'https://spicyfutures.com/prop-firm-reviews/', 'https://www.financemagnates.com/tag/prop-firms/', 'https://www.financemagnates.com/forex/', 'https://tradeinformer.com/broker-news', 'https://www.eltraderfinanciado.com/en/news'], ()),
    "lucart33": (['https://support.lucidtrading.com/en/articles/16558826-new-live-structure', 'https://support.lucidtrading.com/en/articles/15245873-live-scaling-plan', 'https://support.lucidtrading.com/en/articles/13425130-legacy-live-structure', 'https://support.lucidtrading.com/en/articles/13424914-lucidflex-live-legacy', 'https://support.lucidtrading.com/en/articles/17327076-new-lucidmaxx-program', 'https://support.lucidtrading.com/en/articles/12945790-lucidflex-evaluation-account', 'https://support.lucidtrading.com/en/articles/12945795-lucidflex-funded-account', 'https://support.lucidtrading.com/en/articles/12945796-lucidflex-payouts', 'https://support.lucidtrading.com/en/articles/12945805-lucidflex-consistency-percentage', 'https://support.lucidtrading.com/en/articles/12945808-lucidflex-scaling-plan', 'https://support.lucidtrading.com/en/articles/12945815-lucidflex-drawdown', 'https://support.lucidtrading.com/en/articles/16226050-lucidflex-customization', 'https://support.lucidtrading.com/en/articles/11404617-maximum-number-of-accounts', 'https://support.lucidtrading.com/en/articles/11404728-other-trading-activities', 'https://support.lucidtrading.com/en/articles/11404620-simulated-account-fees'], ()),
    "lucmaxx32": (['https://support.lucidtrading.com/sitemap.xml', 'https://support.lucidtrading.com/en/', 'https://support.lucidtrading.com/en/collections', 'https://lucidtrading.com/', 'https://lucidtrading.com/pricing', 'https://lucidtrading.com/faq', 'https://spicyfutures.com/lucidmaxx-explained/', 'https://bestprops.com/lucid-trading-live-account-lucidmaxx/', 'https://fundedprogramfinder.com/lucid-live-bonus-maxx-update/', 'https://thedefiant.io/news/markets/lucid-trading-rolls-out-major-live-program-overhaul-and-launches-lucidmaxx'], ()),
    "revnews31": (['https://www.financemagnates.com/forex/tft-founder-closes-futures-prop-firm-turns-to-prediction-markets/', 'https://fundedtruth.com/prop-firm-news/rev-one-trading-shuts-down-founder-cites-platform-problems-and-exits-for-prediction-markets/', 'https://traderpayout.com/prop-firm-news/rev-one-trading-shutdown-founder-history', 'https://www.fxbrokertrust.com/insights/tft-founder-shuts-rev-one-trading-citing-platform-limits', 'https://propfirmtrading.net/graveyard', 'https://revonetrading.com/', 'https://revonetrading.com/pricing', 'https://revonetrading.com/blog', 'https://revonetrading.com/newsletter', 'https://www.trustpilot.com/review/revonetrading.com', 'https://www.trustpilot.com/review/revonetrading.com?page=2', 'https://vettedpropfirms.com/rev-one-trading-review/'], ()),
    "ts30": (['https://tradeshield.com/', 'https://tradeshield.com/pricing', 'https://tradeshield.com/rules', 'https://tradeshield.com/faq', 'https://tradeshield.com/terms', 'https://tradeshield.com/terms-of-service', 'https://www.swissfirmup.com/', 'https://swissfirmup.com/rules', 'https://www.blackarrowtrading.com/en/help', 'https://help.blackarrowtrading.com/', 'https://www.blackarrowtrading.com/en/strategy-builder', 'https://www.blackarrowtrading.com/en/automation'], ()),
    "nfli2": (["https://flicapital.com/", "https://flicapital.com/tickblaze.html", "https://flicapital.com/terms.html", "https://dashboard.flicapital.com/challenges", "https://dashboard.flicapital.com/en/challenges/purchase?planid=124&category=35"], ()),
}
RAW_ALWAYS = {"cfd59", "cfd58", "cfd57", "cfd56a", "cfd56b", "cfd56c", "cfd55", "cfd54", "cfd53", "cfd52", "cfd51", "cfd49", "cfd50", "inst48", "inst47", "inst46", "ofp44", "ofp43", "ofp42p", "ofp42c", "ofp41", "bal40", "inst39", "inst38", "cryoff37", "cryoff36", "cry35", "dir34", "lucart33", "lucmaxx32", "revnews31", "ts30", "cme29", "ptz28", "rev27", "off26", "ptz25", "dir24", "dir23", "hum22", "pst22", "pst22p", "humble21", "humble21p", "pst21", "unver20", "phidias2", "ps10new18", "nlegends4", "nlegends3p", "nlegends", "plat14", "ntpath2", "nice", "ntpath", "nsparrow", "nvertex", "ndojo", "nkingdom", "nnetrico", "gemrep", "nfhero3", "ps10ftmo3", "nwinb2", "n18th2", "nfli2", "ps10elev100", "ps10apex2", "phoenixfaq", "bulenoxfaq", "propshopfaq", "bluskyfaq", "bulenoxhelp", "propshopexp", "bluskyrules",
              "bulenoxhelp2", "propshopjs"}
#: Keys whose pages hide answers behind click-to-expand items: every collapsed item is opened before the text is read.
EXPAND = {"cfd59", "cfd58", "cfd55", "cfd54", "cfd52", "cfd51", "ofp44", "ofp43", "ofp41", "bal40", "inst39", "inst38", "cryoff37", "cryoff36", "cry35", "dir34", "lucart33", "lucmaxx32", "revnews31", "ts30", "rev27", "off26", "pst22", "humble21", "humble21p", "pst21", "unver20", "phidias2", "nlegends", "ntpath2", "nice", "ntpath", "nsparrow", "nvertex", "ndojo", "nkingdom", "nnetrico", "gemrep", "nfhero3", "ps10ftmo3", "nwinb2", "n18th2", "nfli2", "ps10apex2", "ps10ftmo", "ps10tradeify", "ps10apex", "bulenoxhelp", "propshopexp", "bulenoxexp", "propshopexp2", "elevate2", "dayone2", "ftmofut2", "livox2", "wild2"}
#: Keys whose pages show a plan only after a toggle is clicked: each label is clicked and the page read again.
CLICK = {"cfd57": ['~Choose a model', '~Instant models', '~HERO', '~Rules', '~Trading days and consistency', '~Rewards', '~Rewards and payouts'], "cfd56a": ['~Instant Pro', '~How many accounts can I manage', '~Which countries are not eligible', '~Can I use EAs/cBots', '~What is floating loss', '~What strategies are NOT permitted', '~How can I request my payout', '~Wall Street ULTRA', '~Wall Street CLASSIC', '~Wall Street RAPID'], "cfd56b": ['~INSTANT', '!$100K'], "cfd56c": ['~Choose a model', '~Rules', '~Consistency rule', '~Payouts'], "cfd52": ["~1 Step", "~2 Step", "~3 Step", "!$100k"], "ofp44": ['~Instant Plus', '~2. Trading Rules', '~3. Prohibited Trading Strategies', '~4. Instruments and Leverage', '~6. Payouts', '~8. Accounts Merging', '~10. Inactivity', '~11. IP Address'], "ofp43": ["!Plus", "!$100,000", "!80%"], "ofp42p": ["!Plus", "!$100,000", "!80%"], "ofp42c": ["!Classic", "!$100,000", "!80%"], "ofp41": ["!$100,000", "!100%", "!5%", "~Instant", "!$100,000"], "pst22p": ["!50K"], "humble21": ['~Everything You Need To Know', '~What is the Standard Path', '~What is the Express Path', '~What is the Instant Funding Path', '~Payout Information', '~What are the Activation Fee', '~Payout Requests & Information', '~Prohibited Trading Practices', '~Is account sharing allowed', '~What is the EOD Trailing Drawdown', '~Understanding the Trailing Threshold', '~Consistency Rule', '~Standard Performance Account Trading Rules', '~Trader Verification Process', '~Platforms, Exchanges', '~Accounts Management'], "pst21": ['~What can fail my account', '~How does Futures drawdown work', '~What does each plan cost', '~When can I request my first Futures payout', '~What happens to my Futures account after a payout', '~When can I make later Futures payout', '~What consistency applies', '~How much Futures allocation', '~What news-event rule', '~Which Futures bundles', '~Which plan fits me'], "gemrep": ["Continue"], "ntpath2": ["~Futures 6 plans", "~One Step Basecamp", "!$50K", "~Two Step Trailhead", "!$50K", "~One Step Summit", "!$50K", "~Funded Futures", "!$50K"], "ps10elev100": ["~100K", "~$100K", "~150K", "~$150K", "~Atlas"], "ps10atlas": ["Atlas", "No Activation Fee", "Standard"], "tradedayeod": ["End Of Day", "End of Day", "Fast Pass", "Quick Pay", "Rithmic", "Tradovate"],
         "elevate2": ["Atlas", "No Activation Fee", "$100K"]}
KW = re.compile(r"faq|rule|term|polic|prohib|automat|bot|algo|copy|countr|restrict|plan|pricing|challenge|evaluat|funded|"
                r"payout|drawdown|news|consisten|platform|ninja|tradovate|rithmic|commission|fee|ip|vps|account|article|"
                r"collection|help|support|futures|legal|scaling|contract|inactiv", re.IGNORECASE)
PER_FIRM = 45
WAIT = "networkidle"  # set to "domcontentloaded" by 'wait:dom' in the request file (sites that never go idle)
PAUSE = 0.0           # seconds between pages, set by 'pause:N' (sites that rate-limit)


def grab(browser, url, raw=False, expand=False, clicks=()):
    page = browser.new_page(user_agent="Mozilla/5.0 (research script; public pages only)")
    try:
        r = page.goto(url, wait_until=WAIT, timeout=60000)
        page.wait_for_timeout(4000 if WAIT != "networkidle" else 1500)
        extra = []
        for label in clicks:
            try:
                if label.startswith("!"):   # exact text, first VISIBLE match (size toggles repeated in hidden cards)
                    page.locator(f'text="{label[1:]}" >> visible=true').first.click(timeout=3000)
                elif label.startswith("~"):   # loose match: any element whose text contains the label
                    page.get_by_text(label[1:], exact=False).first.click(timeout=3000)
                else:
                    page.get_by_text(label, exact=True).first.click(timeout=3000)
                page.wait_for_timeout(1200)
                extra.append(f"[CLICKED {label}]\n" + page.inner_text("body"))
            except Exception:  # noqa: BLE001, S112
                extra.append(f"[CLICK FAILED {label}]")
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
        if clicks:   # apps that load in frames after a click (e.g. a shared Gemini Canvas): wait, then read every frame
            page.wait_for_timeout(10000)
            for fr in page.frames[1:]:
                try:
                    extra.append(f"[FRAME {fr.url[:120]}]\n" + fr.inner_text("body"))
                    for sub in fr.child_frames:
                        extra.append(f"[SUBFRAME {sub.url[:120]}]\n" + sub.inner_text("body"))
                except Exception:  # noqa: BLE001, S112
                    continue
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
                d = grab(b, u, firm in RAW_ALWAYS, firm in EXPAND, CLICK.get(firm, ()))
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
