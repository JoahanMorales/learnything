"""The safe fetcher (stub: PIPE-002 in progress)."""
from dataclasses import dataclass, field

USER_AGENT = ""
MAX_HTML_BYTES = 5_000_000
MAX_PDF_BYTES = 40 * 1024 * 1024
FETCH_SECONDS = 20
BROWSER_SECONDS = 30
PER_HOST = 0


class Refused(Exception):
    pass


@dataclass(frozen=True)
class Response:
    status: int
    headers: dict
    body: bytes
    truncated: bool = False


@dataclass(frozen=True)
class BrowserRead:
    dom: str = ""
    timed_out: bool = False
    error: str = ""


@dataclass(frozen=True)
class PageDoc:
    url: str
    final_url: str
    ok: bool
    reason: str = ""
    http_status: int | None = None
    content_type: str = ""
    method: str = ""
    text: str = ""
    title: str = ""
    headings: tuple = ()
    links: tuple = ()
    word_count: int = 0
    sign_in: bool = False
    blocked: bool = False
    sha256: str = ""
    seconds: float = 0.0


class AddressGuard:
    def __init__(self, resolver=None, connector=None):
        self.resolver, self.connector = resolver, connector


class HttpTransport:
    def __init__(self, guard):
        self.guard = guard

    def request(self, url, ip, headers, max_bytes_for, timeout):
        return Response(0, {}, b"")


class FilteringProxy:
    def __init__(self, guard):
        self.guard, self.refused, self.address = guard, [], ("", 0)

    def start(self):
        pass

    def stop(self):
        pass


class ChromiumBrowser:
    def __init__(self, guard, command=None):
        self.proxy = FilteringProxy(guard)

    def arguments(self, url, profile):
        return []

    def dump_dom(self, url, timeout=BROWSER_SECONDS):
        return BrowserRead()

    def close(self):
        pass


class SafeFetcher:
    def __init__(self, guard, transport, browser=None, pdf=None, clock=None, sleep=None, host_delay=0.5, on_event=None):
        self.events = []

    def fetch(self, url):
        return PageDoc(url=url, final_url=url, ok=False, reason="stub")

    def fetch_many(self, urls, workers=4):
        return [self.fetch(u) for u in urls]
