"""Run python checks/check-live.py from a checkout. Anonymous GET only."""
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
HOST = "https://www.ians.no/"
PUBLIC = ["", "en/", "copilot.html"] + [
    f"ki-{name}.html" for name in
    "agenter project-sid project-vend kompilator smallville bryllup sosiale-normer".split()
]
PRIVATE = """booking-admin.html brannkontroll-admin.html ians-analytics.html
sameie-dashboard.html sameie-aarshjul/ sameie-aarshjul/vedlikehold.html
sameie-register.html sameie-tilgang-admin.html""".split()


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.heading = ""
        self.inside = False
        self.links = set()
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == "h1":
            self.inside = True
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
    page = Page(html)
    if not path and not {"/copilot.html", "/ki-bryllup.html"} <= page.links:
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
        results = list(pool.map(check, PUBLIC + PRIVATE))
    raise SystemExit(0 if all(results) else 1)
