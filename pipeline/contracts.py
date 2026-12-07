"""Typed inputs and outputs of the stages, and the three seams tests replace with fakes (plan.md §4).

The model never sees or writes a URL: it sees candidates as `C1`, `C2`, ... and answers with those IDs.
"""
from dataclasses import dataclass, field
from typing import Protocol


class PipelineError(Exception):
    """A route cannot go on. `stage` names where it stopped; the message never carries a key."""

    def __init__(self, stage, message):
        super().__init__(f"{stage}: {message}")
        self.stage = stage
        self.message = message


class BudgetExceeded(PipelineError):
    """The next call would take the route past its USD cap (spec O5)."""


class ModelOutputError(PipelineError):
    """Model output that does not match its schema, names an unknown candidate or writes a URL."""


class ProviderError(PipelineError):
    """A search, video or model provider answered with an error (already redacted).

    `maybe_billed`: the request left but no answer came back (a timeout), so the provider may have charged it.
    """

    def __init__(self, stage, message, maybe_billed=False):
        super().__init__(stage, message)
        self.maybe_billed = maybe_billed


@dataclass(frozen=True)
class Request:
    topic_id: str
    tema: str
    idiomas: tuple
    formatos: tuple
    presupuesto_usd: float
    horas_pedidas: float
    nivel: str


@dataclass(frozen=True)
class SearchResult:
    url: str
    title: str
    snippet: str = ""


@dataclass(frozen=True)
class VideoMeta:
    """What the video API reports. `minutes` and the signals of a route come only from here."""
    video_id: str
    title: str
    channel: str
    minutes: float
    views: int | None
    likes: int | None
    published: str | None  # YYYY-MM-DD
    language: str | None = None


@dataclass(frozen=True)
class Usage:
    input_tokens: int = 0
    cached_tokens: int = 0
    output_tokens: int = 0


@dataclass
class Candidate:
    id: str            # C1, C2, ...
    url: str           # built by code from the video ID found in a search result
    query_id: str      # log_busquedas entry whose results hold the URL
    step: int
    idioma: str
    meta: VideoMeta
    extra: dict = field(default_factory=dict)


class SearchProvider(Protocol):
    def search(self, query: str, domains: list, lang: str, n: int) -> list:
        """Returns a list of SearchResult."""


class VideoSignals(Protocol):
    def lookup(self, video_ids: list) -> dict:
        """Returns {video_id: VideoMeta} for the IDs the API knows."""


class ModelClient(Protocol):
    name: str

    def call(self, stage: str, schema: dict, input: dict, max_output_tokens: int) -> tuple:
        """Returns (object, Usage | None). The only place that knows the provider. Usage None = not reported."""
