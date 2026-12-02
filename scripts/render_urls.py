"""Render the public URLs listed in .github/render_urls_request.txt (one per line, '#' comments) with a headless browser on
GitHub Actions; keep text, links and, for short pages, raw HTML. Output: data/public/render_<tag>.json.gz, where <tag> is
the first line's '# tag: NAME'. Public pages only, no login; a blocked page is recorded as blocked.

    uv run --with playwright python scripts/render_urls.py
"""
from __future__ import annotations

import gzip
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
REQ = ROOT / ".github" / "render_urls_request.txt"


def main() -> int:
    lines = REQ.read_text().splitlines()
    tag = next((re.sub(r"\W+", "_", l.split("tag:", 1)[1].strip()) for l in lines if "tag:" in l), "misc")
    urls = [l.strip() for l in lines if l.strip().startswith("http")]
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(user_agent="Mozilla/5.0 (research script; public pages only)")
        for u in urls:
            try:
                r = page.goto(u, wait_until="networkidle", timeout=45000)
                page.wait_for_timeout(2500)
                for _ in range(6):
                    page.mouse.wheel(0, 5000)
                    page.wait_for_timeout(600)
                txt = page.inner_text("body")[:120000]
                links = page.eval_on_selector_all("a[href]", "els => els.map(e => e.href)")
                d = {"status": r.status if r else None, "text": txt, "links": sorted(set(links))[:1500]}
                if len(txt) < 3000:
                    d["raw"] = page.content()[:2000000]
            except Exception as exc:  # noqa: BLE001
                d = {"status": f"error: {exc.__class__.__name__}", "text": "", "links": []}
            out[u] = d
            print(f"{u}: {d['status']}, text {len(d['text'])}, links {len(d['links'])}", flush=True)
        b.close()
    path = ROOT / "data" / "public" / f"render_{tag}.json.gz"
    path.write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"wrote {path.name}: {len(out)} pages")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
