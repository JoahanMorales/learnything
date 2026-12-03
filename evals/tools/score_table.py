"""Score table from judge outputs (evals/judge.md §Salida for v1, evals/judge-v2.md §Salida for v2).

Usage: python -I evals/tools/score_table.py CODES.json JUDGE_DIR ROUND [BASE_ROUND] [--benchmark]
CODES.json maps "r1/T01" -> "J271". JUDGE_DIR holds <code>.judge.md files, or is a pattern such as
"evals/runs/{round}/judge-v1" holding <tema>.md files. Each file has one score line that starts with the code:
  v1         "<code> | D1 n | D2 n | D3 n | D4 n | D5 n | D6 n | D7 n"          weights W1
  v2         "<code> | D1 n | ... | D7 n | D8 n"                                 weights W2
  benchmark  "<code> | D2 n | D3 n | D6 n | D7 n | D8 n" (or a v2 line with --benchmark): only those five count,
             score = (D2*10 + D3*10 + D6*10 + D7*15 + D8*15) / 4 / 60 * 100 (judge-v2.md §Benchmark)
The line may come after the judge's Phase A text. Prints a markdown table for ROUND and, with BASE_ROUND, the
per-topic and per-dimension change against it.
"""
import json
import os
import re
import sys

W1 = {"D1": 20, "D2": 15, "D3": 20, "D4": 20, "D5": 10, "D6": 10, "D7": 5}
W2 = {"D1": 15, "D2": 10, "D3": 10, "D4": 15, "D5": 10, "D6": 10, "D7": 15, "D8": 15}
BENCH = ("D2", "D3", "D6", "D7", "D8")
W = W1  # kept for callers of the v1 script
LINE = re.compile(r"^[`*> \t]*([A-Za-z][\w.-]*)\s*\|\s*(D\d\s*\d(?:\s*\|\s*D\d\s*\d)*)[`* \t]*$", re.M)


def parse(text):
    """Dimensions of the first score line in a judge output, in the order written."""
    for m in LINE.finditer(text):
        d = {k: int(v) for k, v in re.findall(r"(D\d)\s*(\d)", m.group(2))}
        if list(d) in (list(W1), list(W2), list(BENCH)) and all(0 <= v <= 4 for v in d.values()):
            return d
    raise ValueError("no score line")


def benchmark_score(d):
    return sum(d[k] * W2[k] for k in BENCH) / 4 / sum(W2[k] for k in BENCH) * 100


def score(d):
    if list(d) == list(BENCH):
        return benchmark_score(d)
    w = W2 if "D8" in d else W1
    return sum(d[k] / 4 * w[k] for k in w)


def load(codes, judge_dir, rnd):
    out = {}
    for key, code in sorted(codes.items()):
        r, tema = key.split("/")
        if r != rnd:
            continue
        path = os.path.join(judge_dir, f"{code}.judge.md")
        if not os.path.exists(path):  # repo layout: runs/<round>/judge-v1/<tema>.md
            path = os.path.join(judge_dir.replace("{round}", r), f"{tema}.md")
        if not os.path.exists(path):
            continue
        try:
            out[tema] = parse(open(path, encoding="utf-8").read())
        except ValueError:
            raise SystemExit(f"{path}: no score line")
    return out


def avg(rows, k):
    return sum(r[k] for r in rows.values()) / len(rows)


def main():
    args = [a for a in sys.argv[1:] if a != "--benchmark"]
    bench = "--benchmark" in sys.argv[1:]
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
        row = f"| {t} | " + " | ".join(str(d[k]) for k in dims) + f" | {score(d):.1f} |"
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
