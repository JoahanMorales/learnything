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
v2.3 (judge-v2.md §v2.3, `--v23` or version="2.3"): credit is graded instead of all-or-nothing.
  D7 = 4 * (0.75 * v + 0.25 * p) - adjustments, floored at 0
       v = mean over the steps with data of [produce = sí] * c * [valor != relleno], with c by `comprueba`:
           sí (self-contained) 1 · abierta (the judge opened what the check depends on) 1 · débil 0.5 ·
           declarada (tried, could not see it) 0.5 · no 0 · sin abrir (not tried: out of openings) r, the mean credit
           of this route's attempted external checks (abierta 1, declarada 0.5, `no (abierta…` 0), 0.5 with < 3 attempts
       p = d * f * m · d by `proyecto`: público 1 · persona 0.75 · sin destinatario 0.5 · no 0 (a v2.2 `real` counts 1)
           f = share of `proyecto_pasos` (the steps from proyecto_inicia on when the line does not list them) whose
               puedo is not atorado · m = 1 when the project starts in the first third of the route,
               0.75 from two thirds on, linear in between
       -1 if a step of the first third has apoyo = abierto; else -max(0, 2g - 1), g = share of guiado in the last third
       -1 if more than 2 steps in a row have produce = sigue or consume
  D7 verificado (reported, not scored): the same formula with only verified credit (débil, declarada and sin abrir
       count 0; persona counts as sin destinatario).
  D8 is the same in every version.
v2.4 (judge-v2.md §v2.4, `--v24` or version="2.4"): the v2.3 formula with one change in the support adjustment:
       -o, o = share of the first-third steps with data whose apoyo = abierto (v2.3: a whole -1 for any), and
       -max(0, 2g - 1) for the guided last third; the two do not add up, the larger one counts.
