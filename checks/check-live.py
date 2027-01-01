"""Run python checks/check-live.py from a checkout. Anonymous GET only."""
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree
from urllib.error import HTTPError
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
HOST = "https://www.ians.no/"
ARTICLES = [
    f"ki-{name}.html" for name in
    "agenter project-sid project-vend kompilator smallville bryllup sosiale-normer".split()
]
PUBLIC = ["", "en/", "copilot.html"] + ARTICLES
SITEMAP = "sitemap.xml"
IMAGES = [
    f"assets/responsive/home/{name}.webp" for name in
    "earth-840 servers-640 grid-400 security-400".split()
]
PRIVATE = """booking-admin.html brannkontroll-admin.html ians-analytics.html
sameie-dashboard.html sameie-aarshjul/ sameie-aarshjul/vedlikehold.html
sameie-register.html sameie-tilgang-admin.html""".split()


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.canonicals = []
        self.indexable = True
        self.heading = ""
        self.inside = False
        self.links = set()
        self.images = set()
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == "h1":
            self.inside = True
        attributes = dict(attrs)
        if tag == "link" and "canonical" in (attributes.get("rel") or "").lower().split():
            self.canonicals.append(attributes.get("href"))
        if tag == "meta" and (attributes.get("name") or "").lower() in ("robots", "googlebot", "bingbot"):
            directives = (attributes.get("content") or "").lower().replace(",", " ").split()
            if {"none", "noindex"}.intersection(directives):
                self.indexable = False
        if tag == "img":
            self.images.add(dict(attrs).get("src"))
        if tag == "a":
            self.links.add(dict(attrs).get("href"))

    def handle_endtag(self, tag):
        if tag == "h1":
            self.inside = False

    def handle_data(self, data):
        if self.inside:
            self.heading += data


def matches(path, status, html):
    if path in PRIVATE:
        return status == 401
    if status != 200:
        return False
    if path == SITEMAP:
        if html != (ROOT / SITEMAP).read_text(encoding="utf-8"):
            return False
        try:
            root = ElementTree.fromstring(html)
        except ElementTree.ParseError:
            return False
        ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
        urls = [item.findtext(ns + "loc") for item in root.findall(ns + "url")]
        return (root.tag == ns + "urlset" and all(urls) and len(urls) == len(set(urls))
                and all(HOST + name in urls for name in ARTICLES))
    page = Page(html)
    if path in ARTICLES and (not page.indexable or page.canonicals != [HOST + path]):
        return False
    if not path and not {"/copilot.html", "/ki-bryllup.html"} <= page.links:
        return False
    if path in ("", "en/") and any("/" + name not in page.images for name in IMAGES):
        return False
    local = ROOT / path
    if local.is_dir():
        local /= "index.html"
    expected = Page(local.read_text(encoding="utf-8")).heading.split()
    return bool(expected) and expected == page.heading.split()


def check(path):
    try:
        with urlopen(HOST + path, timeout=15) as response:
            status = response.status
            if path in ARTICLES:
                for value in response.headers.get_all("X-Robots-Tag", []):
                    if {"noindex", "none"}.intersection(value.lower().replace(",", " ").split()):
                        print(path, status, "FAIL indexing disabled")
                        return False
            if path in IMAGES:
                expected = (ROOT / path).read_bytes()
                ok = (status == 200 and response.headers.get_content_type() == "image/webp"
                      and response.read(len(expected) + 1) == expected)
                print(path, status, "OK" if ok else "FAIL")
                return ok
            html = "" if path in PRIVATE else response.read().decode("utf-8")
    except HTTPError as error:
        status, html = error.code, ""
        error.close()
    except (OSError, UnicodeError) as error:
        print(path or "/", type(error).__name__)
        return False
    ok = matches(path, status, html)
    print(path or "/", status, "OK" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(check, PUBLIC + PRIVATE + IMAGES + [SITEMAP]))
    raise SystemExit(0 if all(results) else 1)
