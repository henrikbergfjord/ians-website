"""Read-only regression check for the two IANS homepages.

Run from any directory with Python 3: python checks/check-home-navigation.py
No network calls, submissions, or third-party packages.
"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import json

ROOT = Path(__file__).resolve().parents[1]
VOID = set("area base br col embed hr img input link meta param source track wbr".split())


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.nodes = []
        self.stack = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        node = (tag, dict(attrs), tuple(self.stack))
        self.nodes.append(node)
        if tag not in VOID:
            self.stack.append(len(self.nodes) - 1)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.nodes[self.stack[i]][0] == tag:
                del self.stack[i:]
                break

    def select(self, tag=None, cls=None, id_=None):
        return [(i, a, parents) for i, (t, a, parents) in enumerate(self.nodes)
                if (tag is None or t == tag)
                and (cls is None or cls in a.get("class", "").split())
                and (id_ is None or id_ == a.get("id"))]


def one(items):
    assert len(items) == 1, items
    return items[0]


def check(path, lang, published):
    page = Page(ROOT / path)
    main, _, _ = one(page.select("main"))
    discover, _, parents = one(page.select("nav", cls="home-discover"))
    assert main in parents
    intro, _, _ = one(page.select(cls="intro"))
    assert intro in parents
    universe, _, _ = one(page.select(cls="universe"))
    assert discover < universe
    nav, attrs, _ = one(page.select("nav", id_="main-nav"))
    assert attrs.get("aria-label")
    _, menu, _ = one(page.select("button", cls="menu"))
    assert menu.get("aria-controls") == "main-nav"
    assert menu.get("aria-expanded") == "false"
    assert any(nav in parents and a.get("aria-current") == "page"
               for _, a, parents in page.select("a"))
    links = [a for _, a, ancestors in page.select("a") if discover in ancestors]
    projects = "/en/prosjekter.html" if lang == "en" else "/prosjekter.html"
    assert [a["href"] for a in links] == [
        "/ki-agenter.html", "/copilot.html", projects + "#prosjekter", "/ki-bryllup.html"
    ]
    for link in links:
        assert urlsplit(link["href"]).path.lstrip("/") in published
        if lang == "en" and not link["href"].startswith("/en/"):
            assert link.get("hreflang") == "nb"
    cost, _, ancestors = one(page.select("section", cls="costbar"))
    assert main not in ancestors
    readings = page.select("section", cls="home-reading")
    assert readings and all(main in p and i < cost for i, _, p in readings)
    assert all(main in p and i < cost for i, _, p in page.select("section", cls="cards"))
    for id_ in ("kostnader", "kontakt"):
        one(page.select("dialog", id_=id_))
        assert any(a.get("data-dialog") == id_ and a.get("href") == "#" + id_
                   for _, a, _ in page.select("a"))
    for id_ in ("cost-heading", "cost-amount", "cost-period", "cost-ians", "cost-sogod",
                "cost-azure-total", "cost-description", "cost-scope"):
        one(page.select(id_=id_))
    assert len(page.select("a", cls="satellite")) == 5
    one(page.select("button", cls="orbit-toggle"))
    one(page.select("h1", id_="hero-title"))
    ids = [a["id"] for _, a, _ in page.nodes if "id" in a]
    assert len(ids) == len(set(ids))
    print(f"PASS {path}: quick access, public destinations, menu, landmarks, dialogs, orbit and ID uniqueness")


if __name__ == "__main__":
    published = set(json.loads((ROOT / "publication.json").read_text())["files"])
    check("index.html", "nb", published)
    check("en/index.html", "en", published)
