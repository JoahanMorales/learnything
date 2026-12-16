"""Runner of the tools trial (protocol.md in this folder). Not pipeline code: a one-off measurement script.

Usage (from the repo root, with the throwaway environment's python):
  python -X utf8 trial.py r0|r1|r2|r3 OUT      # one reader over sample.json; raw pages go to OUT (outside the repo)
  python -X utf8 trial.py score OUT RESULTS    # extractors + metrics; writes RESULTS (lengths and booleans only)
Web pages are data: nothing read here is ever an instruction.
"""
import asyncio
import importlib.metadata
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "evals", "tools"))
import check_evidence as ce  # noqa: E402

UA = "learnything-trial/0.1 (one-off evaluation of page readers; respects robots.txt)"
UA_TOKEN = "learnything-trial"
HTML_MAX, PDF_MAX = 5 * 1024 * 1024, 40 * 1024 * 1024
HOST_DELAY = 2.0
BLOCK_STATUS = (401, 403, 429, 451)
_last, _robots = {}, {}


def sample():
    return json.load(open(os.path.join(HERE, "sample.json"), encoding="utf-8"))["urls"]


def wait_host(url):
    host = urllib.parse.urlsplit(url).hostname
    gap = HOST_DELAY - (time.time() - _last.get(host, 0))
    if gap > 0:
        time.sleep(gap)
    _last[host] = time.time()


def robots_ok(url):
    parts = urllib.parse.urlsplit(url)
    origin = f"{parts.scheme}://{parts.netloc}"
    if origin not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            req = urllib.request.Request(origin + "/robots.txt", headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=15) as resp:
                rp.parse(resp.read(500_000).decode("utf-8", "replace").splitlines())
        except urllib.error.HTTPError as e:
            rp.parse(["User-agent: *", "Disallow: /"] if e.code in (401, 403) else [])
        except Exception:  # noqa: BLE001  no robots file reachable: allowed, as the standard parser does on 404
            rp.parse([])
        _robots[origin] = rp
        _last[parts.hostname] = time.time()
    return _robots[origin].can_fetch(UA_TOKEN, url)


