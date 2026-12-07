"""Shape check of the fields playbook v4 adds to a route (rules 43-56). It does not score anything and it cannot
tell whether what a generator wrote in `chequeo.vio` is true: it only checks that the fields exist and agree with
each other. Gates G1-G7 stay in evals/check.py.

Usage: python -X utf8 -I evals/tools/r4_fields.py ROUTE.json [ROUTE.json ...] [--table]
Prints `OK` or the list of problems per route; `--table` prints one summary row per route instead.
Standard library only; reads evals/topics.md only through check.parse_topics, like check.py."""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import check  # noqa: E402

URL_RE = re.compile(r"https?://[^\s<>\"'«»)\]]+")
TIPOS = {"autocalificador", "respuestas", "laboratorio", "dato_conocido", "autocontenida", "persona", "publicacion"}
CON_URL = {"autocalificador", "respuestas", "laboratorio", "dato_conocido", "publicacion"}
RELLENO = re.compile(r"(^|[/.@])tu[-_]|<|\{|%7B|IP-DE|//localhost|127\.0\.0\.1|example\.(com|org)", re.I)
VIO_MAX = 400  # the brief asks for 300; a little slack for quotes with markup


def num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def review(route, requests):
    bad, warn = [], []
    pasos = [p for p in route.get("pasos") or [] if isinstance(p, dict)]
    log = {q.get("id"): {check.normalize_url(u) for u in q.get("resultados") or [] if isinstance(u, str)}
           for q in route.get("log_busquedas") or [] if isinstance(q, dict)}
    in_log = set().union(*log.values()) if log else set()
    recursos = {check.normalize_url(r["url"]) for _, r in check.iter_resources(route) if isinstance(r.get("url"), str)}
    tipos, abiertas, estudio, practica = {}, 0, 0.0, 0.0

    for p in pasos:
        w = f"paso {p.get('n')}"
        texto = p.get("practica") or ""
        c = p.get("chequeo")
        if not isinstance(c, dict):
            bad.append(f"{w}: falta chequeo")
        else:
            t = c.get("tipo")
            tipos[t] = tipos.get(t, 0) + 1
            if t not in TIPOS:
                bad.append(f"{w}: chequeo.tipo inválido '{t}'")
            url = c.get("url")
            if t in CON_URL and not (isinstance(url, str) and url.startswith("http")):
                bad.append(f"{w}: chequeo de tipo {t} sin url")
            if isinstance(url, str) and url.startswith("http"):
                n = check.normalize_url(url)
                qid = c.get("obtenido_con")
                if n not in recursos and n not in log.get(qid, ()):
                    bad.append(f"{w}: la url del chequeo no está en los resultados de '{qid}' ni es un recurso: {url}")
                if n not in {check.normalize_url(u.rstrip(".,;:")) for u in URL_RE.findall(texto)}:
                    bad.append(f"{w}: la url del chequeo no está escrita en la práctica: {url}")
                if not c.get("abierta_con"):
                    bad.append(f"{w}: chequeo.abierta_con vacío")
                if isinstance(c.get("vio"), str) and c["vio"].strip():
                    abiertas += 1
            vio = c.get("vio")
            if not (isinstance(vio, str) and vio.strip()):
                if t in CON_URL:
                    bad.append(f"{w}: chequeo.vio vacío")
            elif len(vio) > VIO_MAX:
                warn.append(f"{w}: chequeo.vio tiene {len(vio)} caracteres")
        for u in URL_RE.findall(texto):
            if u[-1] in ".,;:":
                warn.append(f"{w}: dirección con puntuación pegada en la práctica: {u}")
            u = u.rstrip(".,;:")
            if RELLENO.search(u):
                bad.append(f"{w}: dirección de relleno en la práctica: {u}")
            elif check.normalize_url(u) not in in_log and check.normalize_url(u) not in recursos:
                bad.append(f"{w}: dirección de la práctica que no está en el log: {u}")
        h = p.get("horas")
        if not (isinstance(h, dict) and num(h.get("estudio")) and num(h.get("practica"))):
            bad.append(f"{w}: falta horas.estudio o horas.practica")
        else:
            estudio += h["estudio"]
            practica += h["practica"]

    total = route.get("horas_totales")
    suma = round(estudio + practica, 2)
    if num(total) and abs(suma - total) > 0.15:
        bad.append(f"horas_totales={total} no es la suma de los pasos ({suma})")
    req = requests.get(route.get("tema_id"), {})
    hpw, weeks = req.get("horas_semana"), req.get("semanas")
    pedidas = hpw * weeks if hpw and weeks else None
    if num(total) and pedidas:
        if not 0.9 * pedidas - 0.05 <= total <= pedidas + 0.05:
            bad.append(f"horas_totales={total} fuera de 90–100 % de {pedidas:g} h ({0.9 * pedidas:g}–{pedidas:g})")
    elif num(total) and hpw and total > 12 * hpw + 0.05:
        bad.append(f"horas_totales={total} pasa de 12 semanas a {hpw:g} h ({12 * hpw:g})")
    if len(pasos) > 24:
        bad.append(f"{len(pasos)} pasos (tope 24)")
    if pasos and num(total):
        media = total / len(pasos)
        lo, hi = (1, 2.5) if total < 15 else (2.5, 6)
        if media < lo - 0.05:
            bad.append(f"paso medio de {media:.1f} h (mínimo {lo}): funde pasos")
        elif media > hi + 0.05:
            warn.append(f"paso medio de {media:.1f} h (orientación: hasta {hi})")
    if num(total) and total and estudio / total < 0.25:
        warn.append(f"estudio = {100 * estudio / total:.0f} % de las horas (piso 25 %)")

    proy = route.get("proyecto") if isinstance(route.get("proyecto"), dict) else {}
    pp = [n for n in proy.get("pasos") or [] if num(n)]
    if not pp:
        bad.append("proyecto.pasos vacío")
    elif pasos and min(pp) > math.ceil(len(pasos) / 4):
        bad.append(f"el proyecto empieza en el paso {min(pp)} de {len(pasos)} (primer cuarto: hasta {math.ceil(len(pasos) / 4)})")
    d = proy.get("destino")
    if not (isinstance(d, dict) and isinstance(d.get("publico"), bool)):
        bad.append("falta proyecto.destino.publico")
    elif d["publico"]:
        for k in ("pagina_para_publicar", "url_ejemplo"):
            u = d.get(k)
            if not (isinstance(u, str) and u.startswith("http")):
                bad.append(f"proyecto.destino.{k} falta")
            elif check.normalize_url(u) not in in_log:
                bad.append(f"proyecto.destino.{k} no está en el log: {u}")
        if not (isinstance(d.get("vio"), str) and d["vio"].strip()):
            bad.append("proyecto.destino.vio vacío")
    elif not (isinstance(d.get("por_que_no"), str) and d["por_que_no"].strip()):
        bad.append("proyecto.destino.por_que_no vacío")
    for u in URL_RE.findall(json.dumps(proy, ensure_ascii=False)):
        if RELLENO.search(u.rstrip(".,;:")):
            bad.append(f"dirección de relleno en proyecto: {u}")
    for k in ("chequeo_repeticion", "chequeo_prerrequisitos"):
        if not (isinstance(route.get(k), list) and route[k]):
            bad.append(f"falta {k}")

    row = {"tema": route.get("tema_id"), "pasos": len(pasos), "recursos": len(list(check.iter_resources(route))),
           "horas": total, "pedidas": pedidas, "estudio_pct": round(100 * estudio / total) if num(total) and total else None,
           "tipos": tipos, "abiertas": abiertas, "proyecto_inicia": min(pp) if pp else None,
           "publico": d.get("publico") if isinstance(d, dict) else None}
    return bad, warn, row


