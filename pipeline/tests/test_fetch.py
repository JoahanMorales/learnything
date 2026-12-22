"""PIPE-002: the safe fetcher. Fake DNS, fake transport, fake browser, fake PDF reader; the only sockets opened are
loopback ones to servers this file starts (the filtering proxy and the real transport are tested against them).
"""
import http.server
import os
import re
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


class RobotsRules(unittest.TestCase):
    def test_longest_match_wildcards_and_end_anchor(self):
        rules = fetch.Robots("User-agent: *\nDisallow: /w/\nAllow: /w/publico/\nDisallow: /*?diff=\nDisallow: /*.pdf$\n"
                             "Disallow: /a*/b*/c\n# comentario\nDisallow:\n")
        for path, allowed in (("/wiki/Foto", True), ("/w/index.php", False), ("/w/publico/x", True),
                              ("/wiki/Foto?diff=123", False), ("/wiki/Foto?oldid=1", True), ("/docs/guia.pdf", False),
                              ("/docs/guia.pdf?x=1", True), ("/a1/b2/c", False), ("/a1/c", True), ("/", True)):
            with self.subTest(path=path):
                self.assertEqual(rules.allowed(path), allowed)

    def test_groups_and_agents(self):
        text = ("User-agent: Googlebot\nUser-agent: Otro\nDisallow: /solo-ellos/\n\n"
                "User-agent: *\nDisallow: /todos/\nCrawl-delay: 3\n\n"
                "User-agent: LEARNYTHING-BOT\nDisallow: /nosotros/\nCrawl-delay: 2\n")
        rules = fetch.Robots(text)
        self.assertFalse(rules.allowed("/nosotros/x"))
        self.assertTrue(rules.allowed("/todos/x"), "our own group replaces the general one (RFC 9309)")
        self.assertTrue(rules.allowed("/solo-ellos/x"))
        self.assertEqual(rules.crawl_delay, 2)
        general = fetch.Robots("User-agent: Googlebot\nDisallow: /\n\nUser-agent: *\nDisallow: /todos/\n")
        self.assertFalse(general.allowed("/todos/x"))
        self.assertTrue(general.allowed("/otra"))
        self.assertIsNone(general.crawl_delay)

    def test_hostile_robots_is_cheap_and_never_widens_access(self):
        bomb = "User-agent: *\n" + "Disallow: /" + "*a" * 60 + "\n" + "Allow: /" + "*b" * 60 + "\n" + "Disallow: /x\n" * 50000
        started = time.monotonic()
        rules = fetch.Robots(bomb)
        self.assertFalse(rules.allowed("/" + "a" * 5000 + "!"), "a pattern too costly to match is read as its prefix")
        self.assertLess(time.monotonic() - started, 5)
        self.assertLessEqual(len(rules.rules), fetch.Robots.MAX_RULES)

    def test_crawl_delay_is_obeyed_or_the_host_is_left_alone(self):
        clock, naps = FakeClock(), []

        def sleep(seconds):
            naps.append(seconds)
            clock.now += seconds

        slow = html("User-agent: *\nCrawl-delay: 4\n", ctype="text/plain")
        fetcher, _, _ = make({SITE + "/robots.txt": slow, SITE + "/a": page(), SITE + "/b": page()}, clock=clock, sleep=sleep)
        self.assertTrue(fetcher.fetch(SITE + "/a").ok)
        self.assertTrue(fetcher.fetch(SITE + "/b").ok, "waiting politely does not count against the 20 s of a fetch")
        self.assertEqual(naps[-1], 4)
        glacial = html("User-agent: *\nCrawl-delay: 600\n", ctype="text/plain")
        fetcher, transport, _ = make({SITE + "/robots.txt": glacial, SITE + "/a": page()})
        doc = fetcher.fetch(SITE + "/a")
        self.assertEqual((doc.ok, doc.reason), (False, "robots_crawl_delay"))
        self.assertEqual(transport.urls(), [])

    def test_robots_redirect_to_a_private_address_forbids_the_host(self):
        fetcher, transport, _ = make({SITE + "/robots.txt": redirect("http://interno.test/robots.txt"),
                                      "http://interno.test/robots.txt": html("User-agent: *\nAllow: /", ctype="text/plain"),
                                      SITE + "/a": page()})
        self.assertEqual(fetcher.fetch(SITE + "/a").reason, "robots_unavailable")
        self.assertEqual([u for u, _, _ in transport.calls], [SITE + "/robots.txt"])


