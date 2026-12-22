"""Stage S5, the fetch: reads a public web page once, safely, and says plainly when it did not (plan.md §3, §6).

What `SafeFetcher.fetch(url)` guarantees, whatever the URL and whatever the site answers:

- Only `http` and `https`, only their default ports, no user name in the address.
- The host is resolved once; if any of its addresses is private, loopback, link-local, reserved or otherwise not
  public, nothing is sent. The request goes to the address that was checked, so a second DNS answer cannot move it.
  The same check runs again for every redirect (at most 5) and for `robots.txt`.
- `robots.txt` is obeyed under the product token `learnything-bot`; the User-Agent says who is asking. A page that
  `robots.txt` disallows, or that answers 401, 403, 429 or 451, is recorded as not read and never asked again in
  another way. There is no disguise of any kind here: no browser User-Agent, no proxy rotation, no challenge solving.
- At most 5 MB per page (40 MB for a PDF) and 20 s per fetch; at most 2 requests at a time per host, spaced.
- A `Crawl-delay` of up to 10 s is obeyed. One of 10 to 60 s is obeyed too, one request at a time, the delay counted
  from the end of the previous request to that host (`robots.txt` included, `http` and `https` together): at most
  2 page requests per host and 120 s of such waiting per fetcher (one run), and such a page is never rendered with
  the browser. Past a limit, or above 60 s, the page is `robots_crawl_delay`. The delay is never shortened.
- Plain HTTP first. Only an HTML page that came back with under 200 characters of text is read once more with
  headless Chromium, which is started behind `FilteringProxy`: every request of the rendered page, sub-requests
  included, passes the same address check. The browser is killed at 30 s; an empty read is retried once. A response
  that is not HTML, text or PDF is never given to the browser.
- A sign-in page, a block page and a page with no text are `ok=False` with the reason; so is every failure.
  `fetch` returns a `PageDoc` in every case and logs one event per page (no page text in the log).

Seams, each with a stateful fake in `pipeline/tests/fakes_fetch.py`: the resolver and the connector of
`AddressGuard`, the transport, the browser, and `PdfText` (pipeline/pdf.py).
"""
import concurrent.futures
import glob
import hashlib
import json
import http.client
import ipaddress
import os
import re
import select
import shutil
import signal
import socket
import socketserver
import ssl
import subprocess
import tempfile
import threading
import time
import urllib.parse
import zlib
from dataclasses import dataclass
from typing import Protocol

from . import extract
from .pdf import PdfError, child_env

ROBOTS_TOKEN = "learnything-bot"
USER_AGENT = ROBOTS_TOKEN + "/0.1 (learnything route builder; reads a page once; obeys robots.txt)"
MAX_HTML_BYTES = 5_000_000
MAX_PDF_BYTES = 40 * 1024 * 1024
MAX_OTHER_BYTES = 65_536          # a type we will not read anyway: enough to recognise a PDF by its first bytes
MAX_ROBOTS_BYTES = 512_000
MAX_DOM_BYTES = 5_000_000         # a rendered page is held to the size of a fetched one
MAX_URL_CHARS = 2000
FETCH_SECONDS = 20
BROWSER_SECONDS = 30
BROWSER_VIRTUAL_MS = 10_000       # virtual time given to the page's scripts
MAX_REDIRECTS = 5
PER_HOST = 2
BROWSER_SLOTS = 2
HOST_DELAY = 0.5                  # seconds between two requests to one host
MAX_CRAWL_DELAY = 10              # a robots.txt Crawl-delay above this drops the host's pages instead of stalling
LONG_CRAWL_DELAY_CAP = 60         # above MAX_CRAWL_DELAY and up to this, the host is read slowly; above it, dropped
LONG_DELAY_PAGES = 2              # page requests to one such host in one run (a redirect inside it is a request)
LONG_DELAY_WAIT_SECONDS = 120     # seconds slept for such hosts in one run, all of them together
MIN_TEXT_CHARS = 200
NEVER_RETRY = (401, 403, 429, 451)
REDIRECTS = (301, 302, 303, 307, 308)
TEXT_TYPES = ("text/html", "application/xhtml+xml", "text/plain", "")

_SIGN_IN_PATH = re.compile(r"(?:^|/)(?:login|log-in|log_in|signin|sign-in|sign_in|sso|oauth2?|authorize|"
                           r"iniciar-sesion|iniciar_sesion)(?:[/.]|$)", re.I)
_SIGN_IN_TEXT = ("sign in to continue", "log in to continue", "please sign in", "please log in",
                 "you must be logged in", "you need to sign in", "inicia sesión para", "debes iniciar sesión",
                 "inicie sesión para")
_BLOCK_TEXT = ("verify you are human", "just a moment", "client challenge", "captcha", "access denied",
               "web page blocked", "has been blocked", "you don't have permission to access", "unusual traffic")
# Markers of a bot challenge in the page's own source (scripts and noscript included). A page that carries one is
# recorded as blocked and is never given to the browser: rendering it would be running the challenge.
_CHALLENGE_SOURCE = ("enable javascript and cookies", "cf-chl", "cf_chl", "challenge-platform", "/cdn-cgi/challenge",
                     "cf-turnstile", "challenges.cloudflare.com", "awswaf", "gokuprops", "sec-cpt", "kpsdk",
                     "just a moment", "checking your browser", "verify you are human", "captcha", "px-captcha",
                     "datadome", "_incapsula_", "attention required", "are you a robot", "unusual traffic")
