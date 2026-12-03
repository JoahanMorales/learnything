"""Continuous D7 and D8 from the judge's per-step table (evals/judge-v2.md v2.2 §Fase B).

The judge instance writes the table of Phase A and one `Datos:` line; it does not pick D7 or D8. This script does:
  D7 = 4 * (0.75 * v + 0.25 * p) - adjustments, floored at 0
       v = share of steps with data whose produce = sí, comprueba = sí and valor != relleno
       p = 1 real project (deliverable and recipient exist) that starts before the last third · 0.75 real project that
           starts in the last third · 0.5 integrative project without a real recipient · 0 none
       -1 if a step of the first third has apoyo = abierto, or every step of the last third is guiado
       -1 if more than 2 steps in a row have produce = sigue or consume
  D8 = 4 * a - 0.5 * t - adjustments, floored at 0
       a = share of steps with data that are `sí` (`con ayuda` counts half) · t = steps `atorado`
       -1 if the first visible result comes after 15 % of the hours
       -1 if no step uses a step at least 3 back (routes of more than 6 steps)
  v2.2.1: with fewer than MIN_D7 (3) steps with data, D7 is `sin dato` (valor None), not a number.
A cell `sin dato` takes the step out of the count it belongs to (produce, comprueba, valor: v · puedo: a and t) and
breaks a run of passive steps. Thirds: with N rows, the first third is steps 1..max(1, N // 3) and the last third the
final max(1, N // 3) rows.

Usage: python -X utf8 -I evals/tools/walk_score.py JUDGE.md [DATOS.json CODE]
"""
import itertools
import json
import re
import sys

COLS = ("puedo", "produce", "comprueba", "valor", "apoyo")
VOCAB = {
    "puedo": ("sí", "con ayuda", "atorado"),
    "produce": ("sí", "sigue", "consume"),
    "comprueba": ("sí", "no"),
    "valor": ("real", "propósito", "relleno"),
    "apoyo": ("guiado", "parcial", "abierto"),
}
PROYECTO = ("real", "sin destinatario", "no")
SIN_DATO = "sin dato"
MIN_D7 = 3  # v2.2.1: fewer steps with data than this and D7 is `sin dato`


def _plain(s):
    s = re.sub(r"[`*]", "", s).strip().lower().replace("proposito", "propósito")
    return "sí" + s[2:] if re.match(r"si\b", s) else s


def _value(col, cell):
    """Normalized value of a cell, None for `sin dato` (or an empty apoyo), ValueError if it is not in the vocabulary."""
    c = _plain(cell) + " "
    if c.startswith(SIN_DATO) or (col == "apoyo" and c.strip() in ("", "—", "–", "-")):
        return None
    for v in sorted(VOCAB[col], key=len, reverse=True):
        if c.startswith(v) and not c[len(v)].isalnum():
            return v
    raise ValueError(f"{col}: valor no reconocido «{cell.strip()}»")


def _usa(cell, n):
    """Previous step numbers named in a usa_previos cell (ranges expanded, text in parentheses ignored)."""
    out = set()
    for a, b in re.findall(r"(\d+)(?:\s*[-–—]\s*(\d+))?", re.sub(r"\(.*", "", cell)):
        out.update(range(int(a), int(b or a) + 1))
    return sorted(k for k in out if 0 < k < n)


def _fit(cells, width, idx):
    """Cells merged back to `width` columns when a `|` inside a cell split it: first merge whose values are valid."""
    extra = len(cells) - width
    for cuts in itertools.combinations_with_replacement(range(width), extra):
        merged, pos = [], 0
        for col in range(width):
            take = 1 + cuts.count(col)
            merged.append("|".join(cells[pos:pos + take]))
            pos += take
        try:
            for col in COLS:
                _value(col, merged[idx[col]])
            return merged
        except ValueError:
            continue
    raise ValueError("fila con columnas de más: " + " | ".join(cells)[:120])


def parse_rows(text):
    """Rows of the per-step table: n, puedo, produce, comprueba, valor, apoyo (None = sin dato) and usa (list)."""
    idx, rows = None, []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            if rows:
                break
            continue
        cells = [c.strip() for c in line.replace("\\|", "¦").strip("|").split("|")]
        if _plain(cells[0]).startswith("paso"):
            names = [_plain(c) for c in cells]
            idx = {k: names.index(k) for k in COLS + ("usa_previos",)}
            width = len(names)
            continue
        if idx is None or not cells[0] or set(cells[0]) <= set("-: "):
            continue
        m = re.match(r"\D{0,3}(\d+)", cells[0])
        if not m:
            raise ValueError(f"fila sin número de paso: {line[:80]}")
        if len(cells) > width:
            cells = _fit(cells, width, idx)
        if len(cells) < width:
            raise ValueError(f"fila con columnas de menos: {line[:80]}")
        n = int(m.group(1))
        try:
            row = {"n": n, **{k: _value(k, cells[idx[k]]) for k in COLS}, "usa": _usa(cells[idx["usa_previos"]], n)}
        except ValueError as e:
            raise ValueError(f"paso {n}: {e}")
        rows.append(row)
    if not rows:
        raise ValueError("no hay tabla por paso")
    return rows


