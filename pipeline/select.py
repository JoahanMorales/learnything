"""Stage S6 (stub: the tests of PIPE-004 are written first)."""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Part:
    nombre: str
    minutos: float
    inicio_seg: int | None = None


@dataclass(frozen=True)
class Option:
    id: str
    url: str
    query_id: str
    step: int
    tipo: str
    titulo: str
    autor: str
    idioma: str
    minutos: float | None
    vistas: int | None = None
    likes: int | None = None
    resenas: int | None = None
    rating: float | None = None
    publicado: str | None = None
    partes: tuple = ()
    aval: str | None = None
    senales_de: str = "la misma página"
    costo_usd: float = 0


@dataclass
class Pick:
    option: Option
    agrega: str
    minutos: float
    funcion: str | None = None
    bajo_umbral: bool = False


@dataclass
class Rules:
    vistas_min: int = 0
    max_bajo_umbral: float = 0
    max_autor: float = 0
    anos_vigencia: int = 0
    consultas_extra: int = 0
    minutos_tramo: int = 0
    institucionales: tuple = ()


@dataclass
class Selection:
    picks: dict = field(default_factory=dict)
    descartados: list = field(default_factory=list)
    faltan_formatos: list = field(default_factory=list)
    consultas_extra: dict = field(default_factory=dict)
    columnas: dict = field(default_factory=dict)


def load_rules(path=None):
    return Rules()


def institutional(url, rules=None):
    return False


def endorsement(doc, target, rules=None):
    return None


def tier(option, rules=None):
    return ""


def is_old(option, today, rules=None):
    return False


def select_route(ctx, request, outline_, options, today, tecnico=False, more=None, pais=None, rules=None):
    return Selection(picks={p["n"]: [] for p in outline_["pasos"]})


def audit(picks, formatos, today, tecnico=False, rules=None):
    return []


def resource(pick):
    return {}
