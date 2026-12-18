"""PIPE-002: the safe fetcher. Fake DNS, fake transport, fake browser, fake PDF reader; the only sockets opened are
loopback ones to servers this file starts (the filtering proxy and the real transport are tested against them).
"""
import http.server
import os
import socket
import sys
import tempfile
import threading
import time
import unittest

from pipeline import fetch
from pipeline.fetch import AddressGuard, BrowserRead, ChromiumBrowser, FilteringProxy, HttpTransport, Response, SafeFetcher
from pipeline.tests.fakes_fetch import (LONG_TEXT, PUBLIC_IP, FakeBrowser, FakePdf, FakeResolver, FakeTransport, html,
                                        page, redirect)

SITE = "https://sitio.test"
DNS = {"sitio.test": [PUBLIC_IP], "otro.test": ["93.184.216.35"], "interno.test": ["10.0.0.5"],
       "metadatos.test": ["169.254.169.254"], "mixto.test": [PUBLIC_IP, "192.168.1.10"]}


def make(pages, dns=None, browser=None, pdf=None, **kw):
    transport = FakeTransport(pages)
    browser = browser if browser is not None else FakeBrowser()
    kw.setdefault("host_delay", 0)
    fetcher = SafeFetcher(AddressGuard(FakeResolver(dns or DNS)), transport, browser=browser,
                          pdf=pdf if pdf is not None else FakePdf(), **kw)
    return fetcher, transport, browser


class FakeClock:
    def __init__(self):
        self.now = 1000.0

    def __call__(self):
        return self.now


class _Handler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"

    def do_GET(self):
        self.server.hits.append((self.path, dict(self.headers)))
        if self.path == "/grande":
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            try:
                for _ in range(64):
                    self.wfile.write(b"x" * 65536)
            except OSError:
                pass
            return
        if self.path == "/salta":
            self.send_response(302)
            self.send_header("Location", "http://interno.test/secreto")
            self.end_headers()
            return
        body = b"<html><body><p>hola desde el servidor local</p></body></html>"
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def local_server():
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
    server.hits = []
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


class Connector:
    """Stands for the network: the public test address leads to a local server; nothing else exists."""

    def __init__(self, routes):
        self.routes = routes      # {(ip, port): local port}
        self.asked = []

    def __call__(self, address, timeout=None):
        self.asked.append(address)
        if address not in self.routes:
            raise OSError("unreachable in tests")
        return socket.create_connection(("127.0.0.1", self.routes[address]), timeout=timeout)


def through_proxy(proxy, request):
    with socket.create_connection(proxy.address, timeout=5) as s:
        s.sendall(request.encode("ascii"))
        data = b""
        while True:
            try:
                chunk = s.recv(65536)
            except OSError:
                break
            if not chunk:
                break
            data += chunk
            if request.startswith("CONNECT") and b"\r\n\r\n" in data:
                break
        return data.decode("latin-1")


