"""Evidence pack for judge v1 (evals/judge.md): the same facts for every judge instance, collected by a script.

For one route it writes:
  <out>/<code>.route.json   the route, blinded: no `generador`, `notas`, `costo_generacion` or `log_busquedas`
                            (provenance is gate G3, checked by check.py; the judge does not need the log)
  <out>/<code>.evidence.md  oEmbed of EVERY YouTube video (alive, channel, title match), authority tier of every
                            resource, signal fill rate, author concentration, steps with several resources, long
                            resources cited whole, and the hours arithmetic.

Usage: python -I evals/tools/judge_evidence.py ROUTE.json CODE OUT_DIR [EVALS_DIR]
CODE is an opaque label (e.g. "J07") so the judge cannot tell which round produced the route.
Standard library only; network only for oEmbed.
"""
import collections
import concurrent.futures
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, sys.argv[4] if len(sys.argv) > 4 else os.path.join(os.path.dirname(__file__), ".."))
import check  # noqa: E402

# Authority thresholds: the same numbers PLAYBOOK v2 rule 19 gives the generator.
VIEWS_HIGH = 50_000
VIEWS_MIN = 5_000
REVIEWS_MIN = 50
LONG_MIN = 120  # a resource longer than this, cited whole, is a candidate overlap with later steps
# Domains whose publisher is an institution (university, government, standards body, open textbook, official docs).
INSTITUTIONAL = (
    ".edu", ".edu.mx", ".unam.mx", ".ipn.mx", ".gob.mx", ".gov", ".gov.uk", ".ac.uk", ".int", "openstax.org",
    "khanacademy.org", "colmex.mx", "inegi.org.mx", "paho.org", "who.int", "kubernetes.io", "docs.docker.com",
    "learn.microsoft.com", "docs.aws.amazon.com", "aws.amazon.com", "cloud.google.com", "developer.mozilla.org",
    "owasp.org", "portswigger.net", "nist.gov", "scikit-learn.org", "pytorch.org", "tensorflow.org", "d2l.ai",
    "developers.google.com", "britishcouncil.org", "cambridge.org", "dictionary.cambridge.org", "rae.es",
    "cervantes.es", "banxico.org.mx", "condusef.gob.mx", "unesco.org", "fao.org", "nngroup.com", "w3.org",
    "material.io", "m3.material.io", "developer.apple.com", "postgresql.org", "dev.mysql.com", "sqlite.org",
    "mongodb.com", "terraform.io", "developer.hashicorp.com", "linuxfoundation.org", "cncf.io", "git-scm.com",
    "python.org", "numpy.org", "pandas.pydata.org", "ine.mx", "inah.gob.mx", "cultura.gob.mx", "bbc.co.uk",
)


