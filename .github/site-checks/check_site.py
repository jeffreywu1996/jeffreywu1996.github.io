"""Check the built site before it goes live. Usage: check_site.py SITE_DIR

Fails if an address people may have linked to is gone, an internal link is broken,
a post is missing from the home page, a draft got out, or the feed is invalid.
"""

import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
BASE = "https://jeffreywu1996.github.io"
ATOM = "{http://www.w3.org/2005/Atom}"


class Links(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links, self.ids = [], set()
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src"):
                self.links.append((value or "").strip())
            elif name == "id":
                self.ids.add(value)


def served(site, path):
    """The file GitHub Pages serves for this address, or None."""
    rel = unquote(path).lstrip("/")
    for name in (rel, f"{rel}.html", f"{rel}/index.html"):
        if (site / name.lstrip("/")).is_file():
            return site / name.lstrip("/")
    return None


def main(site):
    problems = []
    for url in (HERE / "urls.txt").read_text().splitlines():
        if url.startswith("/") and not served(site, url):
            problems.append(f"{url} is gone, and other sites may link to it")

    pages = {f: Links(f.read_text("utf-8")) for f in site.rglob("*.html")}
    for file, page in pages.items():
        here = "/" + file.relative_to(site).as_posix().removesuffix("index.html")
        for link in page.links:
            if not link:
                problems.append(f"{here} has an empty link")
                continue
            to = urlsplit(urljoin(BASE + here, link))
            if f"{to.scheme}://{to.netloc}" != BASE:
                continue
            target = served(site, to.path)
            if not target:
                problems.append(f"{here} links to {to.path}, which does not exist")
            elif to.fragment and target in pages and to.fragment not in pages[target].ids:
                problems.append(f"{here} links to {to.path}#{to.fragment}, which does not exist")

    # A post dated in the future is skipped without an error, so count them.
    sources = [f for f in (ROOT / "content/posts").rglob("*.md")]
    drafts = [f for f in sources if re.search(r"^draft:\s*true", f.read_text("utf-8"), re.M)]
    expected = len(sources) - len(drafts)
    home = (site / "index.html").read_text("utf-8").count("<time")
    try:
        entries = len(ET.parse(site / "atom.xml").findall(f"{ATOM}entry"))
    except (OSError, ET.ParseError) as error:
        entries = f"invalid: {error}"
    for place, found in (("The home page", home), ("The feed", entries)):
        if found != expected:
            problems.append(f"{place} has {found} posts, expected {expected}. Is one dated in the future?")

    print("\n".join(sorted(set(problems))) or f"OK: {len(pages)} pages, {expected} posts, {len(drafts)} drafts held back")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]).resolve()))
