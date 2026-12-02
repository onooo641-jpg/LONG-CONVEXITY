"""#860 Stage 0: render the script-loaded official pages of IQ Capital (rulebook items, plan comparison, help centre) and
Finotive Futures (help-centre articles). Public pages only, no login; a page that blocks automated browsers is recorded.

    uv run --with playwright python scripts/prop6_render.py
"""
from __future__ import annotations

import gzip
import json
import re
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parent.parent / "data" / "public" / "prop6_render.json.gz"
RULEBOOK = "https://iqcapital.io/general-rules"
PAGES = ["https://iqcapital.io/futures", "https://iqcapital.io/pricing", "https://iqcapital.io/terms-of-use",
         "https://help.finotivefutures.com/en", "https://finotivefutures.com/"]
FIN_COLL = [f"https://help.finotivefutures.com/en/collections/{c}" for c in
            ("1-getting-started", "2-fees-payments-and-payout-methods", "3-1-step-challenge", "4-instant-account",
             "5-trading-rules-and-guidelines", "6-payout-information", "7-path-to-live")]
HELP = re.compile(r"(help|support|faq|articles?|collections?)", re.I)


def grab(page, url, wait=2500):
    try:
        r = page.goto(url, wait_until="networkidle", timeout=45000)
        page.wait_for_timeout(wait)
        txt = page.inner_text("body")[:60000]
        links = page.eval_on_selector_all("a[href]", "els => els.map(e => e.href)")
        return {"status": r.status if r else None, "text": txt, "links": sorted(set(links))[:400]}
    except Exception as exc:  # noqa: BLE001
        return {"status": f"error: {exc.__class__.__name__}", "text": "", "links": []}


def rulebook(page):
    """Click every rulebook item (1.01 ... 3.01) and every plan tab, keeping the text shown after each click.
    Also keep the raw HTML (Next.js pages embed their content in script payloads)."""
    out = {}
    d = grab(page, RULEBOOK)
    out[RULEBOOK] = d
    for u in (RULEBOOK, "https://iqcapital.io/futures"):
        try:
            page.goto(u, wait_until="networkidle", timeout=45000)
            out[u + "#raw"] = {"status": 200, "text": page.content()[:3000000], "links": []}
        except Exception as exc:  # noqa: BLE001
            out[u + "#raw"] = {"status": f"error: {exc.__class__.__name__}", "text": "", "links": []}
    page.goto(RULEBOOK, wait_until="networkidle", timeout=45000)
    items = page.get_by_text(re.compile(r"^\s*[1-3]\.\d\d\s"))
    n = items.count()
    print(f"rulebook items: {n}", flush=True)
    for i in range(n):
        try:
            label = items.nth(i).inner_text().strip()[:80]
            items.nth(i).click(timeout=5000)
            page.wait_for_timeout(900)
            # plan tabs inside the item (Core / Rapid / Flex / Instant ...), if any
            tabs = page.locator("button:has-text('Flex'), button:has-text('Core'), button:has-text('Rapid'), "
                                "button:has-text('Instant'), button:has-text('Funded'), button:has-text('Challenge')")
            texts = [page.inner_text("main")[:20000] if page.locator("main").count() else page.inner_text("body")[:20000]]
            for j in range(min(tabs.count(), 12)):
                try:
                    tabs.nth(j).click(timeout=3000)
                    page.wait_for_timeout(500)
                    texts.append(f"[tab {tabs.nth(j).inner_text()[:30]}] " +
                                 (page.inner_text("main")[:20000] if page.locator("main").count() else page.inner_text("body")[:20000]))
                except Exception:  # noqa: BLE001
                    pass
            out[f"{RULEBOOK}#{label}"] = {"status": 200, "text": "\n\n".join(texts), "links": []}
        except Exception as exc:  # noqa: BLE001
            out[f"{RULEBOOK}#item{i}"] = {"status": f"error: {exc.__class__.__name__}", "text": "", "links": []}
    return out


def main() -> int:
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(user_agent="Mozilla/5.0 (research script; public pages only)")
        out.update(rulebook(page))
        for u in PAGES + FIN_COLL:
            out[u] = grab(page, u)
            print(f"{u}: {out[u]['status']}, text {len(out[u]['text'])}", flush=True)
        # follow help-centre article links (both firms)
        arts = set()
        for u, d in list(out.items()):
            for l in d.get("links", []):
                host = urlparse(l).netloc
                if (("finotivefutures" in host or "iqcapital" in host) and HELP.search(l)
                        and l not in out and "#" not in l):
                    arts.add(l)
        for l in sorted(arts)[:160]:
            out[l] = grab(page, l, wait=1500)
            print(f"   {l}: {out[l]['status']}, text {len(out[l]['text'])}", flush=True)
        b.close()
    OUT.write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"wrote {OUT.name}: {len(out)} pages")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