_SIGN_IN_MAX_CHARS = 3000         # a longer page that mentions signing in is an article, not a wall
_BLOCK_MAX_CHARS = 1000
_META_CHARSET = re.compile(rb"<meta[^>]+charset\s*=\s*[\"']?\s*([a-zA-Z0-9_\-]+)", re.I)


class Refused(Exception):
    """An address the fetcher will not touch. `reason`: scheme, port, userinfo, malformed, dns_failure, private_address."""

    def __init__(self, reason):
        super().__init__(reason)
        self.reason = reason


class _Drop(Exception):
    def __init__(self, reason, **fields):
        super().__init__(reason)
        self.reason, self.fields = reason, fields


@dataclass(frozen=True)
class Response:
    status: int
    headers: dict                 # lower-case names
    body: bytes
    truncated: bool = False       # the transport stopped reading at the size it was given


@dataclass(frozen=True)
class BrowserRead:
    dom: str = ""
    timed_out: bool = False
    error: str = ""               # browser_missing, browser_error


@dataclass(frozen=True)
class PageDoc:
    url: str                      # the address that was asked for
    final_url: str                # the address that answered, after redirects
    ok: bool                      # True only when the page's text was read
    reason: str = ""              # why not, when ok is False
    http_status: int | None = None
    content_type: str = ""
    method: str = ""              # http, browser, pdf
    text: str = ""                # the whole page through our parser: the only text a quote is checked against
    title: str = ""
    headings: tuple = ()
    links: tuple = ()             # ((absolute URL, link text), ...)
    word_count: int = 0
    sign_in: bool = False
    blocked: bool = False         # robots.txt, 401/403/429/451 or a block page: never a check page, never retried
    sha256: str = ""              # of `text`
    seconds: float = 0.0
    waited_seconds: float = 0.0   # of `seconds`, those slept to space requests to a host (Crawl-delay included)


class Fetcher(Protocol):
    def fetch(self, url: str) -> PageDoc:
        """Never raises for anything the web can do: a page that was not read is `ok=False` with its reason."""


class Transport(Protocol):
    def request(self, url: str, ip: str, headers: dict, max_bytes_for, timeout: float) -> Response:
        """One GET to `url`, connected to `ip`. Follows no redirect. Reads at most `max_bytes_for(headers)` bytes."""


class Browser(Protocol):
    def dump_dom(self, url: str, timeout: float) -> BrowserRead:
        """The DOM of `url` after its scripts ran, read behind the address filter."""


# ---------------------------------------------------------------- addresses


_NAT64 = (ipaddress.ip_network("64:ff9b::/96"), ipaddress.ip_network("64:ff9b:1::/48"))


def public_address(text):
    """True only for an address on the public internet. Anything odd is not public."""
    try:
        ip = ipaddress.ip_address(text.strip().strip("[]").split("%")[0])
    except ValueError:
        return False
    if ip.version == 6:
        if ip.ipv4_mapped is not None:
            return public_address(str(ip.ipv4_mapped))
        if ip.sixtofour is not None or ip.teredo is not None or any(ip in net for net in _NAT64):
            return False          # an IPv4 address travelling inside IPv6: refused rather than unwrapped
    return bool(ip.is_global) and not (ip.is_multicast or ip.is_private or ip.is_loopback or ip.is_link_local
                                       or ip.is_reserved or ip.is_unspecified)


def check_url(url):
    """(parts, host, port) of an address the fetcher may ask for, or Refused."""
    if not isinstance(url, str) or any(c <= " " or c in "\\\x7f" for c in url):
        raise Refused("scheme" if not isinstance(url, str) or not url.strip() else "malformed")
    if len(url) > MAX_URL_CHARS:
        raise Refused("malformed")
    try:
        parts = urllib.parse.urlsplit(url)
    except ValueError:
        raise Refused("malformed") from None
    if parts.scheme not in ("http", "https"):
        raise Refused("scheme")
    if parts.username is not None or parts.password is not None:
        raise Refused("userinfo")
    default = 443 if parts.scheme == "https" else 80
    try:
        port = parts.port
    except ValueError:
        raise Refused("port") from None
    if port not in (None, default):
        raise Refused("port")
    host = parts.hostname
    if not host:
        raise Refused("malformed")
    try:
        host = host.encode("idna").decode("ascii") if not host.isascii() else host
    except UnicodeError:
        raise Refused("malformed") from None
    return parts, host, default


def system_resolver(host):
    """Every address the system resolver gives for `host`."""
    seen = []
    for info in socket.getaddrinfo(host, None, type=socket.SOCK_STREAM):
        if info[4][0] not in seen:
            seen.append(info[4][0])
    return seen