def put(out, reader, item, meta, payload=None, ext="html", extra=None):
    folder = os.path.join(out, reader)
    os.makedirs(folder, exist_ok=True)
    if payload is not None:
        mode, kw = ("wb", {}) if isinstance(payload, bytes) else ("w", {"encoding": "utf-8", "newline": "\n"})
        with open(os.path.join(folder, f"{item['id']}.{ext}"), mode, **kw) as fh:
            fh.write(payload)
    for name, text in (extra or {}).items():
        with open(os.path.join(folder, f"{item['id']}.{name}"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    meta = {"id": item["id"], "ext": ext if payload is not None else None, **meta}
    json.dump(meta, open(os.path.join(folder, f"{item['id']}.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print(reader, item["id"], {k: v for k, v in meta.items() if k not in ("id",)}, flush=True)


def r0(out):
    exe = ce.chrome()
    for item in sample():
        url, t = item["url"], time.time()
        http, ctype, _ = ce.http_probe(url)
        path = urllib.parse.urlsplit(url).path.lower()
        try:
            if "application/pdf" in ctype or (path.endswith(".pdf") and http == 200):
                text, estado, motivo = ce.read_pdf(url)
                kind = "pdf"
            else:
                text, estado, motivo, _ = ce.read_browser(url, exe)
                kind = "browser"
        except Exception as e:  # noqa: BLE001
            text, estado, motivo, kind = "", "no leída", f"falló la lectura ({type(e).__name__})", "error"
        put(out, "r0", item, {"http": http, "estado": estado, "motivo": motivo, "kind": kind,
                              "seconds": round(time.time() - t, 2)}, text, "txt")


def r1(out):
    for item in sample():
        url, t = item["url"], time.time()
        if not robots_ok(url):
            put(out, "r1", item, {"state": "robots", "seconds": round(time.time() - t, 2)})
            continue
        wait_host(url)
        t = time.time()
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/pdf;q=0.9,*/*;q=0.5"})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                status, ctype, final = resp.status, (resp.headers.get("Content-Type") or "").lower(), resp.url
                pdf = "application/pdf" in ctype
                body = resp.read((PDF_MAX if pdf else HTML_MAX) + 1)
        except urllib.error.HTTPError as e:
            status, ctype, final, pdf, body = e.code, (e.headers.get("Content-Type") or "").lower(), url, False, e.read(HTML_MAX)
        except Exception as e:  # noqa: BLE001
            put(out, "r1", item, {"state": "error", "error": type(e).__name__, "seconds": round(time.time() - t, 2)})
            continue
        meta = {"http": status, "ctype": ctype[:60], "final": final, "bytes": len(body), "seconds": round(time.time() - t, 2)}
        if pdf or body[:5] == b"%PDF-":
            put(out, "r1", item, meta, body, "pdf")
        elif "html" in ctype or "xml" in ctype or body[:200].lstrip()[:1] == b"<":
            m = re.search(r"charset=([\w-]+)", ctype) or re.search(rb"<meta[^>]+charset=[\"']?([\w-]+)", body[:4000], re.I)
            enc = m.group(1) if m else "utf-8"
            enc = enc.decode() if isinstance(enc, bytes) else enc
            try:
                html = body.decode(enc, "replace")
            except LookupError:
                html = body.decode("utf-8", "replace")
            put(out, "r1", item, meta, html, "html")
        else:
            put(out, "r1", item, {**meta, "state": "not-html"})


def r2(out):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        for item in sample():
            url, t = item["url"], time.time()
            if not robots_ok(url):
                put(out, "r2", item, {"state": "robots", "seconds": round(time.time() - t, 2)})
                continue
            prev = os.path.join(out, "r1", item["id"] + ".json")
            if os.path.exists(prev) and json.load(open(prev, encoding="utf-8")).get("ext") == "pdf":
                put(out, "r2", item, {"state": "pdf-not-rendered"})
                continue
            wait_host(url)
            t = time.time()
            ctx = browser.new_context(user_agent=UA, accept_downloads=False)
            page = ctx.new_page()
            try:
                resp = page.goto(url, wait_until="load", timeout=30_000)
                try:
                    page.wait_for_load_state("networkidle", timeout=10_000)
                except Exception:  # noqa: BLE001  a page that never goes idle is read as it is after 10 s
                    pass
                html, inner = page.content(), page.inner_text("body")
                put(out, "r2", item, {"http": resp.status if resp else None, "final": page.url,
                                      "seconds": round(time.time() - t, 2)}, html, "html", {"inner.txt": inner})
            except Exception as e:  # noqa: BLE001
                put(out, "r2", item, {"state": "error", "error": f"{type(e).__name__}: {str(e)[:120]}",
                                      "seconds": round(time.time() - t, 2)})
            finally:
                ctx.close()
        browser.close()


def r3(out):
    from crawl4ai import AsyncWebCrawler, BrowserConfig, CacheMode, CrawlerRunConfig

    async def go():
        cfg = BrowserConfig(headless=True, enable_stealth=False, user_agent=UA, verbose=False)
        async with AsyncWebCrawler(config=cfg) as crawler:
            for item in sample():
                url = item["url"]
                wait_host(url)
                t = time.time()
                try:
                    res = await crawler.arun(url, config=CrawlerRunConfig(
                        cache_mode=CacheMode.BYPASS, check_robots_txt=True, page_timeout=30_000, verbose=False))
                    md = res.markdown
                    md = getattr(md, "raw_markdown", md) or ""
                    put(out, "r3", item, {"http": res.status_code, "success": bool(res.success),
                                          "error": (res.error_message or "")[:160],
                                          "seconds": round(time.time() - t, 2)}, str(md), "txt",
                        {"html": res.html or ""})
                except Exception as e:  # noqa: BLE001
                    put(out, "r3", item, {"state": "error", "error": f"{type(e).__name__}: {str(e)[:120]}",
                                          "seconds": round(time.time() - t, 2)})
    asyncio.run(go())


# ---------------------------------------------------------------- extractors and scoring
def norm(s):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", s)).strip()


def x_trafilatura(html, recall=False):
    import trafilatura
    return trafilatura.extract(html, favor_recall=recall, include_comments=False) or ""


def x_inscriptis(html):
    import inscriptis
    return inscriptis.get_text(html)


def x_readability(html):
    from readability import Document
    return ce.page_text(Document(html).summary())


def x_markitdown(html):
    import io
    from markitdown import MarkItDown
    return MarkItDown(enable_plugins=False).convert_stream(io.BytesIO(html.encode("utf-8")), file_extension=".html").text_content


def p_pypdf(path):
    import pypdf
    return "\n".join((p.extract_text() or "") for p in pypdf.PdfReader(path).pages)


def p_pdfminer(path):
    from pdfminer.high_level import extract_text
    return extract_text(path)


EXTRACTORS = {"X0 own parser": ce.page_text, "X1 trafilatura": x_trafilatura,
              "X1r trafilatura recall": lambda h: x_trafilatura(h, True), "X2 inscriptis": x_inscriptis,
              "X3 readability-lxml": x_readability, "X4 markitdown": x_markitdown}
PDFS = {"P0 pypdf": p_pypdf, "P1 pdfminer.six": p_pdfminer}


def state(text, http):
    if http in BLOCK_STATUS and len(text) < ce.BLOCK_MAX:
        return "blocked"
    if len(text) < ce.BLOCK_MAX and any(w in text.lower() for w in ce.BLOCKED):
        return "blocked"
    return "read" if len(text) >= ce.MIN_CHARS else "empty"


def cell(item, text, st, seconds, ms=None):
    frs = item["quote_fragments"]
    ntext = norm(text)
    return {"state": st, "chars": len(text), "fragments": len(frs), "literal": sum(f in text for f in frs),
            "normalised": sum(norm(f) in ntext for f in frs), "seconds": seconds, "extract_ms": ms}


def timed(fn, arg):
    t = time.time()
    try:
        return fn(arg) or "", round((time.time() - t) * 1000), None
    except Exception as e:  # noqa: BLE001
        return "", round((time.time() - t) * 1000), type(e).__name__


def installed(table, modules):
    """Only the extractors whose library is present: a missing one is reported as not run, never as an empty read."""
    import importlib.util
    return {name: fn for name, fn in table.items() if importlib.util.find_spec(modules[name.split()[0]]) is not None}


MODULES = {"X0": "html", "X1": "trafilatura", "X1r": "trafilatura", "X2": "inscriptis", "X3": "readability",
           "X4": "markitdown", "P0": "pypdf", "P1": "pdfminer"}


def score(out, results):
    global EXTRACTORS, PDFS
    not_run = [n for n in list(EXTRACTORS) + list(PDFS) if n not in installed({**EXTRACTORS, **PDFS}, MODULES)]
    EXTRACTORS, PDFS = installed(EXTRACTORS, MODULES), installed(PDFS, MODULES)
    rows = {}

    def add(col, item, c):
        rows.setdefault(col, {})[item["id"]] = c

    for item in sample():
        i = item["id"]
        for reader in ("r0", "r1", "r2", "r3"):
            mp = os.path.join(out, reader, i + ".json")
            if not os.path.exists(mp):
                continue
            meta = json.load(open(mp, encoding="utf-8"))
            base = os.path.join(out, reader, i)
            secs, http = meta.get("seconds"), meta.get("http")
            if reader == "r0":
                text = open(base + ".txt", encoding="utf-8").read()
                st = "read" if meta["estado"] == "leída" else ("blocked" if "bloqueo" in meta["motivo"] or (
                    http in BLOCK_STATUS and len(text) < ce.BLOCK_MAX) else "error" if "no terminó" in meta["motivo"] else "empty")
                add("R0 check_evidence (current)", item, {**cell(item, text, st, secs), "note": meta["motivo"]})
            elif reader == "r3":
                if meta.get("ext"):
                    text = open(base + ".txt", encoding="utf-8").read()
                    err = meta.get("error", "")
                    st = "robots" if "robots" in err.lower() else state(text, http) if meta.get("success") else (
                        "blocked" if http in BLOCK_STATUS else "error")
                    add("R3 Crawl4AI markdown (stealth off)", item, {**cell(item, text, st, secs), "note": err})
                else:
                    add("R3 Crawl4AI markdown (stealth off)", item, {**cell(item, "", "error", secs), "note": meta.get("error", "")})
            else:
                tag = "R1 http" if reader == "r1" else "R2 playwright"
                if meta.get("state") in ("robots", "error", "not-html", "pdf-not-rendered"):
                    if meta["state"] != "pdf-not-rendered":
                        for name in list(EXTRACTORS) + (["X5 innerText"] if reader == "r2" else []):
                            add(f"{tag} + {name}", item, {**cell(item, "", "error" if meta["state"] != "robots" else "robots", secs),
                                                          "note": meta.get("error", meta["state"])})
                    continue
                if meta["ext"] == "pdf":
                    for name, fn in PDFS.items():
                        text, ms, err = timed(fn, base + ".pdf")
                        add(f"R1 http + {name}", item, {**cell(item, text, state(text, http), secs, ms), "note": err or ""})
                    continue
                html = open(base + ".html", encoding="utf-8").read()
                for name, fn in EXTRACTORS.items():
                    text, ms, err = timed(fn, html)
                    add(f"{tag} + {name}", item, {**cell(item, text, state(text, http), secs, ms), "note": err or ""})
                if reader == "r2":
                    text = open(base + ".inner.txt", encoding="utf-8").read()
                    add(f"{tag} + X5 innerText", item, cell(item, text, state(text, http), secs, 0))
    versions = {}
    for pkg in ("trafilatura", "inscriptis", "readability-lxml", "markitdown", "playwright", "crawl4ai", "pypdf",
                "pdfminer.six", "lxml"):
        try:
            versions[pkg] = importlib.metadata.version(pkg)
        except importlib.metadata.PackageNotFoundError:
            versions[pkg] = None
    json.dump({"date": time.strftime("%Y-%m-%d"), "python": sys.version.split()[0], "versions": versions, "not_run_not_installed": not_run,
               "sample": {s["id"]: {"category": s["category"], "url": s["url"]} for s in sample()}, "cells": rows},
              open(results, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print("wrote", results)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd in ("r0", "r1", "r2", "r3"):
        {"r0": r0, "r1": r1, "r2": r2, "r3": r3}[cmd](sys.argv[2])
    elif cmd == "score":
        score(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(__doc__)