A cell `sin dato` takes the step out of the count it belongs to (produce, comprueba, valor: v · puedo: a and t) and
breaks a run of passive steps. Thirds: with N rows, the first third is steps 1..max(1, N // 3) and the last third the
final max(1, N // 3) rows.

Usage: python -X utf8 -I evals/tools/walk_score.py JUDGE.md [DATOS.json CODE] [--v23 | --v24]
"""
import itertools
import json
import re
import sys

COLS = ("puedo", "produce", "comprueba", "valor", "apoyo")
VOCAB = {
    "puedo": ("sí", "con ayuda", "atorado"),
    "produce": ("sí", "sigue", "consume"),
    "comprueba": ("sí", "abierta", "débil", "declarada", "sin abrir", "no"),  # v2.2 writes only sí / no
    "valor": ("real", "propósito", "relleno"),
    "apoyo": ("guiado", "parcial", "abierto"),
}
PROYECTO = ("real", "público", "persona", "sin destinatario", "no")  # v2.2: real · v2.3: público, persona
CREDITO = {"sí": 1.0, "abierta": 1.0, "débil": 0.5, "declarada": 0.5, "no": 0.0}  # v2.3; `sin abrir` takes the rate
DESTINO = {"real": 1.0, "público": 1.0, "persona": 0.75, "sin destinatario": 0.5, "no": 0.0}
MIN_TASA = 3  # v2.3: fewer attempted external checks than this and `sin abrir` earns 0.5
SIN_DATO = "sin dato"
MIN_D7 = 3  # v2.2.1: fewer steps with data than this and D7 is `sin dato`


def _plain(s):
    s = re.sub(r"[`*]", "", s).strip().lower().replace("proposito", "propósito").replace("debil", "débil")
    s = s.replace("publico", "público")
    return "sí" + s[2:] if re.match(r"si\b", s) else s


def _value(col, cell):
    """Normalized value of a cell, None for `sin dato` (or an empty apoyo), ValueError if it is not in the vocabulary."""
    c = _plain(cell) + " "
    if c.startswith(SIN_DATO) or (col == "apoyo" and c.strip() in ("", "—", "–", "-")):
        return None
    for v in sorted(VOCAB[col], key=len, reverse=True):
        if c.startswith(v) and not c[len(v)].isalnum():
            return "no abierta" if col == "comprueba" and re.match(r"no\s*\(\s*abiert", c) else v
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
    pasos = set()
    for a, b in re.findall(r"(\d+)(?:\s*[-–—]\s*(\d+))?", kv.get("proyecto_pasos", "")):
        pasos.update(range(int(a), int(b or a) + 1))
    out = {"proyecto": proyecto, "inicia": int(num.group()) if num else None,
           "primer_pct": float(pct.group().replace(",", ".")) if pct else 100.0}
    if "proyecto_pasos" in kv:  # v2.3 only: a v2.2 line keeps its three keys
        out["pasos"] = sorted(pasos)
    return out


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
    if datos["proyecto"] in ("real", "público", "persona"):  # v2.2 has no grades: a v2.3 project counts as real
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


def _factible(rows):
    """Share of the steps with data that the learner can do (sí or con ayuda); None without data."""
    data = [r for r in rows if r["puedo"] is not None]
    return sum(r["puedo"] != "atorado" for r in data) / len(data) if data else None


def d7_v23(rows, datos, abierto_proporcional=False):
    """v2.3: graded credit per step and per project (module docstring). Also the verified-only D7.
    abierto_proporcional (v2.4): the open-practice adjustment is the share of open steps in the first third."""
    k = _third(rows)
    data = [r for r in rows if None not in (r["produce"], r["comprueba"], r["valor"])]
    cuenta = {c: sum(r["comprueba"] == c for r in data) for c in VOCAB["comprueba"] + ("no abierta",)}
    tried = cuenta["abierta"] + cuenta["declarada"] + cuenta["no abierta"]
    tasa = (cuenta["abierta"] + 0.5 * cuenta["declarada"]) / tried if tried >= MIN_TASA else 0.5
    credito = {**CREDITO, "no abierta": 0.0, "sin abrir": tasa}
    firme = {"sí": 1.0, "abierta": 1.0}
    cuenta["no"] += cuenta.pop("no abierta")

    def share(table):
        ok = [table.get(r["comprueba"], 0.0) for r in data if r["produce"] == "sí" and r["valor"] != "relleno"]
        return sum(ok) / len(data) if data else 0.0

    v, v_firme = share(credito), share(firme)
    proyecto = datos["proyecto"]
    d = DESTINO[proyecto]
    nums = [r["n"] for r in rows]
    if proyecto == "no":
        f = m = 0.0
    else:
        pasos = [r for r in rows if r["n"] in datos.get("pasos", ())] or (
            [r for r in rows if datos["inicia"] is not None and r["n"] >= datos["inicia"]])
        f = _factible(pasos)
        f = 1.0 if f is None else f
        if datos["inicia"] in nums and len(rows) > 1:
            pos = nums.index(datos["inicia"]) / (len(rows) - 1)
            m = 1.0 - 0.25 * min(1.0, max(0.0, (pos - 1 / 3) * 3))
        else:
            m = 1.0 if datos["inicia"] in nums else 0.75
    p = d * f * m
    p_firme = (0.5 if proyecto == "persona" else d) * f * m
    ajustes, total = [], 0.0
    abiertos = [r["n"] for r in rows[:k] if r["apoyo"] == "abierto"]
    tail = [r["apoyo"] for r in rows[-k:] if r["apoyo"] is not None]
    g = sum(a == "guiado" for a in tail) / len(tail) if tail else 0.0
    if abierto_proporcional:
        head = [r["apoyo"] for r in rows[:k] if r["apoyo"] is not None]
        o = len(abiertos) / len(head) if head else 0.0
        if o > 0 and o >= 2 * g - 1:
            ajustes.append(f"-{o:.2f} práctica abierta en {o * 100:.0f} % del primer tercio "
                           f"(paso{'s' if len(abiertos) > 1 else ''} {', '.join(map(str, abiertos))})")
            total += o
        elif 2 * g - 1 > 0:
            ajustes.append(f"-{2 * g - 1:.2f} último tercio guiado en {g * 100:.0f} %")
            total += 2 * g - 1
    elif abiertos:
        ajustes.append(f"-1 práctica abierta en el primer tercio (paso {abiertos[0]})")
        total += 1
    elif 2 * g - 1 > 0:
        ajustes.append(f"-{2 * g - 1:.2f} último tercio guiado en {g * 100:.0f} %")
        total += 2 * g - 1
    run = best = 0
    for r in rows:
        run = run + 1 if r["produce"] in ("sigue", "consume") else 0
        best = max(best, run)
    if best > 2:
        ajustes.append(f"-1 {best} pasos seguidos sin producir")
        total += 1
    enough = len(data) >= MIN_D7
    return {"valor": max(0.0, 4 * (0.75 * v + 0.25 * p) - total) if enough else None, "v": v, "p": p, "n": len(data),
            "ajustes": ajustes, "d": d, "f": f, "m": m, "tasa": tasa, "comprueba": cuenta,
            "verificado": max(0.0, 4 * (0.75 * v_firme + 0.25 * p_firme) - total) if enough else None}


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


def detail(text, datos=None, version="2.2"):
    """D7, D8 and their inputs for one judge output; `datos` replaces a missing `Datos:` line.
    version "2.2" reproduces the published v2.2 tables; "2.3" uses the graded D7; "2.4" the graded D7 with the
    proportional open-practice adjustment."""
    rows = parse_rows(text)
    datos = parse_datos(text) or datos
    if datos is None:
        raise ValueError("sin línea `Datos:` ni datos aparte")
    d7_fn = {"2.3": d7_v23, "2.4": lambda r, d: d7_v23(r, d, abierto_proporcional=True)}.get(version, d7)
    return {"D7": d7_fn(rows, datos), "D8": d8(rows, datos), "sin_dato": sin_dato(rows), "pasos": len(rows),
            "datos": datos}


def version_flag(argv):
    """Formula version named by the flags: --v24, --v23, or 2.2 (the published v2.2 tables)."""
    return "2.4" if "--v24" in argv else "2.3" if "--v23" in argv else "2.2"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    text = open(args[0], encoding="utf-8").read()
    datos = json.load(open(args[1], encoding="utf-8")).get(args[2]) if len(args) > 2 else None
    print(json.dumps(detail(text, datos, version_flag(sys.argv[1:])), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
