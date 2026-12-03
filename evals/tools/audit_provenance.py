"""Independent provenance audit: every resource URL of a route must appear in the RESULTS of search/fetch tools
(WebSearch, WebFetch) in the generating subagent's transcript, not just in the log the agent itself wrote.
Usage: python -I audit_provenance.py ROUTE.json TRANSCRIPT.jsonl EVALS_DIR"""
import json
import sys

sys.path.insert(0, sys.argv[3] if len(sys.argv) > 3 else ".")
import check  # noqa: E402

SOURCE_TOOLS = {"WebSearch", "WebFetch"}


def load(path):
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            try:
                out.append(json.loads(line))
            except ValueError:
                pass
    return out


def source_text(entries):
    """Results of search/fetch tools only; never Write/Edit/Bash, which could echo the route itself."""
    names = {}
    for d in entries:
        for b in (d.get("message") or {}).get("content") or []:
            if isinstance(b, dict) and b.get("type") == "tool_use":
                names[b.get("id")] = b.get("name")
    chunks, counts = [], {}
    for d in entries:
        content = (d.get("message") or {}).get("content")
        if not isinstance(content, list):
            continue
        for b in content:
            if not (isinstance(b, dict) and b.get("type") == "tool_result"):
                continue
            name = names.get(b.get("tool_use_id"))
            counts[name] = counts.get(name, 0) + 1
            if name not in SOURCE_TOOLS:
                continue
            c = b.get("content")
            if isinstance(c, list):
                c = " ".join(x.get("text", "") for x in c if isinstance(x, dict))
            chunks.append(str(c))
            if d.get("toolUseResult") is not None:
                chunks.append(json.dumps(d["toolUseResult"], ensure_ascii=False))
    text = "\n".join(chunks)
    return text.replace("\\/", "/").replace("\\u0026", "&").replace("&amp;", "&"), counts


def main():
    route = json.load(open(sys.argv[1], encoding="utf-8"))
    text, counts = source_text(load(sys.argv[2]))
    missing, total = [], 0
    for _, r in check.iter_resources(route):
        total += 1
        url = r["url"]
        vid = check.youtube_id(url)
        needles = [url, url.rstrip("/")] + ([vid] if vid else [])
        if not any(n in text for n in needles):
            missing.append(url)
    print(f"{route.get('tema_id')}: {total - len(missing)}/{total} URLs in WebSearch/WebFetch results · tool calls {counts}")
    for m in missing:
        print("   NOT IN SEARCH/FETCH OUTPUT:", m)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