class AddressFilter(unittest.TestCase):
    def test_fetch_refuses_private_address(self):
        resolved = {"diez.test": "10.0.0.5", "casa.test": "192.168.1.1", "docker.test": "172.16.0.1",
                    "local.test": "127.0.0.1", "nube.test": "169.254.169.254", "seis.test": "::1",
                    "enlace.test": "fe80::1", "ula.test": "fc00::1", "cero.test": "0.0.0.0", "cgnat.test": "100.64.0.1",
                    "mapeada.test": "::ffff:127.0.0.1", "nat64.test": "64:ff9b::a00:5", "2130706433": "127.0.0.1",
                    "multi.test": "224.0.0.1"}
        dns = {**DNS, **{h: [ip] for h, ip in resolved.items()}}
        urls = [f"http://{h}/" for h in resolved] + [
            "http://mixto.test/", "http://127.0.0.1/", "http://10.0.0.5/admin", "http://[::1]/",
            "http://169.254.169.254/latest/meta-data/", "https://192.168.0.1/", "http://[::ffff:10.0.0.1]/",
            "http://localhost/", "http://0.0.0.0/"]
        for url in urls:
            with self.subTest(url=url):
                fetcher, transport, browser = make({url: page()}, dns={**dns, "localhost": ["127.0.0.1"]})
                doc = fetcher.fetch(url)
                self.assertFalse(doc.ok)
                self.assertEqual(doc.reason, "private_address")
                self.assertEqual(doc.text, "")
                self.assertEqual(transport.calls, [], "no request may leave, not even for robots.txt")
                self.assertEqual(browser.calls, [])

    def test_public_address_is_fetched_at_the_address_that_was_checked(self):
        fetcher, transport, _ = make({SITE + "/a": page()})
        doc = fetcher.fetch(SITE + "/a")
        self.assertTrue(doc.ok, doc.reason)
        self.assertIn("palabra7", doc.text)
        self.assertEqual({ip for _, ip, _ in transport.calls}, {PUBLIC_IP})

    def test_unknown_host_is_dropped(self):
        fetcher, transport, _ = make({})
        doc = fetcher.fetch("https://noexiste.test/")
        self.assertEqual((doc.ok, doc.reason), (False, "dns_failure"))
        self.assertEqual(transport.calls, [])

    def test_fetch_refuses_redirect_to_private(self):
        for target in ("http://interno.test/admin", "http://169.254.169.254/latest/meta-data/",
                       "http://127.0.0.1:80/", "http://metadatos.test/", "//interno.test/x"):
            with self.subTest(target=target):
                fetcher, transport, browser = make({SITE + "/sale": redirect(target),
                                                    "http://interno.test/admin": page("secreto interno")})
                doc = fetcher.fetch(SITE + "/sale")
                self.assertFalse(doc.ok)
                self.assertEqual(doc.reason, "private_address")
                self.assertNotIn("secreto", doc.text)
                self.assertEqual(transport.urls(), [SITE + "/sale"], "the redirect target must not be requested")
                self.assertEqual(browser.calls, [])

    def test_redirect_to_other_scheme_or_port_is_refused(self):
        for target, reason in (("file:///etc/passwd", "scheme"), ("ftp://sitio.test/x", "scheme"),
                               ("https://sitio.test:8443/x", "port"), ("javascript:alert(1)", "scheme")):
            with self.subTest(target=target):
                fetcher, transport, _ = make({SITE + "/sale": redirect(target)})
                doc = fetcher.fetch(SITE + "/sale")
                self.assertEqual((doc.ok, doc.reason), (False, reason))
                self.assertEqual(transport.urls(), [SITE + "/sale"])

    def test_public_redirect_is_followed_and_checked_again(self):
        fetcher, transport, _ = make({SITE + "/viejo": redirect("https://otro.test/nuevo", 301),
                                      "https://otro.test/robots.txt": html("User-agent: *\nDisallow: /privado/", ctype="text/plain"),
                                      "https://otro.test/nuevo": page("texto nuevo " + LONG_TEXT)})
        doc = fetcher.fetch(SITE + "/viejo")
        self.assertTrue(doc.ok, doc.reason)
        self.assertEqual(doc.final_url, "https://otro.test/nuevo")
        self.assertEqual(doc.url, SITE + "/viejo")
        self.assertIn("https://otro.test/robots.txt", transport.urls(robots=True))
        blocked, transport2, _ = make({SITE + "/viejo": redirect("https://otro.test/privado/x"),
                                       "https://otro.test/robots.txt": html("User-agent: *\nDisallow: /privado/", ctype="text/plain"),
                                       "https://otro.test/privado/x": page()})
        doc = blocked.fetch(SITE + "/viejo")
        self.assertEqual((doc.ok, doc.reason), (False, "robots_disallowed"))
        self.assertNotIn("https://otro.test/privado/x", transport2.urls())

    def test_redirect_chain_is_capped_at_five(self):
        pages = {f"{SITE}/r{i}": redirect(f"{SITE}/r{i + 1}") for i in range(10)}
        fetcher, transport, _ = make(pages)
        doc = fetcher.fetch(SITE + "/r0")
        self.assertEqual((doc.ok, doc.reason), (False, "too_many_redirects"))
        self.assertEqual(len(transport.urls()), 6)   # the page and five redirects

    def test_fetch_refuses_non_http_scheme(self):
        for url in ("file:///etc/passwd", "file://C:/Windows/win.ini", "ftp://sitio.test/a", "gopher://sitio.test/",
                    "javascript:alert(1)", "data:text/html,<p>hola</p>", "chrome://settings", "view-source:https://sitio.test/",
                    "//sitio.test/a", "sitio.test/a", "", "about:blank", "ws://sitio.test/"):
            with self.subTest(url=url):
                fetcher, transport, browser = make({})
                doc = fetcher.fetch(url)
                self.assertEqual((doc.ok, doc.reason), (False, "scheme"))
                self.assertEqual(transport.calls, [])
                self.assertEqual(browser.calls, [])

    def test_fetch_refuses_other_ports_and_userinfo(self):
        for url, reason in (("http://sitio.test:8080/", "port"), ("https://sitio.test:22/", "port"),
                            ("http://sitio.test:443/", "port"), ("https://sitio.test:6379/", "port"),
                            ("https://usuario:clave@sitio.test/", "userinfo"), ("https://sitio.test:abc/", "port")):
            with self.subTest(url=url):
                fetcher, transport, _ = make({})
                doc = fetcher.fetch(url)
                self.assertEqual((doc.ok, doc.reason), (False, reason))
                self.assertEqual(transport.calls, [])
        fetcher, transport, _ = make({"https://sitio.test:443/a": page()})
        self.assertTrue(fetcher.fetch("https://sitio.test:443/a").ok)


