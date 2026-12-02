"""#803 data probe, rendered (search gate G6): launchpad project pages are JavaScript apps, so a plain fetch sees nothing.
Render them with a headless browser on GitHub Actions and record text + project links; follow up to 15 project pages per
site. Public pages only, no login; a page that blocks automated browsers is recorded as blocked, not worked around.

    uv run --with playwright python scripts/launchpad_render.py
"""
from __future__ import annotations

import gzip
import json
import re
from pathlib import Path
from urllib.parse import urljoin, urlparse

from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parent.parent / "data" / "public" / "launchpad_render.json.gz"
START = ["https://pad.chaingpt.org/", "https://www.polkastarter.com/projects", "https://daomaker.com/",
         "https://app.daomaker.com/", "https://legion.cc/", "https://www.echo.xyz/", "https://www.coinlist.co/",
         "https://ordify.world/", "https://satopad.io/", "https://razrfi.com/"]
PROJ = re.compile(r"(project|ido|sale|pool|sho|launch|offering|token)", re.I)


def grab(page, url):
    try:
        r = page.goto(url, wait_until="networkidle", timeout=45000)
        page.wait_for_timeout(2500)
        for _ in range(4):
            page.mouse.wheel(0, 4000)
            page.wait_for_timeout(700)
        txt = page.inner_text("body")[:30000]
        links = page.eval_on_selector_all("a[href]", "els => els.map(e => e.href)")
        return {"status": r.status if r else None, "text": txt, "links": sorted(set(links))[:300]}
    except Exception as exc:  # noqa: BLE001
        return {"status": f"error: {exc.__class__.__name__}", "text": "", "links": []}


def main() -> int:
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(user_agent="Mozilla/5.0 (research script; public pages only)")
        for u in START:
            d = grab(page, u)
            out[u] = d
            host = urlparse(u).netloc
            proj = [l for l in d["links"] if urlparse(l).netloc.endswith(host.replace("www.", "").replace("app.", ""))
                    and PROJ.search(urlparse(l).path) and l.rstrip("/") != u.rstrip("/")][:15]
            print(f"{u}: {d['status']}, text {len(d['text'])}, project links {len(proj)}", flush=True)
            for l in proj:
                out[l] = grab(page, l)
                print(f"   {l}: {out[l]['status']}, text {len(out[l]['text'])}", flush=True)
        b.close()
    OUT.write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"wrote {OUT.name}: {len(out)} pages")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
