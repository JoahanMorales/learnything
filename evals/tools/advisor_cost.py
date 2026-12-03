"""Advisor (Opus) cost hidden inside subagent transcripts: usage.iterations entries of type advisor_message,
which gen_stats.py does not count. Usage: python -I evals/tools/advisor_cost.py "DIR1;DIR2" T01=agentid ... (Opus 5.5: in 4, cache read 0.2, out 20)."""
import json, os, sys

dirs = sys.argv[1].split(";")
out = {}
for arg in sys.argv[2:]:
    t, a = arg.split("=")
    p = next(os.path.join(d, f"agent-{a}.jsonl") for d in dirs if os.path.exists(os.path.join(d, f"agent-{a}.jsonl")))
    seen = {}
    top_in_check = []
    for line in open(p, encoding="utf-8"):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") != "assistant":
            continue
        u = (d.get("message") or {}).get("usage") or {}
        rid = d.get("requestId") or d.get("uuid")
        adv = [x for x in (u.get("iterations") or []) if x.get("type") == "advisor_message"]
        if adv:
            seen[rid] = (adv, u)
    inp = outp = cr = cw = 0
    for adv, u in seen.values():
        for x in adv:
            inp += x.get("input_tokens") or 0
            outp += x.get("output_tokens") or 0
            cr += x.get("cache_read_input_tokens") or 0
            cw += x.get("cache_creation_input_tokens") or 0
        top_in_check.append((u.get("input_tokens"), u.get("output_tokens")))
    usd = (inp * 4 + outp * 20 + cr * 0.2 + cw * 5) / 1e6
    out[t] = {"calls": len(seen), "in": inp, "out": outp, "cache_read": cr, "cache_write": cw,
              "usd": round(usd, 2), "top_level_usage_of_those_requests": top_in_check[:3]}
print(json.dumps(out, indent=1))
