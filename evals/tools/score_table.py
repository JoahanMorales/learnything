"""Score table from judge outputs (evals/judge.md §Salida for v1, evals/judge-v2.md §Salida for v2).

Usage: python -I evals/tools/score_table.py CODES.json JUDGE_DIR ROUND [BASE_ROUND] [--benchmark]
CODES.json maps "r1/T01" -> "J271". JUDGE_DIR holds <code>.judge.md files, or is a pattern such as
"evals/runs/{round}/judge-v1" holding <tema>.md files. Each file has one score line that starts with the code:
  v1         "<code> | D1 n | D2 n | D3 n | D4 n | D5 n | D6 n | D7 n"          weights W1
  v2         "<code> | D1 n | ... | D7 n | D8 n"                                 weights W2
  benchmark  "<code> | D2 n | D3 n | D6 n | D7 n | D8 n" (or a v2 line with --benchmark): only those five count,
             score = (D2*10 + D3*10 + D6*10 + D7*15 + D8*15) / 4 / 60 * 100 (judge-v2.md §Benchmark)
  v2.2       "<code> | D1 n | ... | D6 n" (benchmark: "<code> | D2 n | D3 n | D6 n"): D7 and D8 are not in the line,
             walk_score.py computes them (decimals, 0-4) from the per-step table and the `Datos:` line of the output
The line may come after the judge's Phase A text. Prints a markdown table for ROUND and, with BASE_ROUND, the
per-topic and per-dimension change against it.

--v22 (judge-v2.md v2.2): D7 and D8 always come from the per-step table, also for a v2.0/v2.1 output that wrote
integers; an output without a `Datos:` line takes its project and first-result data from JUDGE_DIR/datos.json
({code: {"proyecto": "real" | "sin destinatario" | "no", "inicia": n | null, "primer_pct": x | null}}). A value of
CODES.json may be a list of codes: one judge output each, averaged per dimension, and a second table reports the gap
between the two judges (noise). After the tables, one line per judge output with v, p, a, t, adjustments and the
steps left out as `sin dato`.
--v23 (judge-v2.md v2.3): the same tables with the graded D7 of walk_score.py (version "2.3"). The detail lines add
the `comprueba` counts, the project factors d, f and m, and the verified-only D7. On a v2.2 output it gives the v2.3
formula over v2.2 cells (`sí` and `real` at full credit), which is an upper bound, not a v2.3 judgement.
--v24 (judge-v2.md v2.4): the v2.3 tables with the proportional open-practice adjustment (walk_score.py "2.4").
v2.2.1: a D7 with fewer than 3 steps with data is `sin dato` (None). The table shows it as such; that route's score
uses only the dimensions with data (weights renormalized) and carries a `*`; averages and gaps skip it.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import walk_score  # noqa: E402

W1 = {"D1": 20, "D2": 15, "D3": 20, "D4": 20, "D5": 10, "D6": 10, "D7": 5}
W2 = {"D1": 15, "D2": 10, "D3": 10, "D4": 15, "D5": 10, "D6": 10, "D7": 15, "D8": 15}
BENCH = ("D2", "D3", "D6", "D7", "D8")
V22 = ("D1", "D2", "D3", "D4", "D5", "D6")  # v2.2 score lines: D7 and D8 are computed, not written
BENCH22 = ("D2", "D3", "D6")
W = W1  # kept for callers of the v1 script
LINE = re.compile(r"^[`*> \t]*([A-Za-z][\w.-]*)\s*\|\s*(D\d\s*\d(?:\.\d+)?(?:\s*\|\s*D\d\s*\d(?:\.\d+)?)*)[`* \t]*$", re.M)


def parse(text):
    """Dimensions of the first score line in a judge output, in the order written."""
    for m in LINE.finditer(text):
        d = {k: float(v) if "." in v else int(v) for k, v in re.findall(r"(D\d)\s*(\d(?:\.\d+)?)", m.group(2))}
        if list(d) in (list(W1), list(W2), list(BENCH), list(V22), list(BENCH22)) and all(
                0 <= v <= 4 for v in d.values()):
            return d
    raise ValueError("no score line")


def judge_scores(text, datos=None, derive=False, info=None, version="2.2"):
    """Dimensions of one judge output. D7 and D8 come from the per-step table when the line does not have them
    (v2.2) or when `derive` is set; `datos` stands in for a missing `Datos:` line; `info` receives the detail."""
    d = parse(text)
    if derive or "D7" not in d:
        det = walk_score.detail(text, datos, version)
        d = {**d, "D7": det["D7"]["valor"], "D8": det["D8"]["valor"]}
        if info is not None:
            info.update(det)
    return d


def benchmark_score(d):
    return _weighted(d, BENCH)


def _weighted(d, keys):
    """Score over the dimensions with data (a `sin dato` D7 is None), weights renormalized to 100."""
    keys = [k for k in keys if d[k] is not None]
    return sum(d[k] * W2[k] for k in keys) / 4 / sum(W2[k] for k in keys) * 100


def score(d):
    if "D1" not in d:
        return benchmark_score(d)
    if "D8" in d:
        return _weighted(d, W2)
    return sum(d[k] / 4 * W1[k] for k in W1)


def mean(xs):
    """Mean of the values with data; None when none has."""
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def cell(x, spec=".2f", empty="sin dato"):
    return empty if x is None else format(x, spec)


def load(codes, judge_dir, rnd, v22=False, judges=None, version="2.2"):
    """{tema: dimensions}. With v22, a list of codes is averaged and `judges[tema]` keeps (code, dims, detail) each."""
    out = {}
    side = os.path.join(judge_dir, "datos.json")
    datos = json.load(open(side, encoding="utf-8")) if v22 and os.path.exists(side) else {}
    for key, code in sorted(codes.items()):
        r, tema = key.split("/")
        if r != rnd:
            continue
        each = []
        for c in code if isinstance(code, list) else [code]:
            path = os.path.join(judge_dir, f"{c}.judge.md")
            if not os.path.exists(path):  # repo layout: runs/<round>/judge-v1/<tema>.md
                path = os.path.join(judge_dir.replace("{round}", r), f"{tema}.md")
            if not os.path.exists(path):
                continue
            info = {}
            try:
                text = open(path, encoding="utf-8").read()
                each.append((c, judge_scores(text, datos.get(c), True, info, version) if v22 else parse(text), info))
            except ValueError as e:
                raise SystemExit(f"{path}: {e}")
        if not each:
            continue
        if not v22:
            out[tema] = each[0][1]
            continue
        dims = list(each[0][1])
        if any(list(d) != dims for _, d, _ in each):
            raise SystemExit(f"{tema}: the judges wrote different dimensions")
        out[tema] = {k: mean([d[k] for _, d, _ in each]) for k in dims}
        if judges is not None:
            judges[tema] = each
    return out


def fmt(x):
    return str(x) if isinstance(x, int) else f"{x:.2f}"


def v22_tables(cur, judges, rnd):
    dims = list(next(iter(cur.values())))
    star = lambda d: "*" if any(d[k] is None for k in dims) else ""
    print("| Tema | " + " | ".join(dims) + " | Puntaje | Jueces |")
    print("|" + "---|" * (len(dims) + 3))
    for t, d in sorted(cur.items()):
        print(f"| {t} | " + " | ".join(cell(d[k]) for k in dims) + f" | {score(d):.1f}{star(d)} | {len(judges[t])} |")
    total = sum(score(d) for d in cur.values()) / len(cur)
    print("| **Promedio** | " + " | ".join(f"**{cell(avg(cur, k))}**" for k in dims) + f" | **{total:.1f}** | |")
    if any(star(d) for d in cur.values()):
        print("\n(*) D7 `sin dato`: menos de 3 pasos con dato (judge-v2.md v2.2.1). El puntaje de esa ruta usa solo "
              "las dimensiones con dato, con los pesos renormalizados; el promedio de D7 no la cuenta.")
    pairs = {t: j for t, j in sorted(judges.items()) if len(j) == 2}
    if pairs:
        gap = lambda a, b: None if a is None or b is None else abs(a - b)
        top = lambda xs: max([x for x in xs if x is not None], default=None)
        gaps = {t: {**{k: gap(j[0][1][k], j[1][1][k]) for k in dims}, "P": abs(score(j[0][1]) - score(j[1][1]))}
                for t, j in pairs.items()}
        print("\nBrecha entre los dos jueces (ruido)\n")
        print("| Tema | " + " | ".join("Δ" + k for k in dims) + " | ΔPuntaje |")
        print("|" + "---|" * (len(dims) + 2))
        for t, g in gaps.items():
            print(f"| {t} | " + " | ".join(cell(g[k], empty="—") for k in dims) + f" | {g['P']:.1f} |")
        for name, f in (("Brecha media", mean), ("Brecha máxima", top)):
            print(f"| **{name}** | "
                  + " | ".join(f"**{cell(f([g[k] for g in gaps.values()]), empty='—')}**" for k in dims)
                  + f" | **{f([g['P'] for g in gaps.values()]):.1f}** |")
    print("\nDetalle por juez\n")
    for t, js in sorted(judges.items()):
        for code, d, info in js:
            d7, d8, sd = info["D7"], info["D8"], info["sin_dato"]
            print(f"- {t} · {code} · D7 {cell(d7['valor'])} (v={d7['v'] * 100:.0f} % de {d7['n']}, p={d7['p']:g}"
                  f"{''.join('; ' + a for a in d7['ajustes'])}) · D8 {d8['valor']:.2f} (a={d8['a'] * 100:.0f} % de "
                  f"{d8['n']}, t={d8['t']}{''.join('; ' + a for a in d8['ajustes'])}) · sin dato: práctica "
                  f"{sd['practica'] or '—'}, recorrido {sd['recorrido'] or '—'}"
                  + (f" · comprueba: {', '.join(f'{k} {n}' for k, n in d7['comprueba'].items() if n)} (tasa "
                     f"{d7['tasa']:.2f}) · proyecto d={d7['d']:g} f={d7['f']:.2f} m={d7['m']:.2f} · D7 verificado "
                     f"{cell(d7['verificado'])}" if "verificado" in d7 else ""))
    print(f"\n{len(cur)} rutas de {rnd}")


def avg(rows, k):
    return mean([r[k] for r in rows.values()])


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    bench = "--benchmark" in sys.argv[1:]
    if {"--v22", "--v23", "--v24"} & set(sys.argv[1:]):
        judges = {}
        cur = load(json.load(open(args[0], encoding="utf-8")), args[1], args[2], True, judges,
                   walk_score.version_flag(sys.argv[1:]))
        if not cur:
            raise SystemExit(f"no judge outputs for {args[2]}")
        if bench:
            cur = {t: {k: d[k] for k in BENCH} for t, d in cur.items()}
            judges = {t: [(c, {k: d[k] for k in BENCH}, i) for c, d, i in js] for t, js in judges.items()}
        return v22_tables(cur, judges, args[2])
    codes = json.load(open(args[0], encoding="utf-8"))
    judge_dir, rnd = args[1], args[2]
    base = args[3] if len(args) > 3 else None
    cur = load(codes, judge_dir, rnd)
    old = load(codes, judge_dir, base) if base else {}
    if not cur:
        raise SystemExit(f"no judge outputs for {rnd}")
    if bench:
        cur = {t: {k: d[k] for k in BENCH} for t, d in cur.items()}
    dims = list(next(iter(cur.values())))
    if any(list(d) != dims for d in cur.values()):
        raise SystemExit(f"{rnd}: score lines with different dimensions (mixed judge versions)")
    head = "| Tema | " + " | ".join(dims) + " | Puntaje |" + (f" {base} | Δ |" if base else "")
    print(head)
    print("|" + "---|" * (len(dims) + 2 + (2 if base else 0)))
    for t, d in sorted(cur.items()):
        row = f"| {t} | " + " | ".join(fmt(d[k]) for k in dims) + f" | {score(d):.1f} |"
        if base and t in old:
            row += f" {score(old[t]):.1f} | {score(d) - score(old[t]):+.1f} |"
        print(row)
    mean = {k: avg(cur, k) for k in dims}
    total = sum(score(d) for d in cur.values()) / len(cur)
    row = "| **Promedio** | " + " | ".join(f"**{mean[k]:.2f}**" for k in dims) + f" | **{total:.1f}** |"
    if base and old:
        ob = sum(score(d) for d in old.values()) / len(old)
        row += f" **{ob:.1f}** | **{total - ob:+.1f}** |"
    print(row)
    if base and old:
        delta = [f"{mean[k] - avg(old, k):+.2f}" if all(k in d for d in old.values()) else "n/a" for k in dims]
        print("| **Δ por dimensión** | " + " | ".join(delta) + " | | | |")
    print(f"\n{len(cur)} rutas de {rnd}" + (f"; {len(old)} de {base}" if base else ""))


if __name__ == "__main__":
    main()
