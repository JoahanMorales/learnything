"""Score table from judge v1 outputs (evals/judge.md §Salida).

Usage: python -I evals/tools/score_table.py CODES.json JUDGE_DIR ROUND [BASE_ROUND]
CODES.json maps "r1/T01" -> "J271". JUDGE_DIR holds <code>.judge.md files, or is a pattern such as
"evals/runs/{round}/judge-v1" holding <tema>.md files. Each <JUDGE_DIR>/<code>.judge.md starts with
"<code> | D1 n | D2 n | D3 n | D4 n | D5 n | D6 n | D7 n". Prints a markdown table for ROUND and, with BASE_ROUND,
the per-topic and per-dimension change against it.
"""
import json
import os
import re
import sys

W = {"D1": 20, "D2": 15, "D3": 20, "D4": 20, "D5": 10, "D6": 10, "D7": 5}
DIMS = list(W)
LINE = re.compile(r"(J\d+)\s*\|\s*" + r"\s*\|\s*".join(rf"{d}\s*(\d)" for d in DIMS))


def score(d):
    return sum(d[k] / 4 * W[k] for k in DIMS)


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
        m = LINE.search(open(path, encoding="utf-8").read())
        if not m:
            raise SystemExit(f"{path}: no score line")
        out[tema] = dict(zip(DIMS, map(int, m.groups()[1:])))
    return out


def avg(rows, k):
    return sum(r[k] for r in rows.values()) / len(rows)


def main():
    codes = json.load(open(sys.argv[1], encoding="utf-8"))
    judge_dir, rnd = sys.argv[2], sys.argv[3]
    base = sys.argv[4] if len(sys.argv) > 4 else None
    cur = load(codes, judge_dir, rnd)
    old = load(codes, judge_dir, base) if base else {}
    head = "| Tema | " + " | ".join(DIMS) + " | Puntaje |" + (f" {base} | Δ |" if base else "")
    print(head)
    print("|" + "---|" * (len(DIMS) + 2 + (2 if base else 0)))
    for t, d in sorted(cur.items()):
        row = f"| {t} | " + " | ".join(str(d[k]) for k in DIMS) + f" | {score(d):.1f} |"
        if base and t in old:
            row += f" {score(old[t]):.1f} | {score(d) - score(old[t]):+.1f} |"
        print(row)
    mean = {k: avg(cur, k) for k in DIMS}
    total = sum(score(d) for d in cur.values()) / len(cur)
    row = "| **Promedio** | " + " | ".join(f"**{mean[k]:.2f}**" for k in DIMS) + f" | **{total:.1f}** |"
    if base and old:
        ob = sum(score(d) for d in old.values()) / len(old)
        row += f" **{ob:.1f}** | **{total - ob:+.1f}** |"
    print(row)
    if base and old:
        print("| **Δ por dimensión** | " + " | ".join(f"{mean[k] - avg(old, k):+.2f}" for k in DIMS) + " | | | |")
    print(f"\n{len(cur)} rutas de {rnd}" + (f"; {len(old)} de {base}" if base else ""))


if __name__ == "__main__":
    main()
