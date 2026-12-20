"""Validate the staged Pages site without running JavaScript."""

import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urldefrag
from xml.etree import ElementTree

BASE = "https://copyleftdev.github.io/hunch/"


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.links = []
        self.ids = set()
        self.meta = {}
        self.canonical = []
        self.parts = {"title": [], "h1": [], "json": []}
        self.active = None
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            assert a["id"] not in self.ids, a["id"]
            self.ids.add(a["id"])
        if tag == "meta":
            self.meta[a.get("name") or a.get("property")] = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical.append(a["href"])
        if tag == "a":
            self.links.append(a["href"])
        if tag in ("title", "h1") or (
            tag == "script" and a.get("type") == "application/ld+json"
        ):
            self.active = "json" if tag == "script" else tag
            self.parts[self.active].append("")

    def handle_data(self, data):
        if self.active:
            self.parts[self.active][-1] += data

    def handle_endtag(self, tag):
        if tag in ("title", "h1", "script"):
            self.active = None


def check(root):
    pages = {
        urljoin(BASE, str(f.parent.relative_to(root)) + "/"): Page(
            f.read_text(encoding="utf-8")
        )
        for f in root.rglob("index.html")
    }
    urls = ElementTree.parse(root / "sitemap.xml").findall(
        ".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc"
    )
    assert len(pages) >= 4 and sorted(pages) == sorted(x.text or "" for x in urls), (
        list(pages)
    )
    titles, descriptions = set(), set()
    for url, page in pages.items():
        assert page.canonical == [url] and page.meta["og:url"] == url, url
        assert len(page.parts["h1"]) == len(page.parts["title"]) == 1, url
        title, desc = page.parts["title"][0], page.meta["description"]
        assert title and desc and title not in titles and desc not in descriptions, url
        titles.add(title)
        descriptions.add(desc)
        assert "noindex" not in page.meta.get("robots", "").lower()
        image = page.meta["og:image"]
        assert image.startswith(BASE) and (root / image.removeprefix(BASE)).is_file()
        assert page.meta["twitter:card"] == "summary_large_image"
        assert any(json.loads(s).get("url") == url for s in page.parts["json"]), url
        targets = set()
        for href in page.links:
            target, fragment = urldefrag(urljoin(url, href))
            if target.startswith(BASE):
                assert target in pages and (
                    not fragment or fragment in pages[target].ids
                ), (url, href)
                targets.add(target)
        assert BASE in targets and (url != BASE or targets == set(pages)), url
    print(
        len(pages),
        "static pages: metadata, structured data, sitemap, internal links OK",
    )


if __name__ == "__main__":
    check(Path(sys.argv[1]))
