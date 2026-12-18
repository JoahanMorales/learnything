"""Page text, page cards and index pages (stub: PIPE-002 in progress)."""
from dataclasses import dataclass

CARD_TEXT_CHARS = 12000
MAX_INDEX_LINKS = 40
CARD_PROMPT = ""


@dataclass(frozen=True)
class Parsed:
    text: str = ""
    title: str = ""
    headings: tuple = ()
    links: tuple = ()
    password_field: bool = False


@dataclass(frozen=True)
class PageCard:
    url: str
    ideas: tuple
    nivel: str
    secciones: tuple
    palabras: int


def parse_html(html_text, base_url):
    return Parsed()


def word_count(text):
    return 0


def page_card(ctx, doc, ideas):
    return None


def index_candidates(doc, log):
    return []
