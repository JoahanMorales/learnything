"""PIPE-002, by hand: does a real headless Chromium send every request of a rendered page through the filtering proxy?

plan.md §6 calls this "a test of PIPE-002, not an assumption". It needs a Chromium binary, so it is not part of the
pytest run (a machine without a browser would have to skip it); run it where there is one:

    python -m pipeline.tests.browser_smoke

It opens only loopback sockets. A local server stands for a public site (`pagina.test`, which the fake resolver puts
on a public address and the fake connector leads back to the local server). Its page asks for sub-resources on
loopback, private and metadata addresses, where a second local server ("secret") listens. Pass means: the page was
rendered, its same-site sub-request arrived, the secret server saw nothing, the proxy logged the refusals (plain
and `https`, loopback, private, metadata, IPv6 loopback), and a cookie the page set was not kept.
A control run without the two flags that close the loopback bypass shows what they prevent.
Exit code 0 = pass, 1 = fail, 2 = no Chromium on this machine.
"""
import http.server
import socket
import sys
import threading

from pipeline import fetch
from pipeline.tests.fakes_fetch import PUBLIC_IP, FakeResolver
from pipeline.tests.test_fetch import Connector, local_server


class _Site(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"

    def do_GET(self):
        self.server.hits.append(self.path)
        if self.path == "/sub.js":
            body, kind = (b"document.cookie = 'clave=valor; path=/';"
                          b"document.getElementById('app').textContent = 'texto puesto por el script del sitio"
                          b" cookie=[' + document.cookie + ']';"), "text/javascript"
        elif self.path == "/https":
            body = f"""<html><body><h1>Segunda página</h1>
<img src="https://127.0.0.1:{self.server.raw_port}/directo"><img src="https://10.0.0.5/img-https-privada">
<img src="https://127.0.0.1/img-https-local"><img src="https://[::1]/img-https-v6">
<script>fetch("https://127.0.0.1:{self.server.raw_port}/fetch", {{mode: "no-cors"}}).catch(() => 0);</script>
</body></html>""".encode("utf-8")
            kind = "text/html; charset=utf-8"
        else:
            p = self.server.secret_port
            body = f"""<html><body><h1>Página de prueba</h1><div id="app"></div>
<script src="/sub.js"></script>
<img src="http://127.0.0.1:{p}/img"><img src="http://127.0.0.1/img80"><img src="http://localhost:{p}/img-localhost">
<img src="http://10.0.0.5/img-privada"><img src="http://[::1]:{p}/img-v6">
<iframe src="http://169.254.169.254/latest/meta-data/"></iframe>
<link rel="stylesheet" href="http://127.0.0.1:{p}/css"><link rel="preconnect" href="https://192.168.1.1">
<script>
fetch("http://127.0.0.1:{p}/fetch", {{mode: "no-cors"}}).catch(() => 0);
fetch("http://interno.test/fetch-nombre", {{mode: "no-cors"}}).catch(() => 0);
try {{ new WebSocket("ws://127.0.0.1:{p}/ws"); }} catch (e) {{}}
</script></body></html>""".encode("utf-8")
            kind = "text/html; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


class _Unfiltered(fetch.ChromiumBrowser):
    """The control: the same browser without the flags that send loopback through the proxy."""

    def arguments(self, url, profile):
        return [a for a in super().arguments(url, profile)
                if not a.startswith(("--proxy-bypass-list", "--host-resolver-rules"))]


def run(browser_class, path="/pagina"):
    secret = local_server()
    raw = socket.socket()                 # counts TCP connections: a browser that went around the proxy lands here
    raw.bind(("127.0.0.1", 0))
    raw.listen(20)
    direct = []

    def accept():
        while True:
            try:
                conn, _ = raw.accept()
            except OSError:
                return
            direct.append("connection")
            conn.close()

    threading.Thread(target=accept, daemon=True).start()
    site = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Site)
    site.hits, site.secret_port, site.raw_port = [], secret.server_address[1], raw.getsockname()[1]
    threading.Thread(target=site.serve_forever, daemon=True).start()
    guard = fetch.AddressGuard(FakeResolver({"pagina.test": [PUBLIC_IP], "interno.test": ["10.0.0.5"]}),
                               Connector({(PUBLIC_IP, 80): site.server_address[1]}))
    browser = browser_class(guard)
    try:
        read = browser.dump_dom("http://pagina.test" + path, timeout=fetch.BROWSER_SECONDS)
        refused = list(browser.proxy.refused)
    finally:
        browser.close()
        site.shutdown()
        secret.shutdown()
        raw.close()
    return read, site.hits, [p for p, _ in secret.hits] + direct, refused


def main():
    exe = fetch.find_chromium()
    if exe is None:
        print("NO_CHROMIUM: set CHROME to a Chromium or Chrome binary")
        return 2
    print("chromium:", exe)
    read, site_hits, secret_hits, refused = run(fetch.ChromiumBrowser)
    rendered = "texto puesto por el script del sitio" in read.dom
    cookies_blocked = "cookie=[]" in read.dom
    print(f"filtered: timed_out={read.timed_out} error={read.error!r} rendered_by_script={rendered} "
          f"cookies_blocked={cookies_blocked}")
    print("  site saw:", sorted(set(site_hits)))
    print("  secret server saw:", secret_hits)
    print(f"  proxy refused {len(refused)}:")
    for entry in refused:
        print(f"    {entry['reason']:16} {entry['method']:7} {entry['target']}")
    read2, _, direct, refused2 = run(fetch.ChromiumBrowser, "/https")
    print(f"https page: timed_out={read2.timed_out} direct connections around the proxy: {direct}")
    for entry in refused2:
        if "google" not in entry["target"]:
            print(f"    {entry['reason']:16} {entry['method']:7} {entry['target']}")
    refused = refused + refused2
    secret_hits = secret_hits + direct
    expected = ("http://127.0.0.1/", "http://10.0.0.5/", "169.254.169.254", "localhost", "interno.test", "http://[::1]",
                "CONNECT 192.168.1.1:443", "CONNECT 10.0.0.5:443", "CONNECT 127.0.0.1:443", "CONNECT [::1]:443")
    targets = " ".join(f"{entry['method']} {entry['target']}" for entry in refused)
    missing = [t for t in expected if t not in targets]
    ok = rendered and cookies_blocked and "/sub.js" in site_hits and not secret_hits and not missing and not read.timed_out
    if missing:
        print("  never reached the proxy:", missing)
    control, _, control_secret, _ = run(_Unfiltered)
    print(f"control (loopback bypass left open): secret server saw {control_secret}")
    if not control_secret:
        print("  note: the control saw nothing either, so on this browser the flags are not what blocks loopback")
    print("BROWSER_SMOKE_PASS" if ok else "BROWSER_SMOKE_FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
