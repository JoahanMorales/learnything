"""Runs the stages for one topic. Stub: written after its tests."""
from dataclasses import dataclass, field


@dataclass
class RunResult:
    ok: bool
    route_path: str | None = None
    work_dir: str | None = None
    spent_usd: float = 0.0
    cap_usd: float = 0.0
    failure: dict | None = None
    ledger: dict = field(default_factory=dict)


def run_route(topic_id, out_dir, budget_usd, *, model, search, videos, link_checker=None, **options):
    return RunResult(ok=False)
