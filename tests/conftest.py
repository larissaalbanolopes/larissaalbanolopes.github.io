import functools
import http.server
import pathlib
import threading

import pytest
from playwright.sync_api import sync_playwright

SITE = pathlib.Path(__file__).parent.parent / "site"
SIZES = {"desktop": (1440, 900), "tablet": (768, 1024), "phone": (390, 844)}


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@pytest.fixture(scope="session")
def url():
    handler = functools.partial(QuietHandler, directory=str(SITE))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}/"
    server.shutdown()


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        yield browser
        browser.close()


@pytest.fixture
def visit(browser, url):
    """Open the site as a visitor. `before` runs before the page loads."""
    contexts = []

    def open_site(width=1440, height=900, before=None, **options):
        context = browser.new_context(
            viewport={"width": width, "height": height}, **options
        )
        contexts.append(context)
        page = context.new_page()
        if before:
            before(page)
        page.goto(url)
        return page

    yield open_site
    for context in contexts:
        context.close()


@pytest.fixture(params=SIZES, ids=list(SIZES))
def size(request):
    return SIZES[request.param]


def faded_elements(page):
    """How many elements of the page content a visitor cannot see because they are faded out."""
    return page.evaluate(
        "[...document.querySelectorAll('main *')].filter(e => getComputedStyle(e).opacity === '0').length"
    )


def settle(page):
    """Wait until scrolling stops."""
    page.evaluate(
        """async () => { let y;
           do { y = scrollY; await new Promise(done => setTimeout(done, 500)) } while (y !== scrollY) }"""
    )