def fold(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def title_match(declared, observed):
    a, b = set(fold(declared).split()), set(fold(observed).split())
    if not a or not b:
        return 0.0
    return len(a & b) / len(b)


def host(url):
    h = (urllib.parse.urlsplit(url).hostname or "").lower()
    return h[4:] if h.startswith("www.") else h


def institutional(url):
    h = host(url)
    return any(h == d.lstrip(".") or h.endswith(d if d.startswith(".") else "." + d) or h == d for d in INSTITUTIONAL)


def oembed(url):
    target = check.liveness_url(url)
    if target == url:
        return None
    req = urllib.request.Request(target, headers={"User-Agent": check.UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            d = json.loads(resp.read().decode("utf-8", "replace"))
            return {"ok": True, "status": resp.status, "title": d.get("title", ""), "author": d.get("author_name", "")}
    except urllib.error.HTTPError as e:
        return {"ok": False, "status": e.code, "title": "", "author": ""}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "status": type(e).__name__, "title": "", "author": ""}


def tier(r):
    """alta / media / baja / institucional / sin señal, from OBSERVED signals only."""
    s = r.get("senales") or {}
    views, reviews, rating = s.get("vistas"), s.get("resenas"), s.get("rating")
    if isinstance(views, (int, float)) and views >= VIEWS_HIGH:
        return "alta"
    if isinstance(reviews, (int, float)) and reviews >= REVIEWS_MIN and rating is not None:
        return "alta"
    if institutional(r["url"]):
        return "institucional"
    if isinstance(views, (int, float)):
        return "media" if views >= VIEWS_MIN else "baja"
    if isinstance(reviews, (int, float)):
        return "media" if reviews >= 5 else "baja"
    return "sin señal"


def main():
    route_path, code, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    route = json.load(open(route_path, encoding="utf-8"))
    blinded = {k: v for k, v in route.items() if k not in ("generador", "notas", "costo_generacion", "log_busquedas")}
    blinded["generador"] = "oculto"
    with open(os.path.join(out, f"{code}.route.json"), "w", encoding="utf-8") as fh:
        json.dump(blinded, fh, ensure_ascii=False, indent=1)

    res = list(check.iter_resources(route))
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        emb = list(ex.map(lambda nr: oembed(nr[1]["url"]), res))

    lines = [f"# Evidencia {code} · juez v1", "",
             f"Tema: {route.get('tema_id')} · pasos {len(route.get('pasos') or [])} · recursos {len(res)} · "
             f"horas_totales {route.get('horas_totales')} · costo_total_usd {route.get('costo_total_usd')}",
             f"Temario declarado: {route.get('temario_fuente') or 'ninguno'}", ""]

    minutes = sum(r.get("minutos") or 0 for _, r in res)
    est = sum(1 for _, r in res if r.get("minutos_estimado"))
    lines += [f"Minutos de recursos: {round(minutes)} ({round(minutes / 60, 1)} h; {est} recursos con minutos estimados). "
              f"Horas que quedan para práctica: {round((route.get('horas_totales') or 0) - minutes / 60, 1)} h.", ""]

    tiers = collections.Counter(tier(r) for _, r in res)
    filled = sum(1 for _, r in res if any((r.get("senales") or {}).get(k) is not None for k in ("vistas", "rating", "resenas")))
    n = max(len(res), 1)
    lines += ["## Autoridad (umbral: video ≥ 5,000 vistas; alta ≥ 50,000; reseñas ≥ 50 con rating; dominio institucional)",
              f"- Recursos con señal observada (vistas, rating o reseñas): {filled}/{len(res)} ({round(100 * filled / n)} %)",
              "- Niveles: " + ", ".join(f"{k} {v} ({round(100 * v / n)} %)" for k, v in tiers.most_common()),
              f"- Bajo umbral o sin señal y sin dominio institucional: {tiers['baja'] + tiers['sin señal']}/{len(res)} "
              f"({round(100 * (tiers['baja'] + tiers['sin señal']) / n)} %)"]
    authors = collections.Counter(r.get("autor", "") for _, r in res)
    top = authors.most_common(3)
    lines += ["- Autores con más recursos: " + "; ".join(f"{a} {c} ({round(100 * c / n)} %)" for a, c in top), ""]

    vids = [(i, nr) for i, nr in enumerate(res) if emb[i] is not None]
    dead = [nr[1]["url"] for i, nr in vids if not emb[i]["ok"]]
    mism = []
    for i, (p, r) in vids:
        e = emb[i]
        if e["ok"] and (title_match(r.get("titulo", ""), e["title"]) < 0.5):
            mism.append(f"paso {p}: declarado «{r.get('titulo')}» · oEmbed «{e['title']}» ({e['author']})")
    lines += [f"## oEmbed de YouTube: {len(vids)} videos o listas comprobados, {len(dead)} no responden 200",
              *(f"- NO RESPONDE: {u}" for u in dead),
              f"- Título declarado vs. oEmbed con coincidencia < 50 %: {len(mism)}", *(f"  - {m}" for m in mism), ""]

    lines += ["## Posibles repeticiones (para D3; el juez decide)"]
    for paso in route.get("pasos") or []:
        rs = paso.get("recursos") or []
        if len(rs) >= 2:
            kinds = collections.Counter(r.get("tipo") for r in rs)
            lines.append(f"- paso {paso.get('n')}: {len(rs)} recursos ({', '.join(f'{k} {v}' for k, v in kinds.items())})")
    longs = [(p, r) for p, r in res if (r.get("minutos") or 0) > LONG_MIN]
    lines += [f"- Recursos de más de {LONG_MIN} min: {len(longs)}",
              *(f"  - paso {p}: {r.get('titulo')} · {r.get('minutos')} min · tramo: {r.get('tramo') or '—'}" for p, r in longs), ""]

    lines += ["## Recursos", "| paso | tipo | autor | min | vistas | rating/reseñas | publicado | nivel | oEmbed canal |",
              "|---|---|---|---|---|---|---|---|---|"]
    for i, (p, r) in enumerate(res):
        s = r.get("senales") or {}
        e = emb[i]
        oe = "—" if e is None else (e["author"] if e["ok"] else f"FALLA {e['status']}")
        lines.append(f"| {p} | {r.get('tipo')} | {r.get('autor')} | {r.get('minutos')} | {s.get('vistas')} | "
                     f"{s.get('rating')}/{s.get('resenas')} | {s.get('publicado')} | {tier(r)} | {oe} |")
    with open(os.path.join(out, f"{code}.evidence.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"{code} <- {route_path}: {len(res)} recursos, {len(vids)} videos, {len(dead)} sin 200, {len(mism)} títulos dudosos")


if __name__ == "__main__":
    main()
