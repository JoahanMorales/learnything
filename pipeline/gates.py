"""The existing gate checker (evals/check.py, G1-G7) used unchanged as the pipeline's validator."""
import importlib.util
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPICS = os.path.join(REPO, "evals", "topics.md")


def _load_check():
    spec = importlib.util.spec_from_file_location("learnything_evals_check", os.path.join(REPO, "evals", "check.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


check = _load_check()


def load_requests(topics_path=None):
    with open(topics_path or TOPICS, encoding="utf-8") as fh:
        return check.parse_topics(fh.read())


def live_link_checker():
    """G2 over the network, as `python evals/check.py` does it."""
    return check.LivenessChecker(check.HttpFetcher())


def run(route, requests, link_checker=None):
    """Gate report of one route. Without a link checker G2 is skipped and the report says so."""
    res = check.check_route(route, requests, link_checker or check.SkipFetcher())
    return {"ok": res.ok, "g2": "checked" if link_checker else "skipped",
            "failures": [repr(f) for f in res.failures], "warnings": list(res.warnings)}
