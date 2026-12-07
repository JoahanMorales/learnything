"""Provenance audit of the check pages of a playbook-v4 route, next to audit_provenance.py (which covers resources).
Every URL in `chequeo.url`, every URL written in a `practica` and the URLs of `proyecto.destino` must appear in the
RESULTS of WebSearch or WebFetch in the generating subagent's transcript, or be the URL of a WebFetch call the
subagent made (a page it opened itself). It also counts how many check pages the transcript shows as opened
(WebFetch call on that URL, or a browser navigation to it).

Usage: python -X utf8 -I evals/tools/audit_checks.py ROUTE.json TRANSCRIPT.jsonl"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import audit_provenance as ap  # noqa: E402
import check  # noqa: E402

URL_RE = re.compile(r"https?://[^\s<>\"'«»)\]]+")


def opened_urls(entries):
    """URLs the subagent opened itself: WebFetch calls, browser navigations and curl/pdf downloads in Bash."""
    fetched, browsed, shell = set(), set(), ""
    for d in entries:
        for b in (d.get("message") or {}).get("content") or []:
            if not (isinstance(b, dict) and b.get("type") == "tool_use"):
                continue
            name, inp = b.get("name") or "", b.get("input") or {}
            if name == "WebFetch" and isinstance(inp.get("url"), str):
                fetched.add(inp["url"])
            elif "navigate" in name or "preview_start" in name or "browser_batch" in name:
                browsed.update(URL_RE.findall(json.dumps(inp, ensure_ascii=False)))
            elif name == "Bash":
                shell += " " + str(inp.get("command", ""))
    return fetched, browsed, shell


def main():
    route = json.load(open(sys.argv[1], encoding="utf-8"))
    entries = ap.load(sys.argv[2])
    text, _ = ap.source_text(entries)
    fetched, browsed, shell = opened_urls(entries)
    norm = check.normalize_url
    f_norm, b_norm = {norm(u) for u in fetched}, {norm(u) for u in browsed}

    def known(url):
        vid = check.youtube_id(url)
        return any(n in text for n in [url, url.rstrip("/")] + ([vid] if vid else [])) or norm(url) in f_norm

    wanted = []  # (where, url, is_check)
    for p in route.get("pasos") or []:
        c = p.get("chequeo") if isinstance(p.get("chequeo"), dict) else {}
        if isinstance(c.get("url"), str) and c["url"].startswith("http"):
            wanted.append((f"paso {p.get('n')} chequeo", c["url"], True))
        for u in URL_RE.findall(p.get("practica") or ""):
            wanted.append((f"paso {p.get('n')} práctica", u.rstrip(".,;:"), False))
    d = (route.get("proyecto") or {}).get("destino") or {}
    for k in ("pagina_para_publicar", "url_ejemplo"):
        if isinstance(d.get(k), str) and d[k].startswith("http"):
            wanted.append((f"proyecto.destino.{k}", d[k], True))

    missing = [(w, u) for w, u, _ in wanted if not known(u)]
    checks = {norm(u): u for _, u, is_check in wanted if is_check}
    opened = [u for n, u in checks.items()
              if n in f_norm or n in b_norm or u in shell or u.rstrip("/") in shell]
    print(f"{route.get('tema_id')}: {len(wanted) - len(missing)}/{len(wanted)} check and practice URLs in WebSearch/WebFetch "
          f"results or fetched · check pages {len(checks)} · opened in the transcript {len(opened)} "
          f"(WebFetch {sum(1 for n in checks if n in f_norm)}, browser {sum(1 for n in checks if n in b_norm and n not in f_norm)})")
    for w, u in missing:
        print(f"   NOT IN SEARCH/FETCH OUTPUT: {w}: {u}")
    for n, u in checks.items():
        if u not in opened:
            print(f"   CHECK PAGE NOT OPENED IN THE TRANSCRIPT: {u}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