class AddressGuard:
    """The one place that decides whether a host may be reached, and the one place that opens connections."""

    def __init__(self, resolver=None, connector=None):
        self.resolver = resolver or system_resolver
        self.connector = connector or socket.create_connection
        self._slots, self._lock = {}, threading.Lock()

    def slots(self, host):
        """The semaphore that holds requests to one host to PER_HOST at a time, for the fetcher and the proxy alike."""
        with self._lock:
            return self._slots.setdefault(host.lower(), threading.BoundedSemaphore(PER_HOST))

    def resolve(self, host):
        """The address to connect to. Refused if the host does not resolve or any of its addresses is not public."""
        literal = host.strip("[]")
        try:
            ipaddress.ip_address(literal.split("%")[0])
            addresses = [literal]
        except ValueError:
            try:
                addresses = list(self.resolver(host))
            except (OSError, UnicodeError):
                raise Refused("dns_failure") from None
            if not addresses:
                raise Refused("dns_failure")
        if not all(public_address(a) for a in addresses):
            raise Refused("private_address")
        return addresses[0]

    def connect_checked(self, ip, port, timeout):
        """A connection to an address literal, checked again here so no caller can skip the check."""
        if port not in (80, 443):
            raise Refused("port")
        if not public_address(ip):
            raise Refused("private_address")
        return self.connector((ip, port), timeout=timeout)

    def connect(self, host, port, timeout):
        """Resolve, check, and connect to the address that was checked."""
        if port not in (80, 443):
            raise Refused("port")
        return self.connect_checked(self.resolve(host), port, timeout)


# ---------------------------------------------------------------- plain HTTP


class HttpTransport:
    """GET over a socket the guard opened to the checked address. TLS is verified against the host name."""

    def __init__(self, guard):
        self.guard = guard
        self._tls = ssl.create_default_context()

    def request(self, url, ip, headers, max_bytes_for, timeout):
        parts, host, port = check_url(url)
        deadline = time.monotonic() + timeout
        sock = self.guard.connect_checked(ip, port, timeout)
        conn, expired, live = None, threading.Event(), [sock]

        def abort():      # the whole request has `timeout` seconds, however slowly the bytes arrive
            expired.set()
            try:          # shut down the socket in use (the TLS one once wrapped); the owner thread closes it
                live[0].shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

        watchdog = threading.Timer(timeout, abort)
        watchdog.daemon = True
        watchdog.start()
        try:
            sock.settimeout(timeout)
            if parts.scheme == "https":
                # Wrapped without the handshake, so the watchdog already holds the TLS socket while it happens.
                sock = live[0] = self._tls.wrap_socket(sock, server_hostname=host, do_handshake_on_connect=False)
                sock.do_handshake()
            conn = http.client.HTTPConnection(host, port, timeout=timeout)
            conn.sock = sock          # the connection is already made: http.client never resolves or connects
            target = urllib.parse.urlunsplit(("", "", parts.path or "/", parts.query, ""))
            conn.putrequest("GET", target, skip_accept_encoding=True)
            sent = {"Accept": "text/html,application/xhtml+xml,application/pdf;q=0.9,text/plain;q=0.8",
                    "Accept-Encoding": "identity", "Connection": "close", **headers}
            for name, value in sent.items():
                conn.putheader(name, value)
            conn.endheaders()
            answer = conn.getresponse()
            got = {k.lower(): v for k, v in answer.getheaders()}
            limit = max_bytes_for(got)
            chunks, size, truncated = [], 0, False
            while True:
                chunk = answer.read1(65536)
                if not chunk:
                    break
                chunks.append(chunk)
                size += len(chunk)
                if size > limit:
                    truncated = True
                    break
            if expired.is_set():
                raise TimeoutError("page took too long")
            return Response(answer.status, got, b"".join(chunks), truncated)
        except (OSError, http.client.HTTPException, ValueError):
            # Whatever a read reports once the time is up (the watchdog's shutdown shows as several errors), the
            # cause is the deadline.
            if expired.is_set() or time.monotonic() >= deadline - 0.1:
                raise TimeoutError("page took too long") from None
            raise
        finally:
            watchdog.cancel()
            if conn is not None:
                conn.close()
            sock.close()


# ---------------------------------------------------------------- robots.txt (RFC 9309)


class Robots:
    """The rules of one robots.txt for our product token: longest match wins, `*` and `$` are understood."""

    MAX_RULES = 5000

    def __init__(self, text):
        groups, agents, rules, opening = [], [], [], False
        self.crawl_delay = None
        delays = {}
        for raw in text.splitlines()[:20000]:
            line = raw.split("#", 1)[0].strip()
            if ":" not in line:
                continue
            key, value = (part.strip() for part in line.split(":", 1))
            key = key.lower()
            if key == "user-agent":
                if not opening:
                    agents, rules = [], []
                    groups.append((agents, rules))
                agents.append(value.lower())
                opening = True
                continue
            opening = False
            if not groups:
                continue
            if key in ("allow", "disallow") and value and len(rules) < self.MAX_RULES:
                rules.append((key == "allow", value[:500]))
            elif key == "crawl-delay":
                try:
                    for agent in agents:
                        delays[agent] = float(value)
                except ValueError:
                    pass
        mine = [r for a, r in groups if ROBOTS_TOKEN in a]
        chosen = ROBOTS_TOKEN if mine else "*"
        self.rules = [rule for group in (mine or [r for a, r in groups if "*" in a]) for rule in group]
        self.crawl_delay = delays.get(chosen)

    @staticmethod
    def _matches(pattern, path):
        """Does `path` start with `pattern`, where `*` is any run of characters and a final `$` is the end?

        No regular expression: each piece is looked for once, left to right, so the cost cannot blow up.
        """
        anchored = pattern.endswith("$")
        pieces = (pattern[:-1] if anchored else pattern).split("*")
        if not path.startswith(pieces[0]):
            return False
        at = len(pieces[0])
        if len(pieces) == 1:
            return not anchored or at == len(path)
        for piece in pieces[1:-1]:
            found = path.find(piece, at)
            if found < 0:
                return False
            at = found + len(piece)
        last = pieces[-1]
        if anchored:
            return len(path) - len(last) >= at and path.endswith(last)
        return path.find(last, at) >= 0

    def allowed(self, path):
        best_len, best_allow = -1, True
        for allow, pattern in self.rules:
            if self._matches(pattern, path) and (len(pattern) > best_len or (len(pattern) == best_len and allow)):
                best_len, best_allow = len(pattern), allow
        return best_allow


