"""Judge-facing copy of evals/judge-v2.md: only the rules an instance needs.

Keeps the sections from «Qué recibe cada instancia» up to (not including) «Cómo se corre», so a judge instance does not
read the history, the benchmark route names or what is expected of them.

Usage: python -X utf8 -I evals/tools/judge_brief.py evals/judge-v2.md OUT_DIR   (writes OUT_DIR/juez.md)
"""
import os
import sys

START, END = "## Qué recibe cada instancia", "## Cómo se corre"


def brief(text):
    i, j = text.index(START), text.index(END)
    if j < i:
        raise ValueError("sections out of order")
    return "# Juez v2 · reglas para la instancia\n\n" + text[i:j].rstrip() + "\n"


def main():
    src, out = sys.argv[1:3]
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "juez.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(brief(open(src, encoding="utf-8").read()))


if __name__ == "__main__":
    main()
