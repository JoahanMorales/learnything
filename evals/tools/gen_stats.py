"""Generation cost per route measured from the subagent transcripts (not self-reported).
Usage: python -I gen_stats.py SUBAGENTS_DIR T01=agentid T02=agentid ..."""
import collections
import datetime
import json
import os
import sys

GAP_CAP = 600  # a gap longer than 10 min between transcript events is a pause, not work


def stats(path):
    tools = collections.Counter()
    req_usage = {}
    times = []
    model = None
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            try:
                d = json.loads(line)
            except ValueError:
                continue
            ts = d.get("timestamp")
            if ts:
                times.append(datetime.datetime.fromisoformat(ts.replace("Z", "+00:00")))
            m = d.get("message") or {}
            if d.get("type") == "assistant":
                model = m.get("model") or model
                u = m.get("usage") or {}
                req_usage[d.get("requestId") or d.get("uuid")] = u
                for b in m.get("content") or []:
                    if isinstance(b, dict) and b.get("type") == "tool_use":
                        tools[b.get("name")] += 1
    times.sort()
    active = sum(min((b - a).total_seconds(), GAP_CAP) for a, b in zip(times, times[1:]))
    wall = (times[-1] - times[0]).total_seconds() if times else 0
    tok = collections.Counter()
    for u in req_usage.values():
        for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"):
            tok[k] += u.get(k) or 0
    # claude-sonnet-5-5 list prices per 1M tokens (claude-api skill table, cached 2026-11-03): input 2, output 10,
    # cache read 0.10; 5-min cache write at the standard 1.25x input = 2.50.
    usd = (tok["input_tokens"] * 2 + tok["output_tokens"] * 10 + tok["cache_read_input_tokens"] * 0.10
           + tok["cache_creation_input_tokens"] * 2.50) / 1e6
    return {"model": model, "tools": dict(tools), "tokens": dict(tok), "requests": len(req_usage),
            "active_s": round(active), "wall_s": round(wall), "usd": round(usd, 2)}


def main():
    d = sys.argv[1]
    out = {}
    for arg in sys.argv[2:]:
        tid, aid = arg.split("=")
        out[tid] = stats(os.path.join(d, f"agent-{aid}.jsonl"))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
