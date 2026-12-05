"""Automatic gate checker for learnything routes: gates G1-G7 of evals/RUBRIC.md §3.

Usage:
    python evals/check.py evals/runs/r1            # every T*.json in the folder
    python evals/check.py evals/runs/r1/T04.json   # one route
    python evals/check.py evals/runs/r1 --offline  # skip G2 (no network)

Exit code 0 only if at least one route was checked and every route passed every gate.

The request parameters (languages, formats, budget, pace, duration) are read from evals/topics.md, never from the
route itself: a generator that declared its own budget could grade itself.

Standard library only. No API keys: YouTube liveness uses the public oEmbed endpoint
(https://www.youtube.com/oembed?url=...&format=json), which answers 200 only for videos and playlists that are public
and embeddable, and 401/404 for private, deleted or non-embeddable ones. It stands in for the rubric's `videos.list`
check until the pipeline has a YouTube Data API key (kept in .env, never in the repo).
"""
import argparse
import concurrent.futures
import glob
import json
import os
import re
import ssl
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

TIPOS = {"video", "articulo", "libro", "curso", "ejercicio"}
SENALES_KEYS = ("vistas", "likes", "rating", "resenas", "publicado")
COSTO_GEN_KEYS = ("tokens", "busquedas", "usd", "segundos")
CRED_TIPOS = {"constancia", "insignia", "examen"}
HOURS_TOLERANCE = 0.25
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0 Safari/537.36"
)


class Failure:
    def __init__(self, gate, msg):
        self.gate, self.msg = gate, msg

    def __repr__(self):
        return f"{self.gate}: {self.msg}"


class Result:
    def __init__(self, tema_id):
        self.tema_id = tema_id
        self.failures = []
        self.warnings = []

    def fail(self, gate, msg):
        self.failures.append(Failure(gate, msg))

    @property
    def ok(self):
        return not self.failures


# ---------------------------------------------------------------- topics.md


def _fold(text):
    """Lowercase without accents: 'Artículo' -> 'articulo'."""
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c)).lower().strip()


def _split_list(cell):
    return [_fold(x) for x in cell.split(",") if x.strip()]


def parse_topics(md):
    """Parse every topic table row of topics.md into {tema_id: request}."""
    reqs = {}
    for line in md.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 8 or not re.fullmatch(r"T\d{2}", cells[0]):
            continue
        tid, tema, entrada, idiomas, formatos, presupuesto, ritmo, nivel = cells[:8]
        m_h = re.search(r"(\d+(?:\.\d+)?)\s*h\s*/\s*sem", ritmo)
        m_w = re.search(r"(\d+)\s*semanas?", ritmo)
        reqs[tid] = {
            "tema": tema,
            "entrada": entrada,
            "idiomas": _split_list(idiomas),
            "formatos": _split_list(formatos),
            "presupuesto_usd": float(re.sub(r"[^\d.]", "", presupuesto) or 0),
            "horas_semana": float(m_h.group(1)) if m_h else None,
            "semanas": int(m_w.group(1)) if m_w else None,  # None = "extensa"
            "nivel": nivel,
        }
        for k in ("presupuesto_usd", "horas_semana"):
            if reqs[tid][k] is not None and reqs[tid][k] == int(reqs[tid][k]):
                reqs[tid][k] = int(reqs[tid][k])
    return reqs


# ---------------------------------------------------------------- URLs

_YT_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")


def youtube_id(url):
    """The 11-char video ID of a YouTube video URL (watch, youtu.be, shorts, embed, live), else None."""
    p = urllib.parse.urlsplit(url.strip())
    host = (p.hostname or "").lower()
    if host.startswith("www.") or host.startswith("m."):
        host = host.split(".", 1)[1]
    cand = None
    if host == "youtu.be":
        cand = p.path.strip("/").split("/")[0]
    elif host in ("youtube.com", "youtube-nocookie.com"):
        if p.path == "/watch":
            cand = urllib.parse.parse_qs(p.query).get("v", [None])[0]
        else:
            parts = p.path.strip("/").split("/")
            if len(parts) >= 2 and parts[0] in ("shorts", "embed", "live", "v"):
                cand = parts[1]
    return cand if cand and _YT_ID.match(cand) else None


