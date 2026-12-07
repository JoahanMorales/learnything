"""Command line: `python -m pipeline run T04 --out DIR --budget-usd N`.

Keys are read from the environment only (OPENAI_API_KEY, BRAVE_API_KEY, YOUTUBE_API_KEY) and are never printed.
`--budget-usd` has no default: a run that spends money states how much it may spend.
"""
import argparse
import os
import sys

from . import config, gates, providers
from .run import redact, run_route

KEYS = ("OPENAI_API_KEY", "BRAVE_API_KEY", "YOUTUBE_API_KEY")


def main(argv=None, env=None, transport=None, stdout=None, link_checker=None):
    env = os.environ if env is None else env
    out = stdout or sys.stdout
    ap = argparse.ArgumentParser(prog="python -m pipeline", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="generate the route of one topic of evals/topics.md")
    run.add_argument("topic", help="topic ID, like T04")
    run.add_argument("--out", required=True, help="folder for TOPIC.json and the TOPIC/ work files")
    run.add_argument("--budget-usd", required=True, type=float, help="USD this command may spend (no default)")
    run.add_argument("--model", default=config.DEFAULT_MODEL, choices=sorted(config.PRICES))
    args = ap.parse_args(argv)

    missing = [k for k in KEYS if not env.get(k)]
    if missing:
        print("ERROR: missing environment variable(s): " + ", ".join(missing), file=out)
        return 2
    secrets = tuple(env[k] for k in KEYS)
    try:
        result = run_route(
            args.topic, args.out, args.budget_usd, secrets=secrets,
            model=providers.OpenAIModel(env["OPENAI_API_KEY"], transport, args.model),
            search=providers.BraveSearch(env["BRAVE_API_KEY"], transport),
            videos=providers.YouTubeVideos(env["YOUTUBE_API_KEY"], transport),
            link_checker=link_checker or gates.live_link_checker())
    except ValueError as e:
        print("ERROR: " + redact(str(e), secrets), file=out)
        return 2
    spent = f"{result.spent_usd:.4f} USD spent (cap {result.cap_usd:g})"
    if result.ok:
        print(f"OK {args.topic}: {result.route_path} · gates passed · {spent} · ledger in {result.work_dir}", file=out)
        return 0
    print(f"FAILED {args.topic} at {result.failure['stage']}: {result.failure['reason']} · {spent} · "
          f"partial outputs in {result.work_dir}", file=out)
    return 1