def main():
    files = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not files:
        raise SystemExit(__doc__)
    with open(os.path.join(os.path.dirname(HERE), "topics.md"), encoding="utf-8") as fh:
        requests = check.parse_topics(fh.read())
    ok = True
    for f in files:
        with open(f, encoding="utf-8") as fh:
            bad, warn, row = review(json.load(fh), requests)
        if "--table" in sys.argv:
            t = row["tipos"]
            print(f"| {row['tema']} | {row['pasos']} | {row['recursos']} | {row['horas']} ({row['pedidas'] or 'extensa'}) | "
                  f"{row['estudio_pct']} % | {row['abiertas']} | "
                  + " · ".join(f"{k} {v}" for k, v in sorted(t.items(), key=lambda kv: str(kv[0]))) +
                  f" | paso {row['proyecto_inicia']} | {'sí' if row['publico'] else 'no'} | {len(bad)} |")
            continue
        for b in bad:
            print(f"FALLA {os.path.basename(f)}: {b}")
        for x in warn:
            print(f"aviso {os.path.basename(f)}: {x}")
        print(f"{'OK' if not bad else 'FALLAS'} {os.path.basename(f)} · chequeos con página abierta y citada: {row['abiertas']} "
              f"de {row['pasos']} pasos · tipos: {row['tipos']}")
        ok = ok and not bad
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
