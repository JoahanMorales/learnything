"""Runs the stages for one topic, under a USD cap, writing each stage's output, the ledger and the trace."""
import datetime
import hashlib
import json
import math
import os
import subprocess
import time
from dataclasses import asdict, dataclass, field

from . import config, gates, stages
from .contracts import PipelineError
from .ledger import Ledger

REDACTED = "[REDACTED]"


def redact(text, secrets):
    for s in secrets:
        if s:
            text = text.replace(s, REDACTED)
    return text


class RunFiles:
    """Everything a run writes goes through here, so no key reaches a file (plan.md §6)."""

    def __init__(self, out_dir, topic_id, secrets):
        self.out_dir = out_dir
        self.work_dir = os.path.join(out_dir, topic_id)   # the name comes from the validated topic ID only
        self.secrets = tuple(secrets)
        os.makedirs(self.work_dir, exist_ok=True)
        open(os.path.join(self.work_dir, "trace.jsonl"), "w", encoding="utf-8").close()

    def _dump(self, obj, **kw):
        return redact(json.dumps(obj, ensure_ascii=False, **kw), self.secrets)

    def write(self, path, obj):
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(self._dump(obj, indent=1) + "\n")
        return path

    def stage(self, name, obj):
        return self.write(os.path.join(self.work_dir, name + ".json"), obj)

    def trace(self, entry):
        """One search or lookup result, with the time and a hash of its content. No headers, no keys."""
        body = self._dump(entry, sort_keys=True)
        line = {"ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                "sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(), **json.loads(body)}
        with open(os.path.join(self.work_dir, "trace.jsonl"), "a", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(line, ensure_ascii=False) + "\n")


@dataclass
class Context:
    model: object
    search: object
    videos: object
    ledger: Ledger
    files: RunFiles


@dataclass
class RunResult:
    ok: bool
    route_path: str | None = None
    work_dir: str | None = None
    spent_usd: float = 0.0
    cap_usd: float = 0.0
    failure: dict | None = None
    ledger: dict = field(default_factory=dict)


def _generator_id():
    try:
        sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=gates.REPO, capture_output=True, text=True,
                             timeout=10).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        sha = ""
    return "pipeline-" + (sha or "sin-git")


def run_route(topic_id, out_dir, budget_usd, *, model, search, videos, link_checker=None, topics_path=None,
              clock=time.monotonic, today=None, secrets=(), generador=None):
    """Generates the route of one topic of evals/topics.md into `out_dir/<topic>.json`.

    The route is written there only if it passes the gates. Stage outputs, `ledger.json` and `trace.jsonl` go to
    `out_dir/<topic>/` and stay there when the route fails or the cap stops it. The cap is the smaller of
    `budget_usd` and the per-route cap of spec O5. Without `link_checker` gate G2 is skipped.
    """
    if isinstance(budget_usd, bool) or not isinstance(budget_usd, (int, float)) or not math.isfinite(budget_usd)             or budget_usd <= 0:
        raise ValueError("budget_usd must be a finite positive number of USD; it has no default")
    if model.name not in config.PRICES:
        raise ValueError(f"no price known for model '{model.name}'; add it to pipeline/config.py")
    requests = gates.load_requests(topics_path)
    if not stages.TOPIC_ID.fullmatch(topic_id) or topic_id not in requests:
        raise ValueError("unknown topic id; expected a row of evals/topics.md, like T04")
    today = today or datetime.date.today().isoformat()
    cap = min(budget_usd, config.ROUTE_CAP_USD)
    files = RunFiles(out_dir, topic_id, secrets)
    ledger = Ledger(cap, clock)
    ctx = Context(model, search, videos, ledger, files)
    result = RunResult(ok=False, work_dir=files.work_dir, cap_usd=cap)
    try:
        with ledger.stage("s1_intake"):
            request = stages.intake(topic_id, requests)
            files.stage("01-intake", asdict(request))
        with ledger.stage("s2_outline", model.name):
            outline = stages.outline(ctx, request)
            files.stage("02-outline", outline)
        with ledger.stage("s3_queries"):
            queries = stages.queries(request, outline)
            files.stage("03-queries", queries)
        with ledger.stage("s4_search"):
            log, candidates = stages.search(ctx, request, queries)
            files.stage("04-search", {"log_busquedas": log, "candidatos": [asdict(c) for c in candidates]})
        with ledger.stage("s6_select", model.name):
            chosen = stages.select(ctx, outline, candidates)
            files.stage("06-select", {str(n): [{"id": c.id, **r} for c, r in picks] for n, picks in chosen.items()})
        with ledger.stage("s8_practice", model.name):
            steps, trimmed = stages.practice(ctx, request, outline, chosen)
            files.stage("08-practice", {str(n): s for n, s in steps.items()})
            route = stages.assemble(request, outline, log, chosen, steps, trimmed, generador or _generator_id(), today)
        with ledger.stage("s10_gates"):
            report = gates.run(route, requests, link_checker)
            files.stage("10-gates", report)
        total = ledger.total()
        route["costo_generacion"] = {"tokens": total["input_tokens"] + total["output_tokens"],
                                     "busquedas": total["searches"], "usd": round(total["usd"], 4),
                                     "segundos": round(total["seconds"], 1)}
        if not report["ok"]:
            files.stage("route-failed", route)
            raise PipelineError("s10_gates", "gates failed: " + "; ".join(report["failures"]))
        result.route_path = files.write(os.path.join(out_dir, topic_id + ".json"), route)
        result.ok = True
    except PipelineError as e:
        result.failure = {"stage": e.stage, "reason": redact(e.message, secrets), "kind": type(e).__name__}
        ledger.stopped = result.failure
        files.stage("failure", result.failure)
    finally:   # whatever happens, what was spent is on disk
        result.spent_usd = ledger.total()["usd"]
        result.ledger = ledger.as_dict()
        files.stage("ledger", result.ledger)
    return result
