"""Check static links and language metadata, including when served from a subpath."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "/portfolio-fixture/"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.alternates = {}
        self.lang = None
        self.h1 = 0
        self.description = False
        self.title = False
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, raw):
        attrs = dict(raw)
        if "id" in attrs:
            assert attrs["id"] not in self.ids, attrs["id"]
            self.ids.add(attrs["id"])
        if tag == "html":
            self.lang = attrs.get("lang")
        if tag == "h1":
            self.h1 += 1
        if tag == "title":
            self.title = True
        if tag == "meta" and attrs.get("name") == "description":
            self.description = bool(attrs.get("content"))
        if tag == "link" and attrs.get("rel") == "alternate":
            self.alternates[attrs["hreflang"]] = attrs["href"]
        for attr in ("href", "src"):
            if attr in attrs:
                self.links.append(attrs[attr])


pages = {
    path.relative_to(ROOT).as_posix(): Page(path)
    for folder in (ROOT, ROOT / "en")
    for path in folder.glob("*.html")
}
assert len(pages) >= 18
for name, page in pages.items():
    expected = "en" if name.startswith("en/") else "it"
    assert page.lang == expected, name
    assert page.h1 == 1 and page.description and page.title, name
    assert "contenuto" in page.ids, name
    peer = name[3:] if expected == "en" else "en/" + name
    assert set(page.alternates) == {"it", "en"}, name
    for lang, href in page.alternates.items():
        resolved = urljoin(PREFIX + name, href)
        assert resolved == PREFIX + (name if lang == expected else peer), (name, href)
    for href in page.links:
        target = urlsplit(urljoin(PREFIX + name, href))
        assert not target.netloc and not target.scheme, (name, href)
        assert target.path.startswith(PREFIX), (name, href)
        relative = target.path[len(PREFIX):]
        assert (ROOT / relative).is_file(), (name, href)
        if target.fragment:
            assert target.fragment in pages[relative].ids, (name, href)

print(f"Checked {len(pages)} pages, resources, anchors and language pairs under {PREFIX}")
