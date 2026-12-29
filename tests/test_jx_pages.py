"""Jx's pages must show the same figures as the runs they come from (rebuild: uv run python -m scripts.jx_table_20261225)."""
from pathlib import Path

import scripts.jx_table_20261225 as T

J = Path(__file__).parent.parent / "00_JX_START_HERE"


def test_pages_match_run():
    t10, t100 = T.table(10), T.table(100)
    assert (len(t10), len(t100)) == (11, 13)
    assert T.md(t10) in (J / "1_DASHBOARD.md").read_text()
    p3 = (J / "3_ALL_FIRMS_ONE_ACCOUNT.md").read_text()
    assert T.md(t10) in p3 and T.md(t100) in p3
    csv = (J / "ALL_15_FIRMS.csv").read_text()
    for x in t10 + t100:
        assert x[0] in csv and x[3] in csv


def test_no_page_is_empty_and_every_link_works():
    """29 Dec: a script emptied two pages by opening them for writing before reading them. Every page must have content and every local link and heading link must exist."""
    import os
    import re
    from pathlib import Path

    folder = Path(__file__).parents[1] / "00_JX_START_HERE"
    pages = {p.name: p.read_text(encoding="utf-8") for p in folder.glob("*.md")}
    assert len(pages) >= 8 and min(map(len, pages.values())) > 500, {k: len(v) for k, v in pages.items()}

    def slug(h):
        h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h.strip().lower())
        return re.sub(r"[^\w\- ]", "", re.sub(r"[`*]", "", h)).replace(" ", "-")

    heads = {k: {slug(h) for h in re.findall(r"^#+ (.*)$", v, re.M)} for k, v in pages.items()}
    bad = []
    for k, v in pages.items():
        for link in re.findall(r"\]\(([^)\s]+)\)", v):
            if link.startswith(("http", "mailto")):
                continue
            path, _, anchor = link.partition("#")
            if path and not os.path.exists(folder / path) or anchor and (path or k) in heads and anchor not in heads[path or k]:
                bad.append((k, link))
    assert not bad, bad