# ---------------------------------------------------------------- the filtering proxy and the browser


class _ProxyHandler(socketserver.BaseRequestHandler):
    IDLE = 30
    MAX_RELAY = 64 * 1024 * 1024

    def handle(self):
        self.slot = None
        try:
            self._serve()
        finally:
            if self.slot is not None:
                self.slot.release()

    def _take_slot(self, host):
        """A rendered page's requests count against the same two-per-host limit as the fetcher's own."""
        slot = self.server.guard.slots(host)
        if not slot.acquire(timeout=self.server.slot_wait):
            raise BlockingIOError("host busy")
        self.slot = slot

    def _serve(self):
        client = self.request
        client.settimeout(self.IDLE)
        head = b""
        try:
            while b"\r\n\r\n" not in head and len(head) < 65536:
                chunk = client.recv(8192)
                if not chunk:
                    return
                head += chunk
            lines = head.split(b"\r\n\r\n", 1)[0].decode("latin-1").split("\r\n")
            method, target, _ = lines[0].split(" ", 2)
        except (OSError, ValueError):
            return
        try:
            if method == "CONNECT":
                host, _, port = target.rpartition(":")
                host, port = host.strip("[]"), int(port) if port.isascii() and port.isdigit() else -1
            elif method in ("GET", "HEAD"):
                parts, host, port = check_url(target)
                if parts.scheme != "http":
                    raise Refused("scheme")
            else:
                raise Refused("method")
            if port not in (80, 443):
                raise Refused("port")
            self.server.guard.resolve(host)          # refuse before waiting for a slot
            self._take_slot(host)
            upstream = self.server.guard.connect(host, port, self.IDLE)
        except Refused as e:
            self.server.refuse(method, target, e.reason)
            self._reply(client, "403 Forbidden")
            return
        except BlockingIOError:
            self._reply(client, "503 Service Unavailable")
            return
        except OSError:
            self._reply(client, "502 Bad Gateway")
            return
        try:
            if method == "CONNECT":
                client.sendall(b"HTTP/1.1 200 Connection established\r\n\r\n")
            else:
                path = urllib.parse.urlunsplit(("", "", parts.path or "/", parts.query, ""))
                kept = [h for h in lines[1:] if h and not h.lower().startswith(("proxy-", "connection:", "keep-alive:"))]
                upstream.sendall("\r\n".join([f"{method} {path} HTTP/1.1"] + kept + ["Connection: close", "", ""])
                                 .encode("latin-1"))
            # After a GET only the answer travels: a second request on the same connection is never forwarded.
            self._relay([client, upstream] if method == "CONNECT" else [upstream], client, upstream)
        except OSError:
            pass
        finally:
            upstream.close()

    @staticmethod
    def _reply(client, status):
        try:
            client.sendall(f"HTTP/1.1 {status}\r\nContent-Length: 0\r\nConnection: close\r\n\r\n".encode("ascii"))
        except OSError:
            pass

    def _relay(self, sources, client, upstream):
        moved = 0
        while moved < self.MAX_RELAY:
            ready, _, _ = select.select(sources, [], [], self.IDLE)
            if not ready:
                return
            for source in ready:
                data = source.recv(65536)
                if not data:
                    return
                (upstream if source is client else client).sendall(data)
                moved += len(data)


class _ProxyServer(socketserver.ThreadingTCPServer):
    daemon_threads = True
    allow_reuse_address = False

    def refuse(self, method, target, reason):
        with self.lock:
            if len(self.refused) < 1000:
                self.refused.append({"method": method, "target": target[:200], "reason": reason})


class FilteringProxy:
    """A forward proxy on 127.0.0.1 that reaches only what `AddressGuard` allows (plan.md §6, SSRF row).

    The browser is pointed at it for every request. It accepts `CONNECT host:443` and `GET`/`HEAD` of an `http://`
    address on port 80, resolves the host itself, refuses any address that is not public, and connects to the
    address it checked. Everything else gets 403 and one entry in `refused`. It only reads pages: no other method.
    """

    def __init__(self, guard, slot_wait=30):
        self.guard = guard
        self.slot_wait = slot_wait      # how long a request waits for one of the host's two slots before a 503
        self.refused = []
        self.address = ("127.0.0.1", 0)
        self._server = None

    def start(self):
        if self._server is not None:
            return
        server = _ProxyServer(("127.0.0.1", 0), _ProxyHandler)
        server.guard, server.refused, server.lock = self.guard, self.refused, threading.Lock()
        server.slot_wait = self.slot_wait
        self._server = server
        self.address = ("127.0.0.1", server.server_address[1])
        threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.1}, daemon=True).start()

    def stop(self):
        if self._server is not None:
            self._server.shutdown()
            self._server.server_close()
            self._server = None