class Limits(unittest.TestCase):
    def test_oversized_page_is_dropped(self):
        big = b"<html><body>" + b"a " * (fetch.MAX_HTML_BYTES // 2) + b"</body></html>"
        cases = {"body": html(big), "declared": html("<p>x</p>", content_length=str(fetch.MAX_HTML_BYTES + 1)),
                 "truncated": Response(200, {"content-type": "text/html"}, b"<p>x</p>", truncated=True)}
        for name, answer in cases.items():
            with self.subTest(case=name):
                fetcher, _, browser = make({SITE + "/grande": answer})
                doc = fetcher.fetch(SITE + "/grande")
                self.assertEqual((doc.ok, doc.reason), (False, "too_large"))
                self.assertEqual(doc.text, "")
                self.assertEqual(browser.calls, [], "an oversized page is not handed to the browser either")
                self.assertEqual(fetcher.events[-1]["reason"], "too_large")
        limit = FakeTransport({})
        seen = []
        limit.request = lambda url, ip, headers, max_bytes_for, timeout: (
            seen.append((max_bytes_for({"content-type": "text/html"}), max_bytes_for({"content-type": "application/pdf"}),
                         max_bytes_for({"content-type": "video/mp4"}))) or page())
        SafeFetcher(AddressGuard(FakeResolver(DNS)), limit, browser=FakeBrowser(), pdf=FakePdf(), host_delay=0).fetch(SITE + "/a")
        self.assertEqual(seen[-1][0], fetch.MAX_HTML_BYTES)
        self.assertEqual(seen[-1][1], fetch.MAX_PDF_BYTES)
        self.assertLessEqual(seen[-1][2], fetch.MAX_HTML_BYTES)

    def test_slow_page_is_dropped(self):
        fetcher, _, browser = make({SITE + "/lenta": TimeoutError("timed out")})
        doc = fetcher.fetch(SITE + "/lenta")
        self.assertEqual((doc.ok, doc.reason), (False, "timeout"))
        self.assertEqual(browser.calls, [])
        clock = FakeClock()

        def slow_hop():
            clock.now += 12
            return redirect(SITE + "/lenta2")

        def slow_end():
            clock.now += 12
            return page()

        fetcher, transport, _ = make({SITE + "/lenta": slow_hop, SITE + "/lenta2": slow_end}, clock=clock)
        doc = fetcher.fetch(SITE + "/lenta")
        self.assertEqual((doc.ok, doc.reason), (False, "timeout"), "20 s is for the whole fetch, redirects included")
        timeouts = []
        probe = FakeTransport({})
        probe.request = lambda url, ip, headers, max_bytes_for, timeout: timeouts.append(timeout) or page()
        SafeFetcher(AddressGuard(FakeResolver(DNS)), probe, browser=FakeBrowser(), pdf=FakePdf(), host_delay=0).fetch(SITE + "/a")
        self.assertTrue(timeouts and all(0 < t <= fetch.FETCH_SECONDS for t in timeouts))

    def test_per_host_concurrency_is_capped(self):
        urls = [f"{SITE}/p{i}" for i in range(10)] + [f"https://otro.test/p{i}" for i in range(4)]
        transport = FakeTransport({u: page() for u in urls}, delay=0.05)
        fetcher = SafeFetcher(AddressGuard(FakeResolver(DNS)), transport, browser=FakeBrowser(), pdf=FakePdf(), host_delay=0)
        docs = fetcher.fetch_many(urls, workers=8)
        self.assertEqual([d.url for d in docs], urls, "results come back in the order asked")
        self.assertTrue(all(d.ok for d in docs))
        self.assertLessEqual(transport.peak["sitio.test"], 2)
        self.assertLessEqual(transport.peak["otro.test"], 2)
        self.assertEqual(fetch.PER_HOST, 2)

    def test_requests_to_one_host_are_spaced(self):
        clock, naps = FakeClock(), []

        def sleep(seconds):
            naps.append(seconds)
            clock.now += seconds

        fetcher, _, _ = make({SITE + "/a": page(), SITE + "/b": page()}, clock=clock, sleep=sleep, host_delay=0.5)
        fetcher.fetch(SITE + "/a")
        fetcher.fetch(SITE + "/b")
        self.assertTrue(naps and all(0 < n <= 0.5 for n in naps), naps)


class Robots(unittest.TestCase):
    RULES = "User-agent: *\nDisallow: /privado/\n"

    def robots(self, text=RULES, status=200):
        return html(text, status=status, ctype="text/plain")

    def test_robots_disallow_is_respected(self):
        fetcher, transport, browser = make({SITE + "/robots.txt": self.robots(), SITE + "/privado/x": page("oculto"),
                                            SITE + "/publico/x": page()})
        doc = fetcher.fetch(SITE + "/privado/x")
        self.assertEqual((doc.ok, doc.reason), (False, "robots_disallowed"))
        self.assertTrue(doc.blocked)
        self.assertEqual(doc.text, "")
        self.assertEqual(transport.urls(), [], "a disallowed page is never requested")
        self.assertEqual(browser.calls, [])
        self.assertTrue(fetcher.fetch(SITE + "/publico/x").ok)
        self.assertEqual(transport.urls(robots=True).count(SITE + "/robots.txt"), 1, "robots.txt is read once per host")

    def test_robots_group_for_our_agent_wins(self):
        rules = "User-agent: *\nAllow: /\n\nUser-agent: learnything-bot\nDisallow: /\n"
        fetcher, transport, _ = make({SITE + "/robots.txt": self.robots(rules), SITE + "/a": page()})
        self.assertEqual(fetcher.fetch(SITE + "/a").reason, "robots_disallowed")
        self.assertEqual(transport.urls(), [])

    def test_missing_robots_allows_and_broken_robots_forbids(self):
        fetcher, _, _ = make({SITE + "/a": page()})          # robots.txt answers 404
        self.assertTrue(fetcher.fetch(SITE + "/a").ok)
        for status in (401, 403, 429, 500, 503):
            with self.subTest(status=status):
                fetcher, transport, _ = make({SITE + "/robots.txt": self.robots("", status), SITE + "/a": page()})
                doc = fetcher.fetch(SITE + "/a")
                self.assertEqual((doc.ok, doc.reason), (False, "robots_unavailable"))
                self.assertEqual(transport.urls(), [])
        fetcher, transport, _ = make({SITE + "/robots.txt": TimeoutError("timed out"), SITE + "/a": page()})
        self.assertEqual(fetcher.fetch(SITE + "/a").reason, "robots_unavailable")

    def test_user_agent_is_honest_and_names_the_project(self):
        fetcher, transport, _ = make({SITE + "/robots.txt": self.robots(), SITE + "/a": page()})
        fetcher.fetch(SITE + "/a")
        agents = {h.get("User-Agent") for _, _, h in transport.calls}
        self.assertEqual(agents, {fetch.USER_AGENT})
        self.assertIn("learnything", fetch.USER_AGENT)
        for disguise in ("Mozilla", "Chrome/", "Safari", "Googlebot", "bingbot", "@"):
            self.assertNotIn(disguise, fetch.USER_AGENT)


class WhatCountsAsRead(unittest.TestCase):
    def test_sign_in_page_is_flagged(self):
        form = "<form><input type='text' name='u'><input type='password' name='p'><button>Entrar</button></form>"
        cases = {
            "redirect": {SITE + "/curso": redirect(SITE + "/login?next=/curso"), SITE + "/login?next=/curso": page()},
            "sso": {SITE + "/curso": redirect("https://otro.test/accounts/signin"), "https://otro.test/accounts/signin": page()},
            "form": {SITE + "/curso": html(f"<html><body><h1>Inicia sesión</h1>{form}</body></html>")},
            "wall": {SITE + "/curso": html("<html><body><p>Sign in to continue to the course.</p>"
                                           "<p>" + "menu " * 60 + "</p></body></html>")},
            "401": {SITE + "/curso": html("<p>auth</p>", status=401)},
        }
        for name, pages in cases.items():
            with self.subTest(case=name):
                fetcher, _, browser = make(pages)
                doc = fetcher.fetch(SITE + "/curso")
                self.assertTrue(doc.sign_in)
                self.assertFalse(doc.ok)
                self.assertEqual(doc.reason, "http_401" if name == "401" else "sign_in")
                self.assertEqual(doc.text, "", "a sign-in page is recorded as not read")
                self.assertEqual(browser.calls, [])
                self.assertTrue(fetcher.events[-1]["sign_in"])
        fetcher, _, _ = make({SITE + "/articulo": page("Cómo diseñar un formulario de login seguro. " + LONG_TEXT)})
        doc = fetcher.fetch(SITE + "/articulo")
        self.assertTrue(doc.ok and not doc.sign_in, "an article about logins is not a sign-in page")

    def test_blocked_status_is_recorded_and_never_retried(self):
        for status in (401, 403, 429, 451):
            with self.subTest(status=status):
                fetcher, transport, browser = make({SITE + "/a": html("<p>Access denied</p>", status=status)})
                doc = fetcher.fetch(SITE + "/a")
                self.assertEqual((doc.ok, doc.reason, doc.http_status), (False, f"http_{status}", status))
                self.assertTrue(doc.blocked)
                self.assertEqual(transport.urls(), [SITE + "/a"], "one request, no retry")
                self.assertEqual(browser.calls, [], "a refusal is never retried with a browser")
                self.assertEqual({h.get("User-Agent") for _, _, h in transport.calls}, {fetch.USER_AGENT})

    def test_challenge_page_is_not_read_and_not_rendered(self):
        for body in ("<title>Just a moment...</title><p>Verify you are human</p>", "<p>Please complete the CAPTCHA</p>",
                     "<h1>Access Denied</h1><p>You don't have permission to access this page.</p>"):
            with self.subTest(body=body):
                fetcher, _, browser = make({SITE + "/a": html(f"<html><body>{body}</body></html>")})
                doc = fetcher.fetch(SITE + "/a")
                self.assertEqual((doc.ok, doc.reason), (False, "blocked_page"))
                self.assertTrue(doc.blocked)
                self.assertEqual(browser.calls, [])

    def test_other_http_errors_are_dropped_with_their_status(self):
        for status in (404, 410, 500, 503):
            fetcher, transport, browser = make({SITE + "/a": html("<p>error</p>", status=status)})
            doc = fetcher.fetch(SITE + "/a")
            self.assertEqual((doc.ok, doc.reason), (False, f"http_{status}"))
            self.assertFalse(doc.blocked)
            self.assertEqual((transport.urls(), browser.calls), ([SITE + "/a"], []))

    def test_short_page_is_retried_once_with_browser(self):
        shell = html("<html><body><div id='app'></div><script>render()</script></body></html>")
        dom = f"<html><body><div id='app'><h1>Curso</h1><p>{LONG_TEXT}</p></div></body></html>"
        fetcher, _, browser = make({SITE + "/app": shell}, browser=FakeBrowser({SITE + "/app": [dom]}))
        doc = fetcher.fetch(SITE + "/app")
        self.assertTrue(doc.ok, doc.reason)
        self.assertEqual(doc.method, "browser")
        self.assertIn("palabra7", doc.text)
        self.assertEqual(browser.calls, [SITE + "/app"])
        fetcher, _, browser = make({SITE + "/a": page()})
        self.assertEqual(fetcher.fetch(SITE + "/a").method, "http")
        self.assertEqual(browser.calls, [], "a page that plain HTTP reads never reaches the browser")
        fetcher, _, browser = make({SITE + "/sale": redirect(SITE + "/app"), SITE + "/app": shell},
                                   browser=FakeBrowser({SITE + "/app": [dom]}))
        fetcher.fetch(SITE + "/sale")
        self.assertEqual(browser.calls, [SITE + "/app"], "the browser gets the address that was checked last")
        no_browser = SafeFetcher(AddressGuard(FakeResolver(DNS)), FakeTransport({SITE + "/app": shell}), browser=None,
                                 pdf=FakePdf(), host_delay=0)
        self.assertEqual(no_browser.fetch(SITE + "/app").reason, "no_text")

    def test_empty_browser_read_retried_once(self):
        shell = html("<html><body><div id='app'></div></body></html>")
        dom = f"<html><body><p>{LONG_TEXT}</p></body></html>"
        fetcher, _, browser = make({SITE + "/app": shell}, browser=FakeBrowser({SITE + "/app": ["<html><body></body></html>", dom]}))
        doc = fetcher.fetch(SITE + "/app")
        self.assertTrue(doc.ok, doc.reason)
        self.assertEqual(len(browser.calls), 2)
        fetcher, _, browser = make({SITE + "/app": shell}, browser=FakeBrowser({SITE + "/app": ["<html></html>"]}))
        doc = fetcher.fetch(SITE + "/app")
        self.assertEqual((doc.ok, doc.reason), (False, "no_text"))
        self.assertEqual(len(browser.calls), 2, "one read and one retry, never a third")
        error = '<html><body><div id="main-frame-error">ERR_TUNNEL_CONNECTION_FAILED</div></body></html>'
        fetcher, _, browser = make({SITE + "/app": shell}, browser=FakeBrowser({SITE + "/app": [error]}))
        doc = fetcher.fetch(SITE + "/app")
        self.assertEqual((doc.ok, doc.reason), (False, "browser_error"))
        self.assertEqual(len(browser.calls), 1, "a refused or failed load is not an empty read")

    def test_non_html_download_is_not_rendered(self):
        answers = {"zip": Response(200, {"content-type": "application/zip"}, b"PK\x03\x04" + b"\0" * 64),
                   "image": Response(200, {"content-type": "image/png"}, b"\x89PNG\r\n" + b"\0" * 64),
                   "binary": Response(200, {"content-type": "application/octet-stream"}, b"MZ" + b"\0" * 64),
                   "no type": Response(200, {}, b"\x7fELF" + b"\0" * 64),
                   "lying type": Response(200, {"content-type": "text/html"}, b"PK\x03\x04" + b"\0" * 64),
                   "video": Response(200, {"content-type": "video/mp4"}, b"\0\0\0 ftypisom" + b"\0" * 64)}
        for name, answer in answers.items():
            with self.subTest(case=name):
                fetcher, _, browser = make({SITE + "/archivo": answer})
                doc = fetcher.fetch(SITE + "/archivo")
                self.assertFalse(doc.ok)
                self.assertTrue(doc.reason.startswith("unsupported_type"), doc.reason)
                self.assertEqual(doc.text, "")
                self.assertEqual(browser.calls, [], "a download is never handed to the browser")
                event = fetcher.events[-1]
                self.assertEqual((event["url"], event["ok"]), (SITE + "/archivo", False))
                self.assertTrue(event["reason"].startswith("unsupported_type"))
        fetcher, _, browser = make({SITE + "/notas.txt": html(LONG_TEXT, ctype="text/plain")})
        self.assertTrue(fetcher.fetch(SITE + "/notas.txt").ok, "plain text is read as text")

    def test_pdf_text_through_seam(self):
        pdf_bytes = b"%PDF-1.7\n" + b"0" * 2000
        pdf = FakePdf(pages=["Capítulo 1. " + LONG_TEXT, "Respuestas: 1) 42"])
        fetcher, _, browser = make({SITE + "/libro.pdf": Response(200, {"content-type": "application/pdf"}, pdf_bytes)}, pdf=pdf)
        doc = fetcher.fetch(SITE + "/libro.pdf")
        self.assertTrue(doc.ok, doc.reason)
        self.assertEqual(doc.method, "pdf")
        self.assertIn("Capítulo 1.", doc.text)
        self.assertIn("Respuestas: 1) 42", doc.text)
        self.assertEqual(pdf.sizes, [len(pdf_bytes)])
        self.assertEqual(browser.calls, [], "a PDF is never rendered")
        sniffed = FakePdf()
        fetcher, _, _ = make({SITE + "/d": Response(200, {"content-type": "application/octet-stream"}, pdf_bytes)}, pdf=sniffed)
        self.assertEqual(fetcher.fetch(SITE + "/d").method, "pdf", "a PDF is recognised by its first bytes too")
        for reason, kw in (("pdf_unreadable", {"error": "pdf_unreadable"}), ("pdf_reader_missing", {"error": "pdf_reader_missing"}),
                           ("pdf_no_text", {"pages": ["", " "]})):
            with self.subTest(reason=reason):
                fetcher, _, browser = make({SITE + "/x.pdf": Response(200, {"content-type": "application/pdf"}, pdf_bytes)},
                                           pdf=FakePdf(**kw))
                doc = fetcher.fetch(SITE + "/x.pdf")
                self.assertEqual((doc.ok, doc.reason, doc.text), (False, reason, ""))
                self.assertEqual(browser.calls, [])
        unused = FakePdf()
        fetcher, _, _ = make({SITE + "/enorme.pdf": Response(200, {"content-type": "application/pdf",
                                                                    "content-length": str(fetch.MAX_PDF_BYTES + 1)}, pdf_bytes)},
                             pdf=unused)
        self.assertEqual(fetcher.fetch(SITE + "/enorme.pdf").reason, "too_large")
        self.assertEqual(unused.sizes, [])
        self.assertEqual(fetch.MAX_PDF_BYTES, 40 * 1024 * 1024)
        none = SafeFetcher(AddressGuard(FakeResolver(DNS)), FakeTransport(
            {SITE + "/x.pdf": Response(200, {"content-type": "application/pdf"}, pdf_bytes)}), browser=FakeBrowser(),
            pdf=None, host_delay=0)
        self.assertEqual(none.fetch(SITE + "/x.pdf").reason, "pdf_reader_missing")

    def test_every_fetch_is_logged_with_reason_and_hash(self):
        seen = []
        fetcher, _, _ = make({SITE + "/a": page(), SITE + "/b": html("<p>x</p>", status=404)}, on_event=seen.append)
        ok, bad = fetcher.fetch(SITE + "/a"), fetcher.fetch(SITE + "/b")
        self.assertEqual(seen, fetcher.events)
        self.assertEqual([(e["url"], e["ok"], e["reason"]) for e in seen], [(SITE + "/a", True, ""), (SITE + "/b", False, "http_404")])
        self.assertEqual(seen[0]["sha256"], ok.sha256)
        self.assertEqual(len(ok.sha256), 64)
        self.assertEqual(bad.sha256, "")
        self.assertNotIn("text", seen[0], "page text stays out of the log")
        self.assertGreater(ok.word_count, 100)

    def test_transport_failure_is_a_dropped_page_not_a_crash(self):
        for error in (OSError("connection reset"), ConnectionRefusedError(), ValueError("bad header")):
            fetcher, _, _ = make({SITE + "/a": error})
            doc = fetcher.fetch(SITE + "/a")
            self.assertEqual((doc.ok, doc.reason), (False, "network_error"))


class BrowserAndProxy(unittest.TestCase):
    def test_browser_read_is_killed_at_timeout(self):
        shell = html("<html><body><div id='app'></div></body></html>")
        hung = FakeBrowser({SITE + "/app": [BrowserRead(dom="", timed_out=True)]})
        fetcher, _, browser = make({SITE + "/app": shell}, browser=hung)
        doc = fetcher.fetch(SITE + "/app")
        self.assertEqual((doc.ok, doc.reason), (False, "browser_timeout"))
        self.assertEqual(len(browser.calls), 1, "a killed read is not retried")
        self.assertEqual(fetcher.events[-1]["reason"], "browser_timeout")
        self.assertEqual(fetch.BROWSER_SECONDS, 30)
        with tempfile.TemporaryDirectory() as tmp:
            beat = os.path.join(tmp, "beat.txt")
            script = os.path.join(tmp, "hang.py")
            with open(script, "w", encoding="utf-8") as fh:
                fh.write("import sys, time\nn = 0\nwhile True:\n    n += 1\n    open(sys.argv[1], 'w').write(str(n))\n"
                         "    time.sleep(0.05)\n")
            browser = ChromiumBrowser(AddressGuard(FakeResolver(DNS)), command=[sys.executable, script, beat])
            try:
                started = time.monotonic()
                read = browser.dump_dom(SITE + "/app", timeout=1.5)
                elapsed = time.monotonic() - started
            finally:
                browser.close()
            self.assertTrue(read.timed_out)
            self.assertEqual(read.dom, "")
            self.assertLess(elapsed, 15)
            self.assertTrue(os.path.exists(beat), "the process did run")
            time.sleep(0.3)
            before = open(beat).read()
            time.sleep(0.4)
            self.assertEqual(open(beat).read(), before, "the process is dead: its heartbeat stopped")

    def test_browser_is_started_behind_the_proxy_without_loopback_bypass(self):
        browser = ChromiumBrowser(AddressGuard(FakeResolver(DNS)), command=["chromium"])
        try:
            args = browser.arguments(SITE + "/app", "C:/tmp/perfil")
            host, port = browser.proxy.address
        finally:
            browser.close()
        self.assertEqual(host, "127.0.0.1")
        self.assertIn(f"--proxy-server=http://127.0.0.1:{port}", args)
        self.assertIn("--proxy-bypass-list=<-loopback>", args)
        self.assertIn("--dump-dom", args)
        self.assertIn(f"--user-agent={fetch.USER_AGENT}", args)
        self.assertEqual(args[-1], SITE + "/app")
        self.assertTrue(any(a.startswith("--user-data-dir=") for a in args), "a fresh profile per read")
        joined = " ".join(args).lower()
        for forbidden in ("stealth", "--no-proxy-server", "automationcontrolled", "--disable-web-security",
                          "--ignore-certificate-errors"):
            self.assertNotIn(forbidden, joined)

    def test_browser_subrequest_to_private_address_is_refused(self):
        public, secret = local_server(), local_server()
        self.addCleanup(public.shutdown)
        self.addCleanup(secret.shutdown)
        connector = Connector({(PUBLIC_IP, 80): public.server_address[1], (PUBLIC_IP, 443): public.server_address[1],
                               ("10.0.0.5", 80): secret.server_address[1], ("127.0.0.1", 80): secret.server_address[1],
                               ("169.254.169.254", 80): secret.server_address[1],
                               ("127.0.0.1", secret.server_address[1]): secret.server_address[1]})
        proxy = FilteringProxy(AddressGuard(FakeResolver(DNS), connector))
        proxy.start()
        self.addCleanup(proxy.stop)
        answer = through_proxy(proxy, "GET http://sitio.test/pagina HTTP/1.1\r\nHost: sitio.test\r\n\r\n")
        self.assertIn(" 200 ", answer.split("\r\n")[0])
        self.assertIn("hola desde el servidor local", answer)
        self.assertEqual(connector.asked[-1], (PUBLIC_IP, 80), "the proxy connects to the address it checked")
        secret_port = secret.server_address[1]
        refused = [f"GET http://interno.test/secreto HTTP/1.1\r\nHost: interno.test\r\n\r\n",
                   "GET http://169.254.169.254/latest/meta-data/ HTTP/1.1\r\nHost: 169.254.169.254\r\n\r\n",
                   "GET http://127.0.0.1/secreto HTTP/1.1\r\nHost: 127.0.0.1\r\n\r\n",
                   f"GET http://127.0.0.1:{secret_port}/secreto HTTP/1.1\r\nHost: 127.0.0.1\r\n\r\n",
                   "GET http://localhost/secreto HTTP/1.1\r\nHost: localhost\r\n\r\n",
                   "GET http://mixto.test/ HTTP/1.1\r\nHost: mixto.test\r\n\r\n",
                   "GET http://sitio.test:8080/ HTTP/1.1\r\nHost: sitio.test\r\n\r\n",
                   "GET /secreto HTTP/1.1\r\nHost: 127.0.0.1\r\n\r\n",
                   "GET ftp://sitio.test/a HTTP/1.1\r\nHost: sitio.test\r\n\r\n",
                   "CONNECT interno.test:443 HTTP/1.1\r\nHost: interno.test:443\r\n\r\n",
                   "CONNECT 10.0.0.5:443 HTTP/1.1\r\nHost: 10.0.0.5:443\r\n\r\n",
                   "CONNECT 127.0.0.1:443 HTTP/1.1\r\nHost: 127.0.0.1:443\r\n\r\n",
                   "CONNECT [::1]:443 HTTP/1.1\r\nHost: [::1]:443\r\n\r\n",
                   "CONNECT 169.254.169.254:80 HTTP/1.1\r\nHost: 169.254.169.254:80\r\n\r\n",
                   "CONNECT sitio.test:22 HTTP/1.1\r\nHost: sitio.test:22\r\n\r\n",
                   "CONNECT sitio.test:8443 HTTP/1.1\r\nHost: sitio.test:8443\r\n\r\n",
                   "POST http://sitio.test/formulario HTTP/1.1\r\nHost: sitio.test\r\nContent-Length: 0\r\n\r\n"]
        asked_before = list(connector.asked)
        for request in refused:
            with self.subTest(request=request.split("\r\n")[0]):
                answer = through_proxy(proxy, request)
                self.assertIn(" 403 ", answer.split("\r\n")[0] + " ")
                self.assertNotIn("hola desde", answer)
        self.assertEqual(secret.hits, [], "nothing reached the private server")
        self.assertEqual(connector.asked, asked_before, "no connection was even attempted for a refused request")
        self.assertEqual(len(proxy.refused), len(refused))
        self.assertTrue(all(r["reason"] for r in proxy.refused))
        tunnel = through_proxy(proxy, "CONNECT sitio.test:443 HTTP/1.1\r\nHost: sitio.test:443\r\n\r\n")
        self.assertIn(" 200 ", tunnel.split("\r\n")[0])
        self.assertEqual(connector.asked[-1], (PUBLIC_IP, 443))

    def test_proxy_listens_on_loopback_only(self):
        proxy = FilteringProxy(AddressGuard(FakeResolver(DNS), Connector({})))
        proxy.start()
        try:
            self.assertEqual(proxy.address[0], "127.0.0.1")
        finally:
            proxy.stop()


class RealTransport(unittest.TestCase):
    """HttpTransport against a local server: the connector stands for the network."""

    def setUp(self):
        self.server = local_server()
        self.addCleanup(self.server.shutdown)
        self.connector = Connector({(PUBLIC_IP, 80): self.server.server_address[1]})
        self.transport = HttpTransport(AddressGuard(FakeResolver(DNS), self.connector))

    def get(self, path, limit=fetch.MAX_HTML_BYTES):
        return self.transport.request("http://sitio.test" + path, PUBLIC_IP, {"User-Agent": fetch.USER_AGENT},
                                      lambda headers: limit, 5)

    def test_connects_to_the_checked_address_and_sends_host_and_agent(self):
        answer = self.get("/pagina?x=1")
        self.assertEqual(answer.status, 200)
        self.assertIn(b"hola desde el servidor local", answer.body)
        self.assertFalse(answer.truncated)
        self.assertEqual(self.connector.asked, [(PUBLIC_IP, 80)], "connects to the address given, never resolves again")
        path, headers = self.server.hits[0]
        self.assertEqual(path, "/pagina?x=1")
        self.assertEqual(headers.get("Host"), "sitio.test")
        self.assertEqual(headers.get("User-Agent"), fetch.USER_AGENT)
        self.assertNotIn("Cookie", headers)

    def test_stops_reading_at_the_cap(self):
        answer = self.get("/grande", limit=100_000)
        self.assertTrue(answer.truncated)
        self.assertLessEqual(len(answer.body), 100_000 + 65536)

    def test_does_not_follow_redirects_itself(self):
        answer = self.get("/salta")
        self.assertEqual(answer.status, 302)
        self.assertEqual(answer.headers.get("location"), "http://interno.test/secreto")
        self.assertEqual(len(self.server.hits), 1)
        self.assertEqual(self.connector.asked, [(PUBLIC_IP, 80)])

    def test_refuses_a_private_address_even_if_called_directly(self):
        with self.assertRaises(fetch.Refused):
            self.transport.request("http://interno.test/", "10.0.0.5", {}, lambda h: 1000, 5)
        self.assertEqual(self.connector.asked, [])


if __name__ == "__main__":
    unittest.main()