class Compression(unittest.TestCase):
    def test_compressed_page_is_read_and_a_bomb_is_dropped(self):
        import gzip
        import zlib
        body = page().body
        for encoding, packed in (("gzip", gzip.compress(body)), ("deflate", zlib.compress(body)),
                                 ("deflate", zlib.compress(body)[2:-4])):
            fetcher, _, _ = make({SITE + "/a": Response(200, {"content-type": "text/html", "content-encoding": encoding}, packed)})
            doc = fetcher.fetch(SITE + "/a")
            self.assertTrue(doc.ok, (encoding, doc.reason))
            self.assertIn("palabra7", doc.text)
        bomb = gzip.compress(b"a" * (fetch.MAX_HTML_BYTES * 4))
        self.assertLess(len(bomb), 100_000)
        fetcher, _, browser = make({SITE + "/a": Response(200, {"content-type": "text/html", "content-encoding": "gzip"}, bomb)})
        self.assertEqual(fetcher.fetch(SITE + "/a").reason, "too_large")
        self.assertEqual(browser.calls, [])
        fetcher, _, _ = make({SITE + "/a": Response(200, {"content-type": "text/html", "content-encoding": "gzip"}, b"no es gzip")})
        self.assertEqual(fetcher.fetch(SITE + "/a").reason, "network_error")
        fetcher, _, _ = make({SITE + "/a": Response(200, {"content-type": "text/html", "content-encoding": "br"}, b"\x1b\x00")})
        self.assertEqual(fetcher.fetch(SITE + "/a").reason, "unsupported_encoding")

    def test_charset_comes_from_the_header_then_the_page(self):
        latin = "<html><body><p>Exposición y composición. " + LONG_TEXT + "</p></body></html>"
        cases = (({"content-type": "text/html; charset=ISO-8859-1"}, latin.encode("latin-1")),
                 ({"content-type": "text/html"}, ('<meta charset="windows-1252">' + latin).encode("cp1252")),
                 ({"content-type": "text/html; charset=no-existe"}, latin.encode("utf-8")),
                 ({"content-type": "text/html"}, latin.encode("utf-8")))
        for headers, body in cases:
            fetcher, _, _ = make({SITE + "/a": Response(200, headers, body)})
            self.assertIn("Exposición y composición.", fetcher.fetch(SITE + "/a").text, headers)


class Addresses(unittest.TestCase):
    def test_public_address_table(self):
        public = ("93.184.216.34", "8.8.8.8", "2606:4700:4700::1111", "[2606:4700:4700::1111]", "::ffff:8.8.8.8")
        private = ("10.0.0.1", "172.31.255.255", "192.168.0.1", "127.0.0.1", "127.255.255.254", "169.254.169.254",
                   "0.0.0.0", "100.64.0.1", "192.0.2.1", "198.18.0.1", "224.0.0.1", "240.0.0.1", "255.255.255.255",
                   "::1", "::", "fe80::1", "fe80::1%eth0", "fc00::1", "fd12:3456::1", "::ffff:10.0.0.1",
                   "::ffff:169.254.169.254", "64:ff9b::7f00:1", "2002:7f00:1::", "2001:0:4136:e378:8000:63bf:3fff:fdd2",
                   "ff02::1", "2001:db8::1", "", "no-es-ip", "1.2.3", "0x7f.0.0.1", "127.1")
        for address in public:
            self.assertTrue(fetch.public_address(address), address)
        for address in private:
            self.assertFalse(fetch.public_address(address), address)

    def test_odd_addresses_are_refused_before_any_lookup(self):
        resolver = FakeResolver(DNS)
        guard = AddressGuard(resolver)
        for url in ("http://sitio.test\\@interno.test/", "http://sitio.test /a", "http://sitio.test/a\nHost: x",
                    "http://sitio.test\t/", "http:///sin-host", "http://[::1", "https://sitio.test:99999/",
                    "http://usuario@sitio.test/", "HTTP://sitio.test:8080/", None, 42):
            with self.subTest(url=url):
                fetcher = SafeFetcher(guard, FakeTransport({}), browser=FakeBrowser(), pdf=FakePdf(), host_delay=0)
                doc = fetcher.fetch(url)
                self.assertFalse(doc.ok)
                self.assertIn(doc.reason, ("malformed", "scheme", "port", "userinfo"))
        self.assertEqual(resolver.asked, [])

    def test_guard_connects_only_to_public_addresses_on_web_ports(self):
        connector = Connector({})
        guard = AddressGuard(FakeResolver(DNS), connector)
        for host, port in (("interno.test", 80), ("sitio.test", 22), ("sitio.test", 8080), ("127.0.0.1", 80),
                           ("mixto.test", 443), ("noexiste.test", 80)):
            with self.assertRaises(fetch.Refused):
                guard.connect(host, port, 1)
        for ip, port in (("10.0.0.5", 80), (PUBLIC_IP, 25), ("::1", 443)):
            with self.assertRaises(fetch.Refused):
                guard.connect_checked(ip, port, 1)
        self.assertEqual(connector.asked, [])