def find_chromium():
    """A Chromium or Chrome binary: env CHROME, the one Playwright installs, or one on PATH. None if there is none."""
    home = os.path.expanduser("~")
    found = [os.environ.get("CHROME", "")]
    found += sorted(glob.glob(os.path.join(home, "AppData", "Local", "ms-playwright", "chromium-*", "chrome-win*",
                                           "chrome.exe")), reverse=True)
    found += sorted(glob.glob(os.path.join(home, ".cache", "ms-playwright", "chromium-*", "chrome-linux*", "chrome")),
                    reverse=True)
    found += [shutil.which(name) or "" for name in ("chromium", "chromium-browser", "google-chrome", "chrome")]
    return next((path for path in found if path and os.path.exists(path)), None)


def _kill_tree(proc):
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True, check=False, timeout=10)
        else:
            os.killpg(proc.pid, signal.SIGKILL)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        proc.kill()
    except OSError:
        pass


class ChromiumBrowser:
    """Headless Chromium (`--dump-dom`) behind its own `FilteringProxy`, with a fresh profile per read.

    `command` replaces the browser binary (tests use it to run a process that never ends).
    """

    def __init__(self, guard, command=None):
        self.command = list(command) if command else None
        self.proxy = FilteringProxy(guard)
        self.proxy.start()

    def close(self):
        self.proxy.stop()

    def arguments(self, url, profile):
        host, port = self.proxy.address
        return (self.command or [find_chromium() or "chromium"]) + [
            "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check", "--mute-audio",
            "--disable-extensions", "--disable-sync", "--disable-background-networking", "--disable-quic",
            "--disable-component-update", "--disable-default-apps", "--disable-domain-reliability", "--no-pings",
            "--disable-client-side-phishing-detection", "--disable-features=OptimizationHints,MediaRouter,Translate",
            "--force-webrtc-ip-handling-policy=disable_non_proxied_udp",
            f"--proxy-server=http://{host}:{port}",
            "--proxy-bypass-list=<-loopback>",                       # loopback goes through the proxy too
            "--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1",   # the browser resolves nothing itself
            f"--user-agent={USER_AGENT}", f"--user-data-dir={profile}",
            f"--virtual-time-budget={BROWSER_VIRTUAL_MS}", "--dump-dom", url]

    @staticmethod
    def _seed_profile(profile):
        """The fresh profile starts with cookies blocked and downloads confined to the profile, which is deleted."""
        os.makedirs(os.path.join(profile, "Default"), exist_ok=True)
        prefs = {"profile": {"default_content_setting_values": {"cookies": 2}, "block_third_party_cookies": True,
                             "cookie_controls_mode": 1},
                 "download": {"default_directory": os.path.join(profile, "descargas"), "prompt_for_download": False},
                 "safebrowsing": {"enabled": False}}
        with open(os.path.join(profile, "Default", "Preferences"), "w", encoding="utf-8") as fh:
            json.dump(prefs, fh)

    def dump_dom(self, url, timeout=BROWSER_SECONDS):
        if self.command is None and find_chromium() is None:
            return BrowserRead(error="browser_missing")
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
            extra = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
            try:
                self._seed_profile(profile)
                proc = subprocess.Popen(self.arguments(url, profile), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                        stderr=subprocess.DEVNULL, env=child_env(), **extra)
            except OSError:
                return BrowserRead(error="browser_missing")
            data, too_big = bytearray(), threading.Event()

            def pump():
                while True:
                    chunk = proc.stdout.read(65536)
                    if not chunk:
                        return
                    if len(data) + len(chunk) > MAX_DOM_BYTES:
                        too_big.set()
                        return
                    data.extend(chunk)

            reader = threading.Thread(target=pump, daemon=True)
            reader.start()
            reader.join(timeout)
            timed_out = reader.is_alive()
            if timed_out or too_big.is_set():
                _kill_tree(proc)
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                _kill_tree(proc)
                timed_out = True
            reader.join(5)
            proc.stdout.close()
            if timed_out:
                return BrowserRead(timed_out=True)
            if too_big.is_set():
                return BrowserRead(error="browser_error")
            return BrowserRead(dom=bytes(data).decode("utf-8", "replace"))


# ---------------------------------------------------------------- the fetcher


class _Host:
    def __init__(self, slots, slow):
        self.slots = slots        # shared with the proxy through the guard: two requests per host in all
        self.lock = threading.Lock()
        self.robots_lock = threading.Lock()
        self.next_start = 0.0
        self.delay = None
        self.robots = None        # None: not asked yet; a Robots; or the reason no page of this host may be read
        self.slow = slow          # shared by the host's http and https entries


class _Slow:
    """The pace of one host name once a robots.txt of it declared a long Crawl-delay (`delay` is None until then)."""

    def __init__(self):
        self.lock = threading.Lock()
        self.turn = threading.Lock()      # one request at a time: the wait starts when the previous one ended
        self.delay = None
        self.next_start = 0.0
        self.pages = 0


class _Budget:
    """The 20 s of one fetch. Time spent waiting politely for a host does not count."""

    def __init__(self, clock):
        self.clock = clock
        self.deadline = clock() + FETCH_SECONDS
        self.slept = 0.0

    def remaining(self):
        left = self.deadline - self.clock()
        if left <= 0:
            raise _Drop("timeout")
        return left

    def waited(self, seconds, slept=True):
        self.deadline += seconds
        if slept:
            self.slept += seconds