def youtube_playlist(url):
    p = urllib.parse.urlsplit(url.strip())
    host = (p.hostname or "").lower()
    if host.endswith("youtube.com") and p.path == "/playlist":
        return urllib.parse.parse_qs(p.query).get("list", [None])[0]
    return None


def normalize_url(url):
    """Canonical form used for provenance (G3) and duplicates (G6)."""
    vid = youtube_id(url)
    if vid:
        return "yt:" + vid
    pl = youtube_playlist(url)
    if pl:
        return "ytpl:" + pl
    p = urllib.parse.urlsplit(url.strip())
    host = (p.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    query = [(k, v) for k, v in urllib.parse.parse_qsl(p.query, keep_blank_values=True) if not k.lower().startswith("utm_")]
    path = p.path.rstrip("/") or ""
    q = urllib.parse.urlencode(query)
    return f"{host}{path}" + (f"?{q}" if q else "")


def liveness_url(url):
    """The URL whose HTTP 200 proves `url` is alive: oEmbed for YouTube videos/playlists, the URL itself otherwise."""
    vid = youtube_id(url)
    if vid:
        target = f"https://www.youtube.com/watch?v={vid}"
    else:
        pl = youtube_playlist(url)
        if not pl:
            return url
        target = f"https://www.youtube.com/playlist?list={pl}"
    return "https://www.youtube.com/oembed?" + urllib.parse.urlencode({"url": target, "format": "json"})


# ---------------------------------------------------------------- fetchers (G2)


class HttpFetcher:
    """Real HTTP: HEAD, then GET when HEAD is not 200 (many servers refuse HEAD). Redirects followed by urllib.
    Only a final 200 passes: 403/429/5xx are failures, so bot-blocking sites must be replaced, not excused."""

    def __init__(self, timeout=20):
        self.timeout = timeout
        self.ctx = ssl.create_default_context()

    def _status(self, url, method):
        req = urllib.request.Request(url, method=method, headers={
            "User-Agent": UA,
            "Accept": "text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8",
            "Accept-Language": "es-MX,es;q=0.9,en;q=0.8",
        })
        try:
            with urllib.request.urlopen(req, timeout=self.timeout, context=self.ctx) as resp:
                if method == "GET":
                    resp.read(2048)
                return resp.status, resp.geturl()
        except urllib.error.HTTPError as e:
            return e.code, url
        except Exception as e:  # DNS, TLS, timeout
            return None, f"{type(e).__name__}: {e}"

    def check(self, url):
        status, info = self._status(url, "HEAD")
        if status != 200:
            status, info = self._status(url, "GET")
        if status != 200 and status in (None, 429, 500, 502, 503, 504):
            status, info = self._status(url, "GET")  # one retry on transient errors
        return status == 200, f"HTTP {status}" if status else str(info)


class LivenessChecker:
    """Wraps a raw fetcher: asks it for liveness_url(url) and caches answers."""

    def __init__(self, fetcher):
        self.fetcher = fetcher
        self.cache = {}

    def check(self, url):
        target = liveness_url(url)
        if target not in self.cache:
            self.cache[target] = self.fetcher.check(target)
        return self.cache[target]


class SkipFetcher:
    def check(self, url):
        return True, "skipped (--offline)"


# ---------------------------------------------------------------- gates


def _is_num(x, allow_none=False):
    if x is None:
        return allow_none
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _req(obj, key, kind, where, res):
    if not isinstance(obj, dict) or key not in obj:
        res.fail("G1", f"{where}: falta '{key}'")
        return False
    val = obj[key]
    ok = {
        "str": isinstance(val, str) and val.strip() != "",
        "list": isinstance(val, list),
        "dict": isinstance(val, dict),
        "num": _is_num(val),
        "int": isinstance(val, int) and not isinstance(val, bool),
    }[kind]
    if not ok:
        res.fail("G1", f"{where}: '{key}' debe ser {kind}")
    return ok


def iter_resources(route):
    for paso in route.get("pasos") or []:
        if isinstance(paso, dict):
            for r in paso.get("recursos") or []:
                if isinstance(r, dict):
                    yield paso.get("n"), r


def iter_credentials(route):
    """Optional `credenciales` (RUBRIC §4): their URLs go through G2 and G3 and their cost counts in G5."""
    creds = route.get("credenciales")
    for c in creds if isinstance(creds, list) else []:
        if isinstance(c, dict):
            yield c


def iter_links(route):
    """(where, item) for everything that carries a `url` and an `obtenido_con`: resources and credentials."""
    for n, r in iter_resources(route):
        yield f"paso {n}", r
    for c in iter_credentials(route):
        yield "credencial", c


def gate_g1_optional(route, res):
    """`meta`, `proyecto` and `credenciales` may be absent; when present they must have the shape of RUBRIC §4."""
    if "meta" in route and _req(route, "meta", "dict", "ruta", res):
        for k in ("objetivo_final", "evidencia_final"):
            _req(route["meta"], k, "str", "meta", res)
    if "proyecto" in route and _req(route, "proyecto", "dict", "ruta", res):
        for k in ("titulo", "entregable", "destinatario"):
            _req(route["proyecto"], k, "str", "proyecto", res)
        if _req(route["proyecto"], "pasos", "list", "proyecto", res):
            ns = {p.get("n") for p in route.get("pasos") or [] if isinstance(p, dict)}
            for n in route["proyecto"]["pasos"]:
                if n not in ns:
                    res.fail("G1", f"proyecto: paso inexistente {n}")
    if "credenciales" in route and _req(route, "credenciales", "list", "ruta", res):
        for i, c in enumerate(route["credenciales"]):
            w = f"credenciales[{i}]"
            if _req(c, "url", "str", w, res) and not re.match(r"^https?://", c["url"]):
                res.fail("G1", f"{w}: url no es http(s)")
            if _req(c, "tipo", "str", w, res) and c["tipo"] not in CRED_TIPOS:
                res.fail("G1", f"{w}: tipo inválido '{c['tipo']}'")
            for k in ("nombre", "emisor", "idioma", "que_prueba", "obtenido_con"):
                _req(c, k, "str", w, res)
            if _req(c, "costo_usd", "num", w, res) and c["costo_usd"] < 0:
                res.fail("G1", f"{w}: costo_usd negativo")


def gate_g1(route, requests, res):
    if not isinstance(route, dict):
        res.fail("G1", "la ruta no es un objeto JSON")
        return
    if _req(route, "tema_id", "str", "ruta", res) and route["tema_id"] not in requests:
        res.fail("G1", f"tema_id desconocido: {route['tema_id']}")
    _req(route, "generador", "str", "ruta", res)
    _req(route, "horas_totales", "num", "ruta", res)
    _req(route, "costo_total_usd", "num", "ruta", res)
    concept_ids = set()
    if _req(route, "conceptos", "list", "ruta", res):
        if not route["conceptos"]:
            res.fail("G1", "conceptos vacío")
        for i, c in enumerate(route["conceptos"]):
            w = f"conceptos[{i}]"
            _req(c, "id", "str", w, res) and concept_ids.add(c["id"])
            _req(c, "titulo", "str", w, res)
            _req(c, "prerrequisitos", "list", w, res)
            _req(c, "objetivos", "list", w, res)
        for c in route["conceptos"]:
            for p in (c.get("prerrequisitos") or []) if isinstance(c, dict) else []:
                if p not in concept_ids:
                    res.fail("G1", f"concepto {c.get('id')}: prerrequisito inexistente {p}")
    log_ids = set()
    if _req(route, "log_busquedas", "list", "ruta", res):
        for i, q in enumerate(route["log_busquedas"]):
            w = f"log_busquedas[{i}]"
            if _req(q, "id", "str", w, res):
                if q["id"] in log_ids:
                    res.fail("G1", f"id de búsqueda repetido: {q['id']}")
                log_ids.add(q["id"])
            _req(q, "consulta", "str", w, res)
            _req(q, "herramienta", "str", w, res)
            _req(q, "resultados", "list", w, res)
    if _req(route, "costo_generacion", "dict", "ruta", res):
        for k in COSTO_GEN_KEYS:
            if k not in route["costo_generacion"] or not _is_num(route["costo_generacion"][k], allow_none=True):
                res.fail("G1", f"costo_generacion.{k} falta o no es número/null")
    if _req(route, "pasos", "list", "ruta", res):
        if not route["pasos"]:
            res.fail("G1", "pasos vacío")
        for i, paso in enumerate(route["pasos"]):
            w = f"pasos[{i}]"
            _req(paso, "n", "int", w, res)
            if _req(paso, "conceptos", "list", w, res):
                for cid in paso["conceptos"]:
                    if cid not in concept_ids:
                        res.fail("G1", f"{w}: concepto inexistente {cid}")
            _req(paso, "objetivo", "str", w, res)
            _req(paso, "practica", "str", w, res)
            if _req(paso, "recursos", "list", w, res) and not paso["recursos"]:
                res.fail("G1", f"{w}: sin recursos")
            for j, r in enumerate(paso.get("recursos") or [] if isinstance(paso, dict) else []):
                rw = f"{w}.recursos[{j}]"
                if _req(r, "url", "str", rw, res) and not re.match(r"^https?://", r["url"]):
                    res.fail("G1", f"{rw}: url no es http(s)")
                if _req(r, "tipo", "str", rw, res) and r["tipo"] not in TIPOS:
                    res.fail("G1", f"{rw}: tipo inválido '{r['tipo']}'")
                for k in ("titulo", "autor", "idioma", "por_que", "obtenido_con"):
                    _req(r, k, "str", rw, res)
                if _req(r, "minutos", "num", rw, res) and r["minutos"] <= 0:
                    res.fail("G1", f"{rw}: minutos debe ser > 0")
                if _req(r, "costo_usd", "num", rw, res) and r["costo_usd"] < 0:
                    res.fail("G1", f"{rw}: costo_usd negativo")
                if _req(r, "senales", "dict", rw, res):
                    for k in SENALES_KEYS:
                        if k not in r["senales"]:
                            res.fail("G1", f"{rw}: senales.{k} falta (usa null si no se observó)")
    gate_g1_optional(route, res)


def gate_g2(route, fetcher, res, workers=12):
    urls = sorted({r["url"] for _, r in iter_links(route) if isinstance(r.get("url"), str)})
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        for url, (ok, detail) in zip(urls, ex.map(fetcher.check, urls)):
            if not ok:
                res.fail("G2", f"link muerto ({detail}): {url}")


def gate_g3(route, res):
    by_id = {}
    for q in route.get("log_busquedas") or []:
        if isinstance(q, dict) and isinstance(q.get("resultados"), list):
            by_id[q.get("id")] = {normalize_url(u) for u in q["resultados"] if isinstance(u, str)}
    for where, r in iter_links(route):
        url, qid = r.get("url"), r.get("obtenido_con")
        if not isinstance(url, str):
            continue
        if qid not in by_id:
            res.fail("G3", f"{where}: obtenido_con '{qid}' no existe en log_busquedas ({url})")
        elif normalize_url(url) not in by_id[qid]:
            res.fail("G3", f"{where}: la url no aparece en los resultados de {qid}: {url}")


def gate_g4(route, request, res):
    for n, r in iter_resources(route):
        if _fold(str(r.get("idioma", ""))) not in request["idiomas"]:
            res.fail("G4", f"paso {n}: idioma '{r.get('idioma')}' no pedido {request['idiomas']}: {r.get('url')}")


def gate_g5(route, request, res):
    total = 0.0
    for n, r in iter_resources(route):
        cost = r.get("costo_usd")
        if _is_num(cost):
            total += cost
            if cost > 0 and r.get("tipo") not in request["formatos"]:
                res.fail("G5", f"paso {n}: recurso de pago con formato no aceptado '{r.get('tipo')}': {r.get('url')}")
    for c in iter_credentials(route):
        if _is_num(c.get("costo_usd")):
            total += c["costo_usd"]
    declared = route.get("costo_total_usd")
    if _is_num(declared):
        if abs(declared - total) > 0.01:
            res.fail("G5", f"costo_total_usd={declared} no cuadra con la suma de costo_usd={round(total, 2)} "
                           "(recursos + credenciales)")
        if max(declared, total) > request["presupuesto_usd"] + 1e-9:
            res.fail("G5", f"costo {max(declared, total)} > presupuesto {request['presupuesto_usd']}")
    for n, r in iter_resources(route):
        if r.get("tipo") not in request["formatos"] and r.get("costo_usd") == 0:
            res.warnings.append(f"paso {n}: formato '{r.get('tipo')}' no pedido (gratis, solo aviso): {r.get('url')}")


def gate_g6(route, res):
    seen = {}
    for n, r in iter_resources(route):
        url = r.get("url")
        if not isinstance(url, str):
            continue
        key = normalize_url(url)
        if key in seen:
            res.fail("G6", f"recurso repetido en pasos {seen[key]} y {n}: {url}")
        else:
            seen[key] = n


def gate_g7(route, request, res):
    weeks, hpw = request.get("semanas"), request.get("horas_semana")
    declared = route.get("horas_totales")
    mins = sum(r["minutos"] for _, r in iter_resources(route) if _is_num(r.get("minutos")))
    if _is_num(declared) and declared > 0:
        res.warnings.append(f"contenido = {round(mins / 60, 1)} h de {declared} h declaradas "
                            f"({round(100 * mins / 60 / declared)} %; el resto es práctica)")
    if weeks is None or hpw is None or not _is_num(declared):
        return
    expected = weeks * hpw
    if abs(declared - expected) > HOURS_TOLERANCE * expected:
        res.fail("G7", f"horas_totales={declared} fuera de {expected} ± 25 % "
                       f"({expected * (1 - HOURS_TOLERANCE):g}-{expected * (1 + HOURS_TOLERANCE):g})")


def check_route(route, requests, fetcher):
    tid = route.get("tema_id") if isinstance(route, dict) else None
    res = Result(tid)
    gate_g1(route, requests, res)
    if not isinstance(route, dict):
        return res
    request = requests.get(tid)
    gate_g2(route, fetcher, res)
    gate_g3(route, res)
    if request:
        gate_g4(route, request, res)
        gate_g5(route, request, res)
        gate_g7(route, request, res)
    gate_g6(route, res)
    return res


# ---------------------------------------------------------------- CLI


def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="+", help="run folders or route JSON files")
    ap.add_argument("--topics", default=os.path.join(here, "topics.md"))
    ap.add_argument("--offline", action="store_true", help="skip G2 (link liveness)")
    ap.add_argument("--quiet", action="store_true", help="hide warnings")
    args = ap.parse_args(argv)

    with open(args.topics, encoding="utf-8") as fh:
        requests = parse_topics(fh.read())
    files = []
    for p in args.paths:
        if os.path.isdir(p):
            files += sorted(glob.glob(os.path.join(p, "T*.json")))
        elif os.path.exists(p):
            files.append(p)
    if not files:
        print("FAIL: no route files found in " + " ".join(args.paths))
        return 1

    fetcher = SkipFetcher() if args.offline else LivenessChecker(HttpFetcher())
    all_ok = True
    for f in files:
        try:
            with open(f, encoding="utf-8") as fh:
                route = json.load(fh)
        except (OSError, ValueError) as e:
            print(f"FAIL {os.path.basename(f)}  G1: JSON ilegible: {e}")
            all_ok = False
            continue
        res = check_route(route, requests, fetcher)
        failed = sorted({x.gate for x in res.failures})
        gates = " ".join(f"{g}:{'FAIL' if g in failed else 'ok'}" for g in ("G1", "G2", "G3", "G4", "G5", "G6", "G7"))
        print(f"{'PASS' if res.ok else 'FAIL'} {os.path.basename(f)}  {gates}")
        for x in res.failures:
            print(f"    {x.gate}: {x.msg}")
        if not args.quiet:
            for w in res.warnings:
                print(f"    aviso: {w}")
        all_ok &= res.ok
    print(f"{'ALL PASS' if all_ok else 'FAILURES'}: {len(files)} route(s){' (G2 skipped)' if args.offline else ''}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