class PdfReader(unittest.TestCase):
    """PypdfText runs the reader in a child process; here the child is a script that stands for pypdf."""

    def reader(self, body, timeout=20):
        from pipeline.pdf import PypdfText
        tmp = tempfile.mkdtemp()
        self.addCleanup(lambda: __import__("shutil").rmtree(tmp, ignore_errors=True))
        script = os.path.join(tmp, "child.py")
        with open(script, "w", encoding="utf-8") as fh:
            fh.write(body)
        return PypdfText(timeout=timeout, command=[sys.executable, script])

    def test_pages_come_back_from_the_child(self):
        child = ("import json, sys\ndata = sys.stdin.buffer.read()\n"
                 "sys.stdout.write(json.dumps([data[:8].decode('ascii'), 'página dos', sys.argv[1], sys.argv[2]]))\n")
        from pipeline import pdf
        pages = self.reader(child).pages(b"%PDF-1.7 contenido")
        self.assertEqual(pages, ["%PDF-1.7", "página dos", str(pdf.MAX_PDF_PAGES), str(pdf.MAX_PDF_TEXT_CHARS)])

    def test_failures_have_a_reason(self):
        from pipeline.pdf import PdfError, PypdfText
        cases = {"pdf_reader_missing": "import sys\nsys.exit(3)\n", "pdf_unreadable": "import sys\nsys.exit(4)\n",
                 "pdf_timeout": "import time\ntime.sleep(60)\n"}
        for reason, child in cases.items():
            with self.subTest(reason=reason):
                with self.assertRaises(PdfError) as caught:
                    self.reader(child, timeout=1.5).pages(b"%PDF-")
                self.assertEqual(caught.exception.reason, reason)
        for garbage in ("print('no es json')\n", "print('{\"a\": 1}')\n", "print('[1, 2]')\n", "raise RuntimeError('x')\n"):
            with self.assertRaises(PdfError) as caught:
                self.reader(garbage).pages(b"%PDF-")
            self.assertEqual(caught.exception.reason, "pdf_unreadable")
        with self.assertRaises(PdfError) as caught:
            PypdfText(command=[os.path.join(tempfile.gettempdir(), "no-existe-este-programa")]).pages(b"%PDF-")
        self.assertEqual(caught.exception.reason, "pdf_reader_missing")

    def test_pypdf_is_named_in_one_module_and_never_imported_in_process(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        importing = re.compile(r"^\s*(?:import|from)\s+pypdf\b", re.M)
        users = [name for name in sorted(os.listdir(root)) if name.endswith(".py")
                 and importing.search(open(os.path.join(root, name), encoding="utf-8").read())]
        self.assertEqual(users, ["pdf.py"])
        source = open(os.path.join(root, "pdf.py"), encoding="utf-8").read()
        self.assertNotIn("\nimport pypdf", source.split('_CHILD = r"""')[0])
        with open(os.path.join(root, "requirements.txt"), encoding="utf-8") as fh:
            pins = [line.strip() for line in fh if line.strip() and not line.startswith("#")]
        self.assertEqual(len(pins), 1, "pypdf is the pipeline's one dependency")
        self.assertRegex(pins[0], r"^pypdf==\d+\.\d+\.\d+ --hash=sha256:[0-9a-f]{64}( --hash=sha256:[0-9a-f]{64})*$")


class ReviewFindings(unittest.TestCase):
    """Security review of 2a0e746: each test is one of its findings."""

    SHELL = "<html><body><div id='app'></div>{}</body></html>"

    def test_challenge_page_never_reaches_the_browser(self):
        dom = f"<html><body><p>{LONG_TEXT}</p></body></html>"
        challenges = (
            "<noscript>Enable JavaScript and cookies to continue</noscript><script>solve()</script>",
            "<script src='/cdn-cgi/challenge-platform/h/b/orchestrate/chl_page/v1'></script>",
            "<script>window._cf_chl_opt = {}</script>",
            "<script src='https://www.google.com/recaptcha/api.js'></script><noscript>captcha</noscript>",
            "<title>Just a moment...</title>", "<script>var dd={'host':'geo.captcha-delivery.com'}</script>",
            "<div class='cf-turnstile'></div>", "<script src='https://challenges.cloudflare.com/turnstile/v0/api.js'></script>",
            "<script>window.gokuProps = {}</script><script src='/x/awswaf.js'></script>", "<div id='sec-cpt-if'></div>",
            "<script>window.KPSDK = {}</script>")
        for source in challenges:
            with self.subTest(source=source):
                fetcher, _, browser = make({SITE + "/a": html(self.SHELL.format(source))},
                                           browser=FakeBrowser({SITE + "/a": [dom]}))
                doc = fetcher.fetch(SITE + "/a")
                self.assertEqual((doc.ok, doc.reason, doc.blocked), (False, "blocked_page", True))
                self.assertEqual(browser.calls, [], "a challenge is never run")
        for status in (201, 202, 203, 204, 206):
            with self.subTest(status=status):
                fetcher, _, browser = make({SITE + "/a": html(self.SHELL.format(""), status=status)},
                                           browser=FakeBrowser({SITE + "/a": [dom]}))
                doc = fetcher.fetch(SITE + "/a")
                self.assertEqual((doc.ok, doc.reason), (False, f"http_{status}"))
                self.assertEqual(browser.calls, [], "only a plain 200 is ever rendered")
        fetcher, _, browser = make({SITE + "/a": html(self.SHELL.format(""), cf_mitigated="challenge")},
                                   browser=FakeBrowser({SITE + "/a": [dom]}))
        self.assertEqual(fetcher.fetch(SITE + "/a").reason, "blocked_page")
        self.assertEqual(browser.calls, [])
        late = "<html><body><p>Checking your browser before accessing the site.</p><p>" + LONG_TEXT + "</p></body></html>"
        fetcher, _, browser = make({SITE + "/a": html(self.SHELL.format(""))}, browser=FakeBrowser({SITE + "/a": [late]}))
        doc = fetcher.fetch(SITE + "/a")
        self.assertEqual((doc.ok, doc.reason, doc.text), (False, "blocked_page", ""))
        self.assertEqual(len(browser.calls), 1, "a challenge met in the browser is not retried")
        app = "<noscript>You need to enable JavaScript to run this app.</noscript><script src='/static/js/main.js'></script>"
        fetcher, _, browser = make({SITE + "/a": html(self.SHELL.format(app))}, browser=FakeBrowser({SITE + "/a": [dom]}))
        self.assertTrue(fetcher.fetch(SITE + "/a").ok, "an ordinary script-rendered page is still read")

    def trickle(self, first, forever):
        server = socket.socket()
        server.bind(("127.0.0.1", 0))
        server.listen(1)
        stop = threading.Event()

        def serve():
            try:
                conn, _ = server.accept()
                conn.recv(65536)
                conn.sendall(first)
                while not stop.is_set():
                    conn.sendall(forever)
                    time.sleep(0.2)
            except OSError:
                pass

        threading.Thread(target=serve, daemon=True).start()
        self.addCleanup(server.close)
        self.addCleanup(stop.set)
        return server.getsockname()[1]

    def test_a_trickled_response_is_cut_at_the_deadline(self):
        cases = {"headers": (b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n", b"X"),
                 "body": (b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n", b"a"),
                 "chunks": (b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nTransfer-Encoding: chunked\r\n\r\n", b"1\r\na\r\n")}
        for name, (first, forever) in cases.items():
            with self.subTest(case=name):
                port = self.trickle(first, forever)
                transport = HttpTransport(AddressGuard(FakeResolver(DNS), Connector({(PUBLIC_IP, 80): port})))
                started = time.monotonic()
                with self.assertRaises(TimeoutError):
                    transport.request("http://sitio.test/lenta", PUBLIC_IP, {}, lambda headers: fetch.MAX_HTML_BYTES, 1.0)
                self.assertLess(time.monotonic() - started, 4, "one byte at a time does not stretch the time limit")
        # https: the server trickles a TLS record that never completes, so the handshake itself must be cut
        port = self.trickle(b"\x16\x03\x03\x40\x00", b"\x00")
        transport = HttpTransport(AddressGuard(FakeResolver(DNS), Connector({(PUBLIC_IP, 443): port})))
        started = time.monotonic()
        with self.assertRaises(TimeoutError):
            transport.request("https://sitio.test/lenta", PUBLIC_IP, {}, lambda headers: fetch.MAX_HTML_BYTES, 1.0)
        self.assertLess(time.monotonic() - started, 4, "the limit holds for https too")

    def test_odd_headers_and_charsets_drop_the_page_instead_of_raising(self):
        body = ("<html><body><p>" + LONG_TEXT + "</p></body></html>").encode("utf-8")
        answers = [Response(200, {"content-type": "text/html; charset=idna"}, body),
                   Response(200, {"content-type": "text/html; charset=zlib"}, body),
                   Response(200, {"content-type": "text/html"}, b"<meta charset=idna>" + body),
                   Response(200, {"content-type": "text/html", "content-length": "\u00b2"}, body),
                   Response(200, {"content-type": "text/html", "content-length": "-5"}, body)]
        for answer in answers:
            with self.subTest(headers=answer.headers):
                fetcher, _, _ = make({SITE + "/a": answer})
                doc = fetcher.fetch(SITE + "/a")
                self.assertTrue(doc.ok, doc.reason)
                self.assertIn("palabra7", doc.text)
        fetcher, _, _ = make({SITE + "/a": RuntimeError("a bug"), SITE + "/b": page()})
        docs = fetcher.fetch_many([SITE + "/a", SITE + "/b"])
        self.assertEqual([(d.ok, d.reason) for d in docs], [(False, "internal_error"), (True, "")])
        self.assertEqual(len(fetcher.events), 2, "the dropped page is logged too")
        fetcher, transport, _ = make({})
        doc = fetcher.fetch(SITE + "/" + "a" * 3000)
        self.assertEqual((doc.reason, transport.calls), ("malformed", []))

    def test_robots_matcher_is_linear_and_exact(self):
        hostile = fetch.Robots("User-agent: *\nDisallow: /a*a*a*a*a*a*a*a*b\nDisallow: /" + "*a" * 200 + "b$\n")
        started = time.monotonic()
        self.assertTrue(hostile.allowed("/" + "a" * 1900))
        self.assertFalse(hostile.allowed("/" + "a" * 1900 + "b"))
        self.assertLess(time.monotonic() - started, 1)
        for pattern, path, hit in (("/*.php$", "/x.php", True), ("/*.php$", "/x.php?y=1", False), ("/a*b$", "/ab", True),
                                   ("/a*b$", "/axxb", True), ("/a*b$", "/abx", False), ("/a$", "/a", True),
                                   ("/a$", "/ab", False), ("/$", "/", True), ("/$", "/x", False), ("*", "/x", True),
                                   ("/*", "/x", True), ("/fish*.php", "/fishheads/catfish.php?id=1", True),
                                   ("/fish*.php", "/Fish.PHP", False), ("/a**b", "/a-b", True), ("/x*x$", "/x", False),
                                   ("/aba*ba$", "/aba", False), ("/*a*a$", "/a", False), ("/*a*a$", "/aa", True)):
            with self.subTest(pattern=pattern, path=path):
                self.assertEqual(fetch.Robots._matches(pattern, path), hit)
        fetcher, transport, _ = make({SITE + "/robots.txt": html("", status=451, ctype="text/plain"), SITE + "/a": page()})
        self.assertEqual(fetcher.fetch(SITE + "/a").reason, "robots_unavailable")

    def test_two_per_host_holds_across_schemes_and_for_the_browser(self):
        guard = AddressGuard(FakeResolver(DNS), Connector({}))
        self.assertIs(guard.slots("sitio.test"), guard.slots("SITIO.test"))
        self.assertIsNot(guard.slots("sitio.test"), guard.slots("otro.test"))
        urls = [f"https://sitio.test/p{i}" for i in range(6)] + [f"http://sitio.test/p{i}" for i in range(6)]
        transport = FakeTransport({u: page() for u in urls}, delay=0.05)
        fetcher = SafeFetcher(AddressGuard(FakeResolver(DNS)), transport, browser=FakeBrowser(), pdf=FakePdf(), host_delay=0)
        self.assertTrue(all(d.ok for d in fetcher.fetch_many(urls, workers=8)))
        self.assertLessEqual(transport.peak["sitio.test"], 2, "http and https of one host share its two slots")
        public = local_server()
        self.addCleanup(public.shutdown)
        port = public.server_address[1]
        connector = Connector({(PUBLIC_IP, 443): port, (PUBLIC_IP, 80): port, ("93.184.216.35", 443): port})
        proxy = FilteringProxy(AddressGuard(FakeResolver(DNS), connector), slot_wait=0.4)
        proxy.start()
        self.addCleanup(proxy.stop)
        held = []
        for _ in range(2):
            s = socket.create_connection(proxy.address, timeout=5)
            s.sendall(b"CONNECT sitio.test:443 HTTP/1.1\r\nHost: sitio.test:443\r\n\r\n")
            self.assertIn(b" 200 ", s.recv(4096))
            held.append(s)
        third = through_proxy(proxy, "CONNECT sitio.test:443 HTTP/1.1\r\nHost: sitio.test:443\r\n\r\n")
        self.assertIn(" 503 ", third.split("\r\n")[0], "a third connection to the host waits and is turned away")
        self.assertIn(" 503 ", through_proxy(proxy, "GET http://sitio.test/x HTTP/1.1\r\nHost: sitio.test\r\n\r\n").split("\r\n")[0])
        other = through_proxy(proxy, "CONNECT otro.test:443 HTTP/1.1\r\nHost: otro.test:443\r\n\r\n")
        self.assertIn(" 200 ", other.split("\r\n")[0], "another host has its own slots")
        self.assertIn(" 403 ", through_proxy(proxy, "CONNECT interno.test:443 HTTP/1.1\r\n\r\n").split("\r\n")[0])
        held.pop().close()
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline:
            again = through_proxy(proxy, "GET http://sitio.test/libre HTTP/1.1\r\nHost: sitio.test\r\n\r\n")
            if " 200 " in again.split("\r\n")[0]:
                break
            time.sleep(0.1)
        self.assertIn(" 200 ", again.split("\r\n")[0], "a closed connection frees its slot")
        held.pop().close()

    def test_proxy_forwards_one_request_per_connection(self):
        public = local_server()
        self.addCleanup(public.shutdown)
        proxy = FilteringProxy(AddressGuard(FakeResolver(DNS), Connector({(PUBLIC_IP, 80): public.server_address[1]})))
        proxy.start()
        self.addCleanup(proxy.stop)
        with socket.create_connection(proxy.address, timeout=5) as s:
            s.sendall(b"GET http://sitio.test/uno HTTP/1.1\r\nHost: sitio.test\r\nProxy-Authorization: Basic eDp5\r\n\r\n"
                      b"GET http://sitio.test/dos HTTP/1.1\r\nHost: sitio.test\r\n\r\n")
            time.sleep(0.2)
            try:
                s.sendall(b"GET http://sitio.test/tres HTTP/1.1\r\nHost: sitio.test\r\n\r\n")
            except OSError:
                pass
            data = b""
            while True:
                try:
                    chunk = s.recv(65536)
                except OSError:      # Windows resets a connection closed with unread bytes
                    break
                if not chunk:
                    break
                data += chunk
        self.assertEqual([path for path, _ in public.hits], ["/uno"])
        self.assertNotIn("Proxy-Authorization", public.hits[0][1], "proxy headers stay at the proxy")

    def test_children_do_not_inherit_the_environment(self):
        from unittest import mock
        from pipeline.pdf import PypdfText, child_env
        name, value = "OPENAI" + "_API_KEY", "sk-" + "valor-de-prueba"
        with mock.patch.dict(os.environ, {name: value, "BRAVE" + "_API_KEY": value}), tempfile.TemporaryDirectory() as tmp:
            self.assertNotIn(name, child_env())
            self.assertNotIn(value, " ".join(child_env().values()))
            self.assertTrue(any(key.upper() == "PATH" for key in child_env()))
            seen = os.path.join(tmp, "env.txt")
            script = os.path.join(tmp, "child.py")
            with open(script, "w", encoding="utf-8") as fh:
                fh.write("import json, os, sys\nopen(sys.argv[1], 'w').write('\\n'.join(sorted(os.environ)))\n"
                         "sys.stdout.write(json.dumps(sorted(os.environ)))\n")
            browser = ChromiumBrowser(AddressGuard(FakeResolver(DNS)), command=[sys.executable, script, seen])
            try:
                browser.dump_dom(SITE + "/a", timeout=20)
            finally:
                browser.close()
            names = open(seen).read().split("\n")
            self.assertNotIn(name, names)
            self.assertNotIn("BRAVE" + "_API_KEY", names)
            pages = PypdfText(command=[sys.executable, script, os.path.join(tmp, "env2.txt")]).pages(b"%PDF-")
            self.assertNotIn(name, pages)

    def test_fresh_profile_blocks_cookies_and_confines_downloads(self):
        import json
        with tempfile.TemporaryDirectory() as profile:
            ChromiumBrowser._seed_profile(profile)
            with open(os.path.join(profile, "Default", "Preferences"), encoding="utf-8") as fh:
                prefs = json.load(fh)
            self.assertEqual(prefs["profile"]["default_content_setting_values"]["cookies"], 2)
            self.assertTrue(prefs["download"]["default_directory"].startswith(profile))
            self.assertIs(prefs["download"]["prompt_for_download"], False)


class SpanishAddresses(unittest.TestCase):
    """Code review of 2a0e746: an address written with accents is a real page, not a network error."""

    def test_non_ascii_path_and_query_are_percent_encoded(self):
        encoded = SITE + "/wiki/C%C3%A1lculo?q=ni%C3%B1o&x=1"
        fetcher, transport, _ = make({encoded: page(), SITE + "/viejo": redirect("/wiki/Cálculo?q=niño&x=1")})
        for asked in (SITE + "/wiki/Cálculo?q=niño&x=1", encoded, SITE + "/viejo"):
            with self.subTest(asked=asked):
                doc = fetcher.fetch(asked)
                self.assertTrue(doc.ok, doc.reason)
                self.assertEqual((doc.url, doc.final_url), (asked, encoded))
        self.assertTrue(all(u.isascii() for u, _, _ in transport.calls))
        fetcher, transport, _ = make({"https://xn--espaa-rta.test/a": page()}, dns={**DNS, "xn--espaa-rta.test": [PUBLIC_IP]})
        doc = fetcher.fetch("https://españa.test/a")
        self.assertTrue(doc.ok, doc.reason)
        self.assertEqual(doc.final_url, "https://xn--espaa-rta.test/a")

    def test_real_transport_sends_an_accented_address(self):
        server = local_server()
        self.addCleanup(server.shutdown)
        guard = AddressGuard(FakeResolver(DNS), Connector({(PUBLIC_IP, 80): server.server_address[1]}))
        fetcher = SafeFetcher(guard, HttpTransport(guard), browser=None, pdf=None, host_delay=0)
        fetcher.fetch("http://sitio.test/wiki/Cálculo?q=ñ")
        self.assertIn("/wiki/C%C3%A1lculo?q=%C3%B1", [path for path, _ in server.hits])

    def test_byte_order_mark_wins_over_the_header(self):
        body = b"\xef\xbb\xbf" + ("<html><body><p>Exposición. " + LONG_TEXT + "</p></body></html>").encode("utf-8")
        fetcher, _, _ = make({SITE + "/a": Response(200, {"content-type": "text/html; charset=iso-8859-1"}, body)})
        self.assertIn("Exposición.", fetcher.fetch(SITE + "/a").text)


class LongCrawlDelay(unittest.TestCase):
    """PIPE-010: a host that asks for more than MAX_CRAWL_DELAY is read slowly, within limits, and never faster."""

    def slow_site(self, delay, pages, site=SITE, request_seconds=0):
        """A fetcher on a fake clock, its naps, and the clock time of every request each host received."""
        clock, naps, seen = FakeClock(), [], []

        def sleep(seconds):
            naps.append(seconds)
            clock.now += seconds

        def answering(answer):
            def respond():
                seen.append(clock.now)
                clock.now += request_seconds      # the request itself takes time
                return answer
            return respond

        web = {site + "/robots.txt": answering(html(f"User-agent: *\nCrawl-delay: {delay}\n", ctype="text/plain"))}
        web.update({url: answering(answer) for url, answer in pages.items()})
        fetcher, transport, _ = make(web, clock=clock, sleep=sleep)
        return fetcher, transport, naps, seen

    def test_long_crawl_delay_host_is_read_after_waiting(self):
        self.assertGreater(15, fetch.MAX_CRAWL_DELAY)
        fetcher, transport, naps, seen = self.slow_site(15, {SITE + "/a": page(), SITE + "/b": page()}, request_seconds=3)
        first, second = fetcher.fetch(SITE + "/a"), fetcher.fetch(SITE + "/b")
        self.assertEqual([(d.ok, d.reason) for d in (first, second)], [(True, ""), (True, "")])
        self.assertEqual([u for u, _, _ in transport.calls], [SITE + "/robots.txt", SITE + "/a", SITE + "/b"])
        self.assertEqual(naps, [15, 15], "the declared delay, after robots.txt too, counted from the end of a request")
        self.assertEqual([round(b - a, 3) for a, b in zip(seen, seen[1:])], [18, 18])
        self.assertEqual({ip for _, ip, _ in transport.calls}, {PUBLIC_IP}, "one address")
        self.assertEqual({h["User-Agent"] for _, _, h in transport.calls}, {fetch.USER_AGENT}, "one identity")
        self.assertEqual(first.text, second.text)
        at_the_cap, _, naps, _ = self.slow_site(fetch.LONG_CRAWL_DELAY_CAP, {SITE + "/a": page()})
        self.assertTrue(at_the_cap.fetch(SITE + "/a").ok)
        self.assertEqual(naps, [fetch.LONG_CRAWL_DELAY_CAP])

    def test_long_crawl_delay_page_limit_per_run(self):
        self.assertEqual(fetch.LONG_DELAY_PAGES, 2)
        pages = {SITE + f"/{name}": page() for name in "abc"}
        fetcher, transport, naps, _ = self.slow_site(15, pages)
        docs = [fetcher.fetch(SITE + f"/{name}") for name in "abc"]
        self.assertEqual([d.ok for d in docs], [True, True, False])
        self.assertEqual((docs[2].reason, docs[2].blocked), ("robots_crawl_delay", True))
        self.assertEqual(transport.urls(), [SITE + "/a", SITE + "/b"], "the third page is never asked for")
        self.assertEqual(naps, [15, 15], "and nobody waits for it")
        again = fetcher.fetch(SITE + "/a")
        self.assertEqual((again.ok, again.reason), (False, "robots_crawl_delay"))
        # a redirect inside the slow host is a second request to it: it takes the second place
        fetcher, transport, naps, _ = self.slow_site(15, {SITE + "/viejo": redirect("/a"), **pages})
        self.assertTrue(fetcher.fetch(SITE + "/viejo").ok)
        self.assertEqual(fetcher.fetch(SITE + "/b").reason, "robots_crawl_delay")
        self.assertEqual(transport.urls(), [SITE + "/viejo", SITE + "/a"])
        self.assertEqual(naps, [15, 15])

    def test_long_crawl_delay_wait_budget_per_run(self):
        self.assertEqual(fetch.LONG_DELAY_WAIT_SECONDS, 120)
        clock, naps = FakeClock(), []

        def sleep(seconds):
            naps.append(seconds)
            clock.now += seconds

        other, third = "https://otro.test", "https://tercero.test"
        web = {SITE + "/robots.txt": html("User-agent: *\nCrawl-delay: 50\n", ctype="text/plain"),
               other + "/robots.txt": html("User-agent: *\nCrawl-delay: 50\n", ctype="text/plain"),
               third + "/robots.txt": html("User-agent: *\nCrawl-delay: 20\n", ctype="text/plain"),
               SITE + "/a": page(), SITE + "/b": page(), other + "/a": page(), third + "/a": page()}
        fetcher, transport, _ = make(web, dns={**DNS, "tercero.test": [PUBLIC_IP]}, clock=clock, sleep=sleep)
        self.assertTrue(fetcher.fetch(SITE + "/a").ok)
        self.assertTrue(fetcher.fetch(SITE + "/b").ok)
        self.assertEqual(naps, [50, 50])
        late = fetcher.fetch(other + "/a")
        self.assertEqual((late.ok, late.reason, late.blocked), (False, "robots_crawl_delay", True),
                         "100 s were waited; 50 more would pass the 120 s of one run")
        self.assertNotIn(other + "/a", transport.urls())
        self.assertEqual(naps, [50, 50], "a wait that does not fit is not started")
        self.assertTrue(fetcher.fetch(third + "/a").ok, "20 s more still fit")
        self.assertEqual(naps, [50, 50, 20])
        self.assertLessEqual(sum(naps), fetch.LONG_DELAY_WAIT_SECONDS)
        # two pages of a host at the long cap fit exactly
        fetcher, _, naps2, _ = self.slow_site(60, {SITE + "/a": page(), SITE + "/b": page()})
        self.assertTrue(fetcher.fetch(SITE + "/a").ok)
        self.assertTrue(fetcher.fetch(SITE + "/b").ok)
        self.assertEqual(naps2, [60, 60])

    def test_crawl_delay_above_long_cap_drops_host(self):
        self.assertEqual(fetch.LONG_CRAWL_DELAY_CAP, 60)
        for delay in (60.5, 61, 600, "inf", "1e9"):
            with self.subTest(delay=delay):
                fetcher, transport, naps, _ = self.slow_site(delay, {SITE + "/a": page(), SITE + "/b": page()})
                for name in "ab":
                    doc = fetcher.fetch(SITE + "/" + name)
                    self.assertEqual((doc.ok, doc.reason, doc.blocked), (False, "robots_crawl_delay", True))
                self.assertEqual([u for u, _, _ in transport.calls], [SITE + "/robots.txt"])
                self.assertEqual(naps, [])

    def test_waited_seconds_are_traced(self):
        events = []
        fetcher, _, _, _ = self.slow_site(15, {SITE + "/a": page(), SITE + "/b": page(), SITE + "/c": page()})
        fetcher.on_event = events.append
        doc = fetcher.fetch(SITE + "/a")
        self.assertEqual(doc.waited_seconds, 15)
        self.assertEqual(events[-1]["waited_seconds"], 15)
        self.assertGreaterEqual(doc.seconds, 15)
        fetcher.fetch(SITE + "/b")
        dropped = fetcher.fetch(SITE + "/c")
        self.assertEqual((dropped.reason, dropped.waited_seconds), ("robots_crawl_delay", 0))
        self.assertEqual([e["waited_seconds"] for e in events], [15, 15, 0])
        self.assertEqual(sum(e["waited_seconds"] for e in fetcher.events), 30)
        for event in events:
            self.assertFalse([key for key in event if "usd" in key or "cost" in key or "token" in key],
                             "waiting is time, not spend: the event carries no cost")
        quick, _, _ = make({SITE + "/a": page()})
        self.assertEqual(quick.fetch(SITE + "/a").waited_seconds, 0)
        self.assertEqual(quick.events[-1]["waited_seconds"], 0)

    def test_long_crawl_delay_holds_across_http_and_https(self):
        plain = "http://sitio.test"
        slow = html("User-agent: *\nCrawl-delay: 15\n", ctype="text/plain")
        fetcher, transport, naps, seen = self.slow_site(15, {plain + "/robots.txt": slow, plain + "/a": redirect(SITE + "/a"),
                                                             SITE + "/a": page(), SITE + "/b": page()})
        self.assertTrue(fetcher.fetch(plain + "/a").ok)
        self.assertEqual([u for u, _, _ in transport.calls],
                         [plain + "/robots.txt", plain + "/a", SITE + "/robots.txt", SITE + "/a"])
        self.assertEqual(naps, [15, 15, 15], "the other scheme's robots.txt waits its turn as well")
        self.assertEqual(fetcher.fetch(SITE + "/b").reason, "robots_crawl_delay", "two page requests to the host, not per scheme")

    def test_long_crawl_delay_page_is_not_rendered(self):
        thin = html("<html><body><div id='app'></div><script src='/app.js'></script></body></html>")
        fetcher, transport, naps, _ = self.slow_site(15, {SITE + "/a": thin})
        browser = fetcher.browser
        doc = fetcher.fetch(SITE + "/a")
        self.assertEqual((doc.ok, doc.reason), (False, "no_text"))
        self.assertEqual(browser.calls, [], "the browser's own requests would not keep the delay")

    def test_long_crawl_delay_limits_hold_with_workers(self):
        pages = {SITE + f"/{name}": page() for name in "abcdef"}
        fetcher, transport, naps, seen = self.slow_site(15, pages)
        docs = fetcher.fetch_many(list(pages), workers=6)
        self.assertEqual(sorted(d.reason for d in docs), ["", ""] + ["robots_crawl_delay"] * 4)
        self.assertEqual(len(transport.urls()), 2)
        self.assertEqual(naps, [15, 15])
        self.assertEqual([round(b - a, 3) for a, b in zip(seen, seen[1:])], [15, 15], "never two requests closer than asked")

    def test_long_crawl_delay_robots_of_the_other_scheme_past_the_budget(self):
        plain = "http://sitio.test"
        slow = html("User-agent: *\nCrawl-delay: 60\n", ctype="text/plain")
        fetcher, transport, naps, _ = self.slow_site(60, {plain + "/robots.txt": slow, SITE + "/a": page(), SITE + "/b": page(),
                                                          plain + "/c": page()})
        self.assertTrue(fetcher.fetch(SITE + "/a").ok)
        self.assertTrue(fetcher.fetch(SITE + "/b").ok)
        doc = fetcher.fetch(plain + "/c")
        self.assertEqual((doc.ok, doc.reason, doc.blocked), (False, "robots_crawl_delay", True))
        self.assertEqual(naps, [60, 60])
        self.assertNotIn(plain + "/robots.txt", [u for u, _, _ in transport.calls])

    def test_long_crawl_delay_holds_for_a_robots_redirect_from_another_host(self):
        """Security review of 2236716: another host's robots.txt that redirects here is a request to this host."""
        other = "https://otro.test"
        fetcher, transport, naps, seen = self.slow_site(30, {SITE + "/a": page(), other + "/robots.txt": redirect(SITE + "/robots.txt"),
                                                             other + "/x": page()})
        self.assertTrue(fetcher.fetch(SITE + "/a").ok)
        fetcher.fetch(other + "/x")
        self.assertEqual([u for u, _, _ in transport.calls],
                         [SITE + "/robots.txt", SITE + "/a", other + "/robots.txt", SITE + "/robots.txt", other + "/x"])
        self.assertEqual(naps, [30, 30, 30], "the redirected request waits this host's delay; then the rules it got apply")
        self.assertEqual(round(seen[3] - seen[1], 3), 30)

    def test_long_crawl_delay_host_with_a_final_dot_is_the_same_host(self):
        """Security review of 2236716: `sitio.test.` is `sitio.test`: one pace, one count of pages."""
        dotted = "https://sitio.test."
        pages = {SITE + "/a": page(), SITE + "/b": page(), dotted + "/c": page(), SITE + "/viejo": redirect(dotted + "/c")}
        fetcher, transport, naps, _ = self.slow_site(30, pages)
        fetcher.guard = AddressGuard(FakeResolver({**DNS, "sitio.test.": [PUBLIC_IP]}))
        self.assertTrue(fetcher.fetch(SITE + "/a").ok)
        self.assertTrue(fetcher.fetch(SITE + "/b").ok)
        doc = fetcher.fetch(dotted + "/c")
        self.assertEqual((doc.ok, doc.reason), (False, "robots_crawl_delay"))
        self.assertEqual([u for u, _, _ in transport.calls], [SITE + "/robots.txt", SITE + "/a", SITE + "/b"])
        self.assertEqual(naps, [30, 30])

    def test_long_crawl_delay_fetch_out_of_time_takes_no_place_and_no_wait(self):
        """Security review of 2236716: a fetch whose 20 s are gone does not use the host's places or the run's wait."""
        fetcher, transport, naps, _ = self.slow_site(30, {SITE + "/a": page(), SITE + "/b": page(), SITE + "/c": page()})
        self.assertTrue(fetcher.fetch(SITE + "/a").ok)
        site = fetcher._host("https", "sitio.test")
        late = fetch._Budget(fetcher.clock)
        fetcher.clock.now += fetch.FETCH_SECONDS + 1
        with self.assertRaises(fetch._Drop) as dropped:
            fetcher._request(site, SITE + "/c", PUBLIC_IP, late, fetcher._page_limit)
        self.assertEqual(dropped.exception.reason, "timeout")
        self.assertEqual(naps, [30])
        self.assertTrue(fetcher.fetch(SITE + "/b").ok, "the second place is still free")


if __name__ == "__main__":
    unittest.main()
