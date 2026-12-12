"""Check the generated Hugo site without making network requests."""

import json
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.h1 = 0
        self.canonicals = []
        self.description = ""
        self.links = []
        self.redirect = False
        self.article = False
        self.schemas = []
        self.in_schema = False
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1":
            self.h1 += 1
        if tag == "meta":
            if attrs.get("name") == "description":
                self.description = attrs.get("content") or ""
            if (attrs.get("http-equiv") or "").lower() == "refresh":
                self.redirect = True
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs.get("href"))
        if tag == "article" and "data-pagefind-body" in attrs:
            self.article = True
        if tag == "script":
            self.in_schema = attrs.get("type") == "application/ld+json"
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append((tag, attrs[key]))

    def handle_data(self, data):
        if self.in_schema:
            self.schemas.append(json.loads(data))

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_schema = False


def check(root):
    errors = []
    sitemap = {e.text for e in ET.parse(root / "sitemap.xml").iterfind(".//{*}loc")}
    home = next(url for url in sitemap if urlsplit(url).path == "/")
    host = urlsplit(home).hostname
    if f"Sitemap: {home}sitemap.xml" not in (root / "robots.txt").read_text():
        errors.append("robots.txt does not advertise the sitemap")

    graph = {}
    for path in sorted(root.rglob("index.html")):
        page = Page(path)
        if page.redirect:
            continue
        url = urljoin(home, path.relative_to(root).as_posix().removesuffix("index.html"))
        graph[url] = set()
        if page.canonicals != [url]:
            errors.append(f"{url} has incorrect canonical {page.canonicals}")
        if page.h1 != 1 or not page.description.strip():
            errors.append(f"{url} needs one H1 and a description")
        schema = "ProfilePage" if url == home else "BlogPosting" if page.article else None
        if schema and not any(s.get("@type") == schema and s.get("url") == url for s in page.schemas):
            errors.append(f"{url} needs {schema} markup")
        for tag, ref in page.links:
            target = urlsplit(urljoin(url, ref))
            if tag != "a" and target.scheme == "http":
                errors.append(f"{url} loads HTTP resource {ref}")
            if target.hostname not in (host, f"www.{host}"):
                continue
            local = root / unquote(target.path).lstrip("/")
            if local.is_dir():
                local = local / "index.html"
            if not local.is_file():
                errors.append(f"{url} links to missing {ref}")
            elif tag == "a":
                graph[url].add(urljoin(home, target.path))

    seen = set()
    todo = [home]
    while todo:
        current = todo.pop()
        if current not in seen:
            seen.add(current)
            todo.extend(graph.get(current, ()))
    for url in sorted(sitemap - (seen & graph.keys())):
        errors.append(f"Sitemap page missing or unreachable from home: {url}")
    if errors:
        sys.exit("\n".join(sorted(set(errors))))
    print(f"Checked {len(graph)} HTML pages and {len(sitemap)} sitemap URLs.")


if __name__ == "__main__":
    check(Path(sys.argv[1] if len(sys.argv) > 1 else "public"))