def _decode(body, content_type):
    charset = None
    match = re.search(r"charset\s*=\s*[\"']?([a-zA-Z0-9_\-]+)", content_type or "", re.I)
    if body.startswith(b"\xef\xbb\xbf"):          # a byte-order mark wins over the header, as in a browser
        charset = "utf-8-sig"
    elif match:
        charset = match.group(1)
    else:
        meta = _META_CHARSET.search(body[:4096])
        charset = meta.group(1).decode("ascii") if meta else "utf-8"
    try:
        return body.decode(charset, "replace")
    except (LookupError, UnicodeError, ValueError):   # a name that is no text encoding (idna, zlib, anything)
        return body.decode("utf-8", "replace")


def _inflate(body, encoding, limit):
    """(bytes, too_large). Decompression stops at the limit, so a small response cannot become a huge page."""
    engine = zlib.decompressobj(47 if encoding in ("gzip", "x-gzip") else 15)
    try:
        out = engine.decompress(body, limit + 1)
    except zlib.error:
        if encoding != "deflate":
            raise
        engine = zlib.decompressobj(-15)                # some servers send raw deflate
        out = engine.decompress(body, limit + 1)
    return out, len(out) > limit or bool(engine.unconsumed_tail)


class SafeFetcher:
    def __init__(self, guard, transport, browser=None, pdf=None, clock=time.monotonic, sleep=time.sleep,
                 host_delay=HOST_DELAY, on_event=None):
        self.guard, self.transport, self.browser, self.pdf = guard, transport, browser, pdf
        self.clock, self.sleep, self.host_delay, self.on_event = clock, sleep, host_delay, on_event
        self.events = []
        self._hosts = {}
        self._slow = {}               # host name -> _Slow
        self._long_waited = 0.0       # seconds slept for long Crawl-delays in the life of this fetcher
        self._lock = threading.Lock()
        self._browser_slots = threading.BoundedSemaphore(BROWSER_SLOTS)

    @classmethod
    def real(cls, on_event=None):
        """The fetcher that touches the network: system DNS, sockets, Chromium if there is one, pypdf if installed."""
        from .pdf import PypdfText
        guard = AddressGuard()
        return cls(guard, HttpTransport(guard), ChromiumBrowser(guard), PypdfText(), on_event=on_event)

    def close(self):
        if hasattr(self.browser, "close"):
            self.browser.close()

    # -- public

    def fetch(self, url):
        started = self.clock()
        state = {"final_url": url if isinstance(url, str) else ""}
        budget = _Budget(self.clock)
        try:
            fields = self._read(url, state, budget)
        except Refused as e:
            fields = {"ok": False, "reason": e.reason}
        except _Drop as e:
            fields = {"ok": False, "reason": e.reason, **e.fields}
        except Exception:      # noqa: BLE001  a page must never stop a route: it is dropped and the log says so
            fields = {"ok": False, "reason": "internal_error"}
        fields = {**{k: v for k, v in state.items() if k != "final_url"}, **fields}
        doc = PageDoc(url=url if isinstance(url, str) else "", final_url=state["final_url"],
                      seconds=round(self.clock() - started, 3), waited_seconds=round(budget.slept, 3), **fields)
        event = {"kind": "fetch", "url": doc.url, "final_url": doc.final_url, "ok": doc.ok, "reason": doc.reason,
                 "http_status": doc.http_status, "content_type": doc.content_type, "method": doc.method,
                 "sign_in": doc.sign_in, "blocked": doc.blocked, "word_count": doc.word_count, "sha256": doc.sha256,
                 "seconds": doc.seconds, "waited_seconds": doc.waited_seconds}
        with self._lock:
            self.events.append(event)
        if self.on_event:
            self.on_event(event)
        return doc

    def fetch_many(self, urls, workers=4):
        """The pages of `urls`, in the order asked. The per-host cap holds whatever `workers` is."""
        urls = list(urls)
        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
            return list(pool.map(self.fetch, urls))

    # -- one page

    def _read(self, url, state, budget):
        current = urllib.parse.urldefrag(url)[0] if isinstance(url, str) else url
        for _ in range(MAX_REDIRECTS + 1):
            if isinstance(current, str) and not current.isascii():
                try:
                    current = extract.ascii_url(current)      # `/wiki/Cálculo` is asked for as `/wiki/C%C3%A1lculo`
                except ValueError:
                    raise Refused("malformed") from None
            parts, host, _ = check_url(current)
            state["final_url"] = current
            ip = self.guard.resolve(host)
            site = self._host(parts.scheme, host)
            self._obey_robots(site, parts, ip, budget)
            answer = self._request(site, current, ip, budget, self._page_limit)
            location = answer.headers.get("location")
            if answer.status in REDIRECTS and location:
                try:
                    current = urllib.parse.urldefrag(urllib.parse.urljoin(current, location.strip()))[0]
                except ValueError:
                    raise Refused("malformed") from None
                continue
            break
        else:
            raise _Drop("too_many_redirects")
        budget.remaining()
        state["http_status"] = answer.status
        content_type = (answer.headers.get("content-type") or "").split(";")[0].strip().lower()
        state["content_type"] = re.sub(r"[^a-z0-9/+.\-]", "", content_type)[:60]
        if answer.status in NEVER_RETRY:
            raise _Drop(f"http_{answer.status}", blocked=True, sign_in=answer.status == 401)
        if answer.status != 200:
            raise _Drop(f"http_{answer.status}")
        if "challenge" in (answer.headers.get("cf-mitigated") or "").lower():
            raise _Drop("blocked_page", blocked=True)
        body = answer.body
        is_pdf = "pdf" in content_type or body.startswith(b"%PDF-")
        if not is_pdf and content_type not in TEXT_TYPES:
            raise _Drop(f"unsupported_type:{state['content_type'] or 'unknown'}")
        cap = MAX_PDF_BYTES if is_pdf else MAX_HTML_BYTES
        declared = answer.headers.get("content-length", "")
        if answer.truncated or len(body) > cap or (declared.isascii() and declared.isdigit() and int(declared) > cap):
            raise _Drop("too_large")
        encoding = (answer.headers.get("content-encoding") or "identity").strip().lower()
        if encoding in ("gzip", "x-gzip", "deflate"):
            try:
                body, too_large = _inflate(body, encoding, cap)
            except zlib.error:
                raise _Drop("network_error") from None
            if too_large:
                raise _Drop("too_large")
            is_pdf = is_pdf or body.startswith(b"%PDF-")
        elif encoding != "identity":
            raise _Drop("unsupported_encoding")
        if is_pdf:
            return self._pdf(body)
        if b"\x00" in body[:2048]:
            raise _Drop("unsupported_type:binary")
        text = _decode(body, answer.headers.get("content-type"))
        if content_type == "text/plain":
            parsed = extract.Parsed(text="\n".join(line.strip() for line in text.splitlines() if line.strip()))
        else:
            parsed = extract.parse_html(text, current)
        method = "http"
        self._classify(parsed, url, current)
        if len(parsed.text) < MIN_TEXT_CHARS:
            source = text.lower()
            if any(mark in source for mark in _CHALLENGE_SOURCE):
                raise _Drop("blocked_page", blocked=True)      # a challenge is never run, so never rendered
            if content_type == "text/plain" or self.browser is None or site.slow.delay is not None:
                raise _Drop("no_text")                         # the browser's requests would not keep a long delay
            parsed, method = self._render(current, url), "browser"
        return {"ok": True, "method": method, "text": parsed.text, "title": parsed.title, "headings": parsed.headings,
                "links": parsed.links, "word_count": extract.word_count(parsed.text),
                "sha256": hashlib.sha256(parsed.text.encode("utf-8")).hexdigest()}

    @staticmethod
    def _page_limit(headers):
        content_type = (headers.get("content-type") or "").split(";")[0].strip().lower()
        if "pdf" in content_type:
            return MAX_PDF_BYTES
        if content_type in TEXT_TYPES or content_type == "application/octet-stream":
            return MAX_HTML_BYTES
        return MAX_OTHER_BYTES

    @staticmethod
    def _classify(parsed, asked, final):
        """Raises _Drop for a page that is a sign-in wall or a block page: such a page was not read."""
        low = parsed.text.lower()
        short = len(parsed.text) < _SIGN_IN_MAX_CHARS
        moved = urllib.parse.urldefrag(asked)[0] != final
        if (moved and _SIGN_IN_PATH.search(urllib.parse.urlsplit(final).path)) or (
                short and (parsed.password_field or any(mark in low for mark in _SIGN_IN_TEXT))):
            raise _Drop("sign_in", sign_in=True)
        if len(parsed.text) < _BLOCK_MAX_CHARS and any(mark in low for mark in _BLOCK_TEXT):
            raise _Drop("blocked_page", blocked=True)

    def _pdf(self, body):
        if self.pdf is None:
            raise _Drop("pdf_reader_missing")
        try:
            pages = self.pdf.pages(body)
        except PdfError as e:
            raise _Drop(e.reason) from None
        text = "\n".join(page.strip() for page in pages if page.strip())
        if len(text) < MIN_TEXT_CHARS:
            raise _Drop("pdf_no_text")
        return {"ok": True, "method": "pdf", "text": text, "word_count": extract.word_count(text),
                "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest()}

    def _render(self, url, asked):
        """One browser read of an HTML page whose plain text was too short, and one retry if it comes back empty.

        The browser's own requests take the host's slots in the proxy, so none is held here.
        """
        for _ in range(2):
            with self._browser_slots:
                read = self.browser.dump_dom(url, BROWSER_SECONDS)
            if read.timed_out:
                raise _Drop("browser_timeout")
            if read.error:
                raise _Drop(read.error)
            if 'id="main-frame-error"' in read.dom:
                raise _Drop("browser_error")
            if any(mark in read.dom.lower() for mark in _CHALLENGE_SOURCE):
                raise _Drop("blocked_page", blocked=True)
            parsed = extract.parse_html(read.dom, url)
            self._classify(parsed, asked, url)
            if len(parsed.text) >= MIN_TEXT_CHARS:
                return parsed
        raise _Drop("no_text")

    # -- per host: robots.txt, two at a time, spaced

    def _host(self, scheme, host):
        host = host.rstrip(".")                        # `host.` is the same site: one robots.txt, one pace, one count
        with self._lock:
            if (scheme, host) not in self._hosts:      # robots.txt is per scheme and host; the slots are per host
                slow = self._slow.setdefault(host, _Slow())
                self._hosts[scheme, host] = _Host(self.guard.slots(host), slow)
            return self._hosts[scheme, host]

    def _request(self, site, url, ip, budget, limit, page=True):
        if site.slow.delay is not None:
            return self._request_slowly(site, url, ip, budget, limit, page)
        return self._take_slot(site, url, ip, budget, limit, spaced=True)

    def _request_slowly(self, site, url, ip, budget, limit, page):
        """One request to a host that asked for a long Crawl-delay: in turn, the whole delay after the previous one.

        Nothing is sent, and nothing is waited, for a request past the host's page limit or the run's waiting limit.
        """
        slow = site.slow
        budget.remaining()            # a fetch already out of time takes no place and reserves no wait
        if page:
            with slow.lock:
                if slow.pages >= LONG_DELAY_PAGES:
                    raise _Drop("robots_crawl_delay", blocked=True)
                slow.pages += 1
        queued = self.clock()
        with slow.turn:
            now = self.clock()
            budget.waited(now - queued, slept=False)      # another fetch's wait for this host: not this fetch's 20 s
            with slow.lock:
                wait = max(0.0, slow.next_start - now)
            with self._lock:
                if self._long_waited + wait > LONG_DELAY_WAIT_SECONDS:
                    raise _Drop("robots_crawl_delay", blocked=True)
                self._long_waited += wait
            if wait:
                self.sleep(wait)
                budget.waited(wait)
            return self._take_slot(site, url, ip, budget, limit, spaced=False)

    def _take_slot(self, site, url, ip, budget, limit, spaced):
        if not site.slots.acquire(timeout=FETCH_SECONDS):     # the host's two slots stayed taken (a browser read)
            raise _Drop("host_busy")
        try:
            return self._send(site, url, ip, budget, limit, spaced)
        finally:
            site.slots.release()
            slow = site.slow
            with slow.lock:           # also for a request sent before the host was known to be slow
                if slow.delay is not None:
                    slow.next_start = max(slow.next_start, self.clock() + slow.delay)

    def _send(self, site, url, ip, budget, limit, spaced=True):
        if spaced:
            with site.lock:
                now = self.clock()
                start = max(now, site.next_start)
                site.next_start = start + (site.delay if site.delay is not None else self.host_delay)
            if start > now:
                self.sleep(start - now)
                budget.waited(start - now)
        try:
            return self.transport.request(url, ip, {"User-Agent": USER_AGENT, "Accept-Language": "es,en;q=0.8"},
                                          limit, budget.remaining())
        except (Refused, _Drop):
            raise
        except TimeoutError:
            raise _Drop("timeout") from None
        except (OSError, http.client.HTTPException, ValueError):
            raise _Drop("network_error") from None

    def _obey_robots(self, site, parts, ip, budget):
        with site.robots_lock:
            if site.robots is None:
                site.robots = self._load_robots(site, parts, ip, budget)
                delay = getattr(site.robots, "crawl_delay", None)
                if delay is not None:
                    if delay > LONG_CRAWL_DELAY_CAP:
                        site.robots = "robots_crawl_delay"
                    elif delay > MAX_CRAWL_DELAY:
                        self._slow_down(site.slow, delay)
                    else:
                        site.delay = max(self.host_delay, delay)
        if isinstance(site.robots, str):
            raise _Drop(site.robots, blocked=True)
        path = urllib.parse.urlunsplit(("", "", parts.path or "/", parts.query, ""))
        if not site.robots.allowed(path):
            raise _Drop("robots_disallowed", blocked=True)

    def _slow_down(self, slow, delay):
        """From now on every request to this host name waits `delay`; the robots.txt request that just ended counts."""
        with slow.lock:
            slow.delay = max(slow.delay or 0.0, delay)
            slow.next_start = max(slow.next_start, self.clock() + slow.delay)

    def _load_robots(self, site, parts, ip, budget):
        """The host's rules, or the reason its pages may not be read. Asked once per host, behind the same checks.

        Stricter than RFC 9309 on purpose: a robots.txt that answers 401, 403, 429 or 451, fails or times out
        forbids the host for the life of this fetcher (one run); it is not asked again.
        """
        url = f"{parts.scheme}://{parts.netloc}/robots.txt"
        try:
            for _ in range(MAX_REDIRECTS + 1):
                answer = self._request(site, url, ip, budget, lambda headers: MAX_ROBOTS_BYTES, page=False)
                location = answer.headers.get("location")
                if answer.status in REDIRECTS and location:
                    url = urllib.parse.urldefrag(urllib.parse.urljoin(url, location.strip()))[0]
                    target, host, _ = check_url(url)
                    ip = self.guard.resolve(host)
                    site = self._host(target.scheme, host)     # the request is paced as one to the host it goes to
                    continue
                break
            else:
                return "robots_unavailable"
        except _Drop as e:                   # no room left to wait for a slow host is said as such
            return "robots_crawl_delay" if e.reason == "robots_crawl_delay" else "robots_unavailable"
        except (Refused, ValueError):
            return "robots_unavailable"
        if 200 <= answer.status < 300:
            return Robots(answer.body[:MAX_ROBOTS_BYTES].decode("utf-8", "replace"))
        if answer.status in NEVER_RETRY or answer.status >= 500 or answer.status < 200:
            return "robots_unavailable"      # the site refuses or is down: assume nothing is allowed
        return Robots("")                    # no robots.txt: nothing is disallowed


if __name__ == "__main__":   # by hand: python -m pipeline.fetch URL [URL ...] prints one log line per page
    import json
    import sys

    _fetcher = SafeFetcher.real(on_event=lambda event: print(json.dumps(event, ensure_ascii=False)))
    try:
        for _url in sys.argv[1:]:
            _fetcher.fetch(_url)
    finally:
        _fetcher.close()
