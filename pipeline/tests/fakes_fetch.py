"""Stateful stand-ins for what the fetcher touches: DNS, HTTP, the browser and the PDF reader. No network.

`FakeFetcher` is the fake of the `Fetcher` seam itself, for the stages that consume pages (PIPE-003 onwards).
"""
import threading
import time
import urllib.parse

from pipeline.fetch import BrowserRead, PageDoc, Response
from pipeline.pdf import PdfError

PUBLIC_IP = "93.184.216.34"
LONG_TEXT = " ".join(f"palabra{i}" for i in range(120))   # well over the 200 characters a read page needs


def html(body, status=200, ctype="text/html; charset=utf-8", **headers):
    data = body if isinstance(body, bytes) else body.encode("utf-8")
    return Response(status, {"content-type": ctype, **{k.replace("_", "-"): v for k, v in headers.items()}}, data)


def page(text=LONG_TEXT, title="Lección", extra=""):
    return html(f"<html><head><title>{title}</title></head><body><h1>{title}</h1><p>{text}</p>{extra}</body></html>")


def redirect(to, status=302):
    return Response(status, {"location": to}, b"")


class FakeResolver:
    """DNS as a table {host: [addresses]}. A host that is not in the table does not exist."""

    def __init__(self, table):
        self.table = {k: list(v) for k, v in table.items()}
        self.asked = []

    def __call__(self, host):
        self.asked.append(host)
        if host not in self.table:
            raise OSError("unknown host")
        return list(self.table[host])


class FakeTransport:
    """A small web {url: Response | Exception | callable}. Records each request and the address it was sent to."""

    def __init__(self, pages, delay=0.0, robots=True):
        self.pages = dict(pages)
        self.delay = delay
        self.robots = robots      # True: a host with no robots.txt entry answers 404 for it
        self.calls = []           # (url, ip, headers)
        self.peak = {}            # host -> most requests in flight at once
        self._flying = {}
        self._lock = threading.Lock()

    def urls(self, robots=False):
        return [u for u, _, _ in self.calls if robots or not u.endswith("/robots.txt")]

    def request(self, url, ip, headers, max_bytes_for, timeout):
        host = urllib.parse.urlsplit(url).hostname
        with self._lock:
            self.calls.append((url, ip, dict(headers)))
            self._flying[host] = self._flying.get(host, 0) + 1
            self.peak[host] = max(self.peak.get(host, 0), self._flying[host])
        try:
            if self.delay:
                time.sleep(self.delay)
            answer = self.pages.get(url)
            if answer is None:
                return Response(404, {"content-type": "text/plain"}, b"not found")
            if callable(answer):
                answer = answer()
            if isinstance(answer, Exception):
                raise answer
            return answer
        finally:
            with self._lock:
                self._flying[host] -= 1


class FakeBrowser:
    """Rendered DOMs per URL, one per read: {url: [dom | BrowserRead, ...]}; the last one repeats."""

    def __init__(self, doms=None):
        self.doms = {k: list(v) for k, v in (doms or {}).items()}
        self.calls = []

    def dump_dom(self, url, timeout):
        self.calls.append(url)
        queue = self.doms.get(url) or [""]
        answer = queue.pop(0) if len(queue) > 1 else queue[0]
        return answer if isinstance(answer, BrowserRead) else BrowserRead(dom=answer)


class FakePdf:
    """The PdfText seam: returns the given pages, or raises the given PdfError."""

    def __init__(self, pages=("Página uno del PDF. " + LONG_TEXT, "Página dos."), error=None):
        self._pages = list(pages)
        self.error = error
        self.sizes = []

    def pages(self, data):
        self.sizes.append(len(data))
        if self.error:
            raise PdfError(self.error)
        return list(self._pages)


class FakeFetcher:
    """The Fetcher seam for later stages: {url: PageDoc}. A URL it does not know is a page that was not read."""

    def __init__(self, docs=None):
        self.docs = dict(docs or {})
        self.calls = []

    def fetch(self, url):
        self.calls.append(url)
        return self.docs.get(url) or PageDoc(url=url, final_url=url, ok=False, reason="http_404", http_status=404)
