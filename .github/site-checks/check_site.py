"""Check the built site: old addresses still work, no broken links, every post can be reached.

Usage: check_site.py SITE_DIR
"""

import os
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

HERE = Path(__file__).resolve().parent
HOST = "jeffreywu1996.github.io"
POST_URL = re.compile(r"/\d{4}/\d{2}/\d{2}/")


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links, self.empty, self.words, self._skip = [], 0, 0, 0
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("script", "style"):
            self._skip += 1
        if tag == "a" and "href" in attrs and not (attrs["href"] or "").strip():
            self.empty += 1
        for name in ("href", "src"):
            if (attrs.get(name) or "").strip():
                self.links.append(attrs[name].strip())

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if not self._skip:
            self.words += len(data.split())


def resolve(site, path):
    """The file GitHub Pages would serve for this path, or None."""
    rel = unquote(path).lstrip("/")
    for name in (rel, f"{rel}.html", os.path.join(rel, "index.html")):
        found = site / name
        if name and found.is_file():
            return found
    return None


def main(site):
    problems = []
    keep = [x.strip() for x in (HERE / "urls.txt").read_text().splitlines()]
    keep = [x for x in keep if x and not x.startswith("#")]
    problems += [f"{url} is gone" for url in keep if not resolve(site, url)]

    pages = {}
    for file in sorted(site.rglob("*.html")):
        url = "/" + file.relative_to(site).as_posix().removesuffix("index.html")
        pages[url] = Page(file.read_text(encoding="utf-8", errors="replace"))

    targets = {}
    for url, page in pages.items():
        if page.empty:
            problems.append(f"{url} has {page.empty} link(s) that go nowhere")
        targets[url] = set()
        for link in page.links:
            full = urlsplit(urljoin(f"https://{HOST}{url}", link))
            if full.scheme not in ("http", "https") or full.netloc != HOST:
                continue
            targets[url].add(full.path)
            if not resolve(site, full.path):
                problems.append(f"{url} links to {full.path}, which does not exist")

    # Older and Newer must connect the list pages in both directions, whatever the links say.
    lists = ["/"]
    while f"/page{len(lists) + 1}/" in pages:
        lists.append(f"/page{len(lists) + 1}/")
    for a, b in zip(lists, lists[1:]):
        for here, there in ((a, b), (b, a)):
            if not {there, there.rstrip("/") or "/"} & targets[here]:
                problems.append(f"{here} does not link to {there}")

    posts = [url for url in pages if POST_URL.search(url)]
    listed = set().union(*(targets.get(url, set()) for url in lists))
    for url in posts:
        if not {url, url.rstrip("/")} & listed:
            problems.append(f"{url} is not listed on the home page or a page after it")
        if pages[url].words < 30:
            problems.append(f"{url} is almost empty")

    try:
        feed = ET.parse(site / "atom.xml").getroot()
        if not feed.findall("{http://www.w3.org/2005/Atom}entry"):
            problems.append("/atom.xml has no posts")
    except (OSError, ET.ParseError) as exc:
        problems.append(f"/atom.xml is broken: {exc}")

    links = sum(len(t) for t in targets.values())
    lines = [f"Checked {len(pages)} pages, {len(posts)} posts, {links} internal links."]
    lines += [f"- {p}" for p in sorted(set(problems))] or ["No problems found."]
    print("\n".join(lines))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as out:
            out.write("## Site check\n\n" + "\n".join(lines) + "\n")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]).resolve()))
