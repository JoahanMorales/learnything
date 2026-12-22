"""Stage S7: check pages with quotes verified in code (playbook rules 43-46, 54, 56). Stub: PIPE-003 red."""
from dataclasses import dataclass

from . import config
from .fetch import PageDoc

STAGE = "s7_check"
VIO_MAX = 300
TIPOS = ("autocalificador", "respuestas", "laboratorio", "dato_conocido", "autocontenida", "persona", "publicacion")
CON_PAGINA = frozenset({"autocalificador", "respuestas", "laboratorio", "dato_conocido", "publicacion"})
config.MAX_OUTPUT_TOKENS.setdefault(STAGE, 1000)


@dataclass(frozen=True)
class CheckPage:
    id: str
    url: str
    query_id: str
    doc: PageDoc


@dataclass(frozen=True)
class StepCheck:
    chequeo: dict
    practica: str
    nota: str = ""


def normalise(text):
    return text


def find_span(text, quote, limit=VIO_MAX):
    return quote


def refusal(page):
    return ""


def plain_placeholders(text, known=()):
    return text


def step_check(ctx, paso, practica, pages, today):
    page = pages[0] if pages else None
    return StepCheck({"tipo": "respuestas", "url": page.url if page else None, "obtenido_con": None,
                      "abierta_con": None, "sin_cuenta": None, "vio": "", "origen": None}, practica)


def check_route(ctx, route, pages_by_step, today):
    return route


def authority_fact(doc, quote):
    return quote


def authority_text(fact, where=None):
    return ""


def problems(route, pages):
    return []
