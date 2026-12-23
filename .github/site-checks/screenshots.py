"""Take phone and desktop screenshots in light and dark, and fail if a page scrolls sideways.

Usage: screenshots.py SITE_DIR OUT_DIR
"""

import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

POST = "/guides/2025/02/02/upgrading-ds923-nas-ram/"
DEVICES = {
    "desktop": {"viewport": {"width": 1280, "height": 900}},
    "phone": {
        "viewport": {"width": 390, "height": 844},
        "device_scale_factor": 2,
        "is_mobile": True,
        "has_touch": True,
    },
}
# At most 10, because Discord shows 10 images per message.
SHOTS = [
    (page, path, device, scheme)
    for page, path in (("1-home", "/"), ("2-post", POST))
    for device in DEVICES
    for scheme in ("light", "dark")
] + [("3-about", "/about/", "desktop", "light"), ("4-categories", "/categories/", "phone", "dark")]


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main(site, out):
    out.mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(site)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"
    problems = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for page_name, path, device, scheme in SHOTS:
            context = browser.new_context(color_scheme=scheme, **DEVICES[device])
            page = context.new_page()
            page.on("pageerror", lambda e, at=path: problems.append(f"{at} script error: {e}"))
            page.goto(base + path, wait_until="networkidle")
            extra = page.evaluate(
                "document.documentElement.scrollWidth - document.documentElement.clientWidth"
            )
            if extra > 1:
                problems.append(f"{path} scrolls sideways by {extra}px on {device}")
            page.screenshot(path=out / f"{page_name}-{device}-{scheme}.png")
            context.close()
        browser.close()
    server.shutdown()
    for problem in sorted(set(problems)):
        print(problem)
    print(f"{len(SHOTS)} screenshots in {out}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]).resolve(), Path(sys.argv[2])))