def parse_datos(text):
    """The `Datos:` line as {proyecto, inicia, primer_pct}; None when the output has no such line (v2.0, v2.1)."""
    m = re.search(r"^[`*> \t]*Datos:[`* \t]*(.+)$", text, re.M)
    if not m:
        return None
    kv = {k.strip().lower(): v.strip(" `*.") for k, v in re.findall(r"([\w_]+)\s*=\s*([^·|;]+)", m.group(1))}
    proyecto = _plain(kv.get("proyecto", ""))
    if proyecto not in PROYECTO:
        raise ValueError(f"Datos: proyecto «{kv.get('proyecto')}» no es uno de {PROYECTO}")
    num = re.match(r"\d+", kv.get("proyecto_inicia", ""))
    first = kv.get("primer_resultado_pct", "").lower()
    pct = re.match(r"\d+(?:[.,]\d+)?", first)
    if not pct and not first.startswith("nunca"):
        raise ValueError("Datos: falta primer_resultado_pct (número o `nunca`)")
    return {"proyecto": proyecto, "inicia": int(num.group()) if num else None,
            "primer_pct": float(pct.group().replace(",", ".")) if pct else 100.0}


def _third(rows):
    return max(1, len(rows) // 3)


def sin_dato(rows):
    return {"practica": [r["n"] for r in rows if None in (r["produce"], r["comprueba"], r["valor"])],
            "recorrido": [r["n"] for r in rows if r["puedo"] is None]}


def d7(rows, datos):
    k = _third(rows)
    data = [r for r in rows if None not in (r["produce"], r["comprueba"], r["valor"])]
    good = [r for r in data if r["produce"] == "sí" and r["comprueba"] == "sí" and r["valor"] != "relleno"]
    v = len(good) / len(data) if data else 0.0
    last_start = rows[-k]["n"]
    if datos["proyecto"] == "real":
        p = 1.0 if datos["inicia"] is not None and datos["inicia"] < last_start else 0.75
    else:
        p = 0.5 if datos["proyecto"] == "sin destinatario" else 0.0
    ajustes = []
    abiertos = [r["n"] for r in rows[:k] if r["apoyo"] == "abierto"]
    tail = [r["apoyo"] for r in rows[-k:] if r["apoyo"] is not None]
    if abiertos:
        ajustes.append(f"-1 práctica abierta en el primer tercio (paso {abiertos[0]})")
    elif tail and all(a == "guiado" for a in tail):
        ajustes.append("-1 el último tercio sigue todo guiado")
    run = best = 0
    for r in rows:
        run = run + 1 if r["produce"] in ("sigue", "consume") else 0
        best = max(best, run)
    if best > 2:
        ajustes.append(f"-1 {best} pasos seguidos sin producir")
    valor = max(0.0, 4 * (0.75 * v + 0.25 * p) - len(ajustes)) if len(data) >= MIN_D7 else None
    return {"valor": valor, "v": v, "p": p, "n": len(data), "ajustes": ajustes}


def d8(rows, datos):
    data = [r for r in rows if r["puedo"] is not None]
    t = sum(r["puedo"] == "atorado" for r in data)
    a = sum({"sí": 1, "con ayuda": 0.5, "atorado": 0}[r["puedo"]] for r in data) / len(data) if data else 0.0
    ajustes = []
    if datos["primer_pct"] is not None and datos["primer_pct"] > 15:
        ajustes.append(f"-1 primer resultado visible al {datos['primer_pct']:g} % de las horas")
    if len(rows) > 6 and not any(r["n"] - m >= 3 for r in rows for m in r["usa"]):
        ajustes.append("-1 ningún paso usa algo de 3 o más pasos atrás")
    return {"valor": max(0.0, 4 * a - 0.5 * t - len(ajustes)), "a": a, "t": t, "n": len(data), "ajustes": ajustes}


def detail(text, datos=None):
    """D7, D8 and their inputs for one judge output; `datos` replaces a missing `Datos:` line."""
    rows = parse_rows(text)
    datos = parse_datos(text) or datos
    if datos is None:
        raise ValueError("sin línea `Datos:` ni datos aparte")
    return {"D7": d7(rows, datos), "D8": d8(rows, datos), "sin_dato": sin_dato(rows), "pasos": len(rows),
            "datos": datos}


def main():
    text = open(sys.argv[1], encoding="utf-8").read()
    datos = json.load(open(sys.argv[2], encoding="utf-8")).get(sys.argv[3]) if len(sys.argv) > 3 else None
    print(json.dumps(detail(text, datos), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
