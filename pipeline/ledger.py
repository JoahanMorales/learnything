"""Cost and time per stage, and the USD cap checked before every paid call (plan.md §4, §6)."""
from contextlib import contextmanager

from . import config
from .contracts import BudgetExceeded

_ROW = ("input_tokens", "cached_tokens", "output_tokens", "searches", "pages", "seconds", "usd")


def model_usd(model_name, input_tokens, cached_tokens, output_tokens):
    p = config.PRICES[model_name]
    return ((input_tokens - cached_tokens) * p["input"] + cached_tokens * p["cached"] + output_tokens * p["output"]) / 1e6


class Ledger:
    def __init__(self, cap_usd, clock):
        self.cap_usd = cap_usd
        self.clock = clock
        self.stages = {}
        self.stopped = None

    @contextmanager
    def stage(self, name, model=None):
        row = self.stages.setdefault(name, dict({"model": model}, **{k: 0 for k in _ROW}))
        start = self.clock()
        try:
            yield row
        finally:
            row["seconds"] += self.clock() - start

    @property
    def spent(self):
        return sum(r["usd"] for r in self.stages.values())

    def precheck(self, stage, worst_case_usd):
        """Refuses a call that could take the route past its cap. Called before every paid call."""
        if self.spent + worst_case_usd > self.cap_usd + 1e-12:
            raise BudgetExceeded(stage, f"cap of {self.cap_usd:g} USD reached: {self.spent:.4f} USD spent and the "
                                        f"next call may cost up to {worst_case_usd:.4f} USD")

    def charge_model(self, stage, model_name, usage):
        row = self.stages[stage]
        row["input_tokens"] += usage.input_tokens
        row["cached_tokens"] += usage.cached_tokens
        row["output_tokens"] += usage.output_tokens
        row["usd"] += model_usd(model_name, usage.input_tokens, usage.cached_tokens, usage.output_tokens)

    def charge_search(self, stage):
        self.stages[stage]["searches"] += 1
        self.stages[stage]["usd"] += config.SEARCH_USD

    def total(self):
        return {k: sum(r[k] for r in self.stages.values()) for k in _ROW}

    def as_dict(self):
        return {"cap_usd": self.cap_usd, "stages": self.stages, "total": self.total(), "stopped": self.stopped}
