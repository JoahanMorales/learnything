"""Blind pack for a benchmark route (evals/benchmark/*.json) before judge v2 reads it.

Removes what names the roadmap or says whether it is a reference or a control (`nombre`, `tipo_benchmark`, `fuente`,
`notas`), replaces `tema_id` with the opaque code, and then runs judge_evidence.py on the result, so the judge gets
the same <code>.route.json + <code>.evidence.md pair as for a generated route. `perfil` stays: it is the request.
The resources still carry their real URLs, so a judge can recognise a famous course; the code only hides our labels.

Usage: python -X utf8 -I evals/tools/benchmark_pack.py ROUTE.json CODE OUT_DIR
"""
import json
import os
import subprocess
import sys
import tempfile

HIDDEN = ("nombre", "tipo_benchmark", "fuente", "notas")


def blind(route, code):
    out = {k: v for k, v in route.items() if k not in HIDDEN}
    out["tema_id"] = code
    return out


def main():
    src, code, out_dir = sys.argv[1:4]
    here = os.path.dirname(os.path.abspath(__file__))
    route = blind(json.load(open(src, encoding="utf-8")), code)
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, f"{code}.json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(route, fh, ensure_ascii=False)
        subprocess.run([sys.executable, "-X", "utf8", "-I", os.path.join(here, "judge_evidence.py"), path, code, out_dir,
                        os.path.dirname(here)], check=True)


if __name__ == "__main__":
    main()
